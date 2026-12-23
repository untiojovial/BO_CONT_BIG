"""Quality gate for the manuscript.  Deterministic checks only; it finds omissions and inconsistencies, it does not judge the mathematics.

usage: python paper/quality_gate.py            fast checks (about 1 s)
       python paper/quality_gate.py --full     fast checks + clean LaTeX build in a temporary directory (about 10 s)
       python paper/quality_gate.py --submit   full + what only the human authors can close (placeholders, checklist, review stamp)
       python paper/quality_gate.py --stamp-review "who, what was read"    records that this exact text has been reviewed
Exit code 1 if some check FAILs.  WARN does not fail, except with --submit."""
import argparse
import datetime
import hashlib
import json
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import check_numbers  # noqa: E402

PAGES, ABSTRACT, OVERFULL = (24, 34), 250, 5.0
UPSTREAM = "89c74d7aec0e90a352f1a9ef3eb0f8ae6b04e30d"
STATEMENTS = "theorem|lemma|proposition|corollary"
# words that a referee reads as an unproved step or an inflated claim
BANNED = {
    r"\b(clearly|obviously|trivially|evidently)\b": "says a step is clear instead of proving it",
    r"\bit is (easy|straightforward|not hard|well[- ]known)\b": "says a step is easy or known instead of proving or citing it",
    r"\b(groundbreaking|revolutionary|unprecedented|remarkabl[ey]|state[- ]of[- ]the[- ]art|paradigm)\b": "inflated claim",
    r"\b(TODO|FIXME|XXX|TBD|lorem ipsum)\b": "unfinished text",
    r"\?\?": "unfinished text",
    r"\b(ChatGPT|GPT-\d|Claude|Gemini|Copilot)\b": "name of a tool in the text; the declaration belongs to the authors",
}


class Gate:
    def __init__(s, root):
        s.root, s.paper, s.out = root, root / "paper", []
        s.raw = (s.paper / "main.tex").read_text()
        s.tex = re.sub(r"(?<!\\)%.*", "", s.raw)

    def add(s, name, problems, warn=False):
        s.out.append((name, "OK" if not problems else "WARN" if warn else "FAIL", list(problems)))

    def read(s, p):
        f = s.root / p
        return f.read_text() if f.exists() else ""

    # ---- fast checks
    def numbers(s):
        s.add("numbers come from results/", check_numbers.problems(s.paper / "main.tex", s.paper / "generated"))

    def structure(s):
        bad, m = [], re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", s.tex, re.S)
        n = len(re.sub(r"\$[^$]*\$", "X", m.group(1)).replace("~", " ").split()) if m else 0
        if not 0 < n <= ABSTRACT:
            bad.append(f"abstract has {n} words, limit {ABSTRACT}")
        for what, pat in (("table of main results", r"\\label\{tab:theorems\}"), ("comparison with earlier work", r"what is not new"), ("limitations", r"\\section\{Limitations"),
                          ("Lean appendix", r"\\label\{sec:lean\}"), ("reproducibility", r"\\label\{sec:repro\}"), ("MSC codes", r"\\subjclass"), ("keywords", r"\\keywords")):
            if not re.search(pat, s.tex):
                bad.append(f"missing: {what}")
        s.add("structure and abstract", bad)

    def references(s):
        lab = re.findall(r"\\label\{([^}]*)\}", s.tex)
        used = {k.strip() for g in re.findall(r"\\(?:eqref|ref|[cC]ref)\{([^}]*)\}", s.tex) for k in g.split(",")}
        bad = [f"label defined twice: {k}" for k in sorted({k for k in lab if lab.count(k) > 1})] + [f"undefined label: {k}" for k in sorted(used - set(lab))]
        bad += [f"figure or table never mentioned in the text: {k}" for k in lab if re.match("fig:|tab:", k) and k not in used]
        s.add("labels, figures and tables", bad)
        s.add("every statement is used", [f"never referred to: {k}" for k in lab if re.match("thm:|lem:|prop:|cor:", k) and k not in used], warn=True)

    def proofs(s):
        """A statement is followed by a proof, or a subsection `Proof of \\cref{label}' exists for it."""
        heads = " ".join(re.findall(r"\\subsection\{(Proof of .*)", s.tex)) + " ".join(re.findall(r"\\subsection\{(Rule and dual pair for .*)", s.tex))
        bad = []
        for m in re.finditer(rf"\\begin\{{({STATEMENTS})\}}(.*?)\\end\{{\1\}}(.*?)(?=\\begin\{{(?:{STATEMENTS})\}}|\\section|\Z)", s.tex, re.S):
            lab = re.search(r"\\label\{([^}]*)\}", m.group(2))
            if not lab:
                bad.append(f"{m.group(1)} without a label: {m.group(2)[:50]!r}")
            elif "\\begin{proof}" not in m.group(3) and lab.group(1) not in heads:
                bad.append(f"no proof found for {lab.group(1)}")
        if s.tex.count(r"\begin{proof}") != s.tex.count(r"\end{proof}"):
            bad.append("unbalanced proof environments")
        s.add("every statement has a proof", bad)

    def bibliography(s):
        bib = re.sub(r"(?m)^%.*", "", s.read("paper/references.bib"))
        entry = {m.group(1): m.group(0) for m in re.finditer(r"@\w+\{([^,]+),.*?(?=\n@|\Z)", bib, re.S)}
        cited = {k.strip() for g in re.findall(r"\\cite(?:\[[^\]]*\])?\{([^}]*)\}", s.tex) for k in g.split(",")}
        bad = [f"cited but not in references.bib: {k}" for k in sorted(cited - set(entry))] + [f"in references.bib but not cited: {k}" for k in sorted(set(entry) - cited)]
        bad += [f"{k}: no x-status (was it checked?)" for k, e in entry.items() if not re.search(r"x-status=\{(metadata|abstract|text)\}", e)]
        bad += [f"{k}: neither DOI nor arXiv number nor URL" for k, e in entry.items() if not re.search(r"doi=\{|arXiv:|\\url\{|publisher=", e)]
        s.add("bibliography", bad)
        unread = [k for k, e in entry.items() if "x-status={text}" not in e]
        s.add("originals read", [f"{len(unread)} of {len(entry)} references were checked by metadata or abstract only; the authors must read them"] if unread else [], warn=True)

    def language(s):
        text = re.sub(r"\\(label|cite|cref|Cref|ref|eqref|texttt|url)(\[[^\]]*\])?\{[^}]*\}", " ", s.tex)
        bad = [f"line {text[:m.start()].count(chr(10)) + 1}: `{m.group(0)}': {why}" for pat, why in BANNED.items() for m in re.finditer(pat, text, re.I)]
        for m in re.finditer(r"[^.]*\bformally verified\b[^.]*\.", text, re.I):
            bad.append(f"`formally verified' without saying which statements: {' '.join(m.group(0).split())[:90]}")
        s.add("language", bad)

    def lean(s):
        bad, src = [], {f.name: f.read_text() for f in (s.root / "lean" / "HerglotzOR").glob("*.lean")}
        code = "\n".join(re.sub(r"--.*", "", re.sub(r"/-.*?-/", "", t, flags=re.S)) for t in src.values())
        bad += [f"forbidden word in the Lean library: {w}" for w in ("sorry", "admit", "native_decide", "axiom", "unsafe") if re.search(rf"\b{w}\b", code)]
        have = set(re.findall(r"(?m)^(?:protected )?theorem ([\w.₁₂']+)", code))
        audited = re.findall(r"(?m)^#print axioms (\S+)", src.get("Axioms.lean", ""))
        bad += [f"Axioms.lean audits {t}, which does not exist" for t in audited if t not in have]
        tab = re.search(r"\\begin\{table\}(?:(?!\\end\{table\}).)*?\\label\{tab:lean\}.*?\\end\{table\}", s.tex, re.S)
        if not tab:
            s.add("Lean and manuscript agree", bad + ["table tab:lean not found"])
            return
        names = {n.replace("\\_", "_") for n in re.findall(r"\\texttt\{([^}]*)\}", tab.group(0))} - {"HerglotzOR"}
        bad += [f"the manuscript cites {n}, which Axioms.lean does not audit" for n in sorted(names - set(audited))] + [f"{n} is audited but not in the manuscript" for n in sorted(set(audited) - names)]
        inside = {k for g in re.findall(r"\\[cC]ref\{([^}]*)\}", tab.group(0)) for k in g.split(",")}
        for m in re.finditer(rf"\\begin\{{(?:{STATEMENTS})\}}\[[^\]]*\\lean[^\]]*\]\\label\{{([^}}]*)\}}", s.tex):
            if m.group(1) not in inside:
                bad.append(f"{m.group(1)} is tagged [Lean] but is not in tab:lean")
        n = str(len(audited))
        for doc in ("docs/LEAN_STATUS.md", "README.md"):
            for k in re.findall(r"(\d+) teoremas|OK: (\d+) theorems", s.read(doc)):
                if "".join(k) != n:
                    bad.append(f"{doc} says {''.join(k)} theorems, Axioms.lean has {n}")
        s.add("Lean and manuscript agree", bad)
        d = s.root / "lean"
        files = [d / "HerglotzOR.lean", *sorted((d / "HerglotzOR").glob("*.lean"), key=lambda f: f.name.encode()), d / "lakefile.toml", d / "lake-manifest.json", d / "lean-toolchain"]
        sha, rec = hashlib.sha256(b"".join(f.read_bytes() for f in files if f.exists())).hexdigest(), json.loads(s.read("lean/VERIFIED.json") or "{}")
        s.add("Lean sources are the verified ones", [] if rec.get("sha256") == sha and str(rec.get("theorems")) == n else ["the Lean sources changed after the last successful lean/verify.sh: run it again"])

    def integrity(s):
        bad, r = [], subprocess.run([sys.executable, str(s.root / "experiments/phase4/common.py"), "check"], capture_output=True, text=True)
        if r.returncode or not r.stdout.startswith("OK"):
            bad.append("frozen protocol of Phase 4 changed: " + (r.stdout + r.stderr).strip()[-200:])
        if UPSTREAM not in s.read("upstream/BO_BIG_MANIFEST.json"):
            bad.append("the manifest of BO_Big does not name the pinned commit")
        git = subprocess.run(["git", "ls-files"], cwd=s.root, capture_output=True, text=True).stdout.split("\n")
        bad += [f"file of BO_Big inside this repository: {f}" for f in git if re.search(r"(^|/)(RheoOED|BO_Big|bo_big_ref)(/|$)", f)]
        s.add("protocol frozen, upstream untouched", bad)

    def figures(s):
        bad, used = [], {f + ("" if f.endswith(".pdf") else ".pdf") for f in re.findall(r"\\includegraphics(?:\[[^\]]*\])?\{([^}]*)\}", s.tex)}
        have = {f"figures/{f.name}" for f in (s.paper / "figures").glob("*.pdf")}
        bad += [f"missing figure {f}" for f in sorted(used - have)] + [f"figure never used: {f}" for f in sorted(have - used)]
        for f in sorted(used & have):
            data = (s.paper / f).read_bytes()
            if b"/Subtype /Image" in data or b"/Subtype/Image" in data:
                bad.append(f"{f} contains a bitmap; figures must be vector graphics")
            if shutil.which("pdffonts"):
                rows = subprocess.run(["pdffonts", str(s.paper / f)], capture_output=True, text=True).stdout.split("\n")[2:]
                bad += [f"{f}: font not embedded: {x.split()[0]}" for x in rows if x.strip() and not re.search(r"\byes\s+(yes|no)\s+(yes|no)\s+\d+\s+\d+\s*$", x)]
        s.add("figures", bad)

    def review(s):
        a = s.read("paper/REVIEWER_2_AUDIT.md")
        rows = re.findall(r"(?m)^\| (R2-\d+) \|(.*)\|\s*$", a)
        bad = [] if rows else ["paper/REVIEWER_2_AUDIT.md has no table of findings (rows `| R2-01 | ... |')"]
        for k, r in rows:
            state = r.split("|")[-1].strip()
            if not re.match(r"(CORREGIDO|DECLARADO|RECHAZADO|AUTOR)\b", state):
                bad.append(f"{k} is not closed: `{state}'")
        s.add("findings of Reviewer #2 are closed", bad)
        st = json.loads(s.read("paper/review_stamp.json") or "{}")
        s.add("this text is the reviewed one", [] if st.get("sha256") == s.digest() else ["main.tex changed after the last recorded review; read the changes as a hostile referee (/revision-q1), then --stamp-review"], warn=True)

    def digest(s):
        return hashlib.sha256(" ".join(s.tex.split()).encode()).hexdigest()

    # ---- full: LaTeX
    def build(s):
        missing = [t for t in ("latexmk", "pdftotext") if not shutil.which(t)]
        if missing:
            s.add("LaTeX build", [f"not checked: {', '.join(missing)} not installed"], warn=True)
            return
        with tempfile.TemporaryDirectory() as t:
            d = pathlib.Path(t) / "paper"
            shutil.copytree(s.paper, d, ignore=shutil.ignore_patterns("__pycache__", "main.pdf", "*.aux", "*.log", "*.bbl", "*.blg", "*.fls", "*.fdb_latexmk", "*.out"))
            r = subprocess.run(["latexmk", "-pdf", "-interaction=nonstopmode", "-halt-on-error", "main.tex"], cwd=d, capture_output=True, text=True, errors="replace")
            log = (d / "main.log").read_text(errors="replace") if (d / "main.log").exists() else r.stdout
            if r.returncode or not (d / "main.pdf").exists():
                s.add("LaTeX build", ["build failed: " + " / ".join(re.findall(r"(?m)^! .*", log)[:3])])
                return
            bad = sorted(set(re.findall(r"(?:Reference|Citation) `[^']*'.*?undefined|.*multiply defined.*", log)))
            bad += [f"overfull box: {w} pt" for w in re.findall(r"Overfull \\hbox \(([\d.]+)pt", log) if float(w) > OVERFULL]
            bad += [x for x in re.findall(r"(?m)^Warning--.*", (d / "main.blg").read_text(errors="replace"))]
            n = int(re.search(r"Output written on main\.pdf \((\d+) pages", log.replace("\n", "")).group(1))
            if not PAGES[0] <= n <= PAGES[1]:
                bad.append(f"{n} pages, the range is {PAGES[0]}-{PAGES[1]}")
            text = lambda f: subprocess.run(["pdftotext", str(f), "-"], capture_output=True, text=True).stdout
            if not (s.paper / "main.pdf").exists() or text(d / "main.pdf") != text(s.paper / "main.pdf"):
                bad.append("paper/main.pdf is not the output of the current main.tex: rebuild it")
            s.add(f"LaTeX build ({n} pages)", bad)

    # ---- submit: only the human authors can close these
    def human(s):
        s.add("placeholders for the authors", [f"to be written by the authors: {t[:70]}" for t in re.findall(r"\\humantodo\{([^}]*)\}", s.tex)])
        s.add("submission checklist", [f"open: {t[:100]}" for t in re.findall(r"(?m)^- \[ \] (.*)", s.read("paper/SUBMISSION_CHECKLIST.md"))])
        s.add("licence", [] if (s.root / "LICENSE").exists() else ["the authors have not chosen a licence"])


FAST = "numbers structure references proofs bibliography language lean integrity figures review".split()


def run(root=HERE.parent, full=False, submit=False):
    g = Gate(pathlib.Path(root))
    for name in FAST + ["build"] * (full or submit) + ["human"] * submit:
        getattr(g, name)()
    if submit:
        g.out = [(n, "FAIL" if st == "WARN" else st, p) for n, st, p in g.out]
    return g.out


def report(out, limit=12):
    lines = []
    for name, state, problems in out:
        lines.append(f"{state:4} {name}")
        lines += [f"       - {p}" for p in problems[:limit]] + ([f"       ... and {len(problems) - limit} more"] if len(problems) > limit else [])
    return "\n".join(lines)


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--full", action="store_true")
    a.add_argument("--submit", action="store_true")
    a.add_argument("--stamp-review", metavar="NOTE")
    a = a.parse_args()
    if a.stamp_review:
        (HERE / "review_stamp.json").write_text(json.dumps(dict(sha256=Gate(HERE.parent).digest(), date=datetime.date.today().isoformat(), note=a.stamp_review), indent=1, ensure_ascii=False) + "\n")
    out = run(full=a.full, submit=a.submit)
    fail = sum(st == "FAIL" for _, st, _ in out)
    print(report(out))
    print(f"{'NOT READY' if fail else 'OK'}: {len(out)} checks, {fail} failed, {sum(st == 'WARN' for _, st, _ in out)} warnings")
    sys.exit(bool(fail))
