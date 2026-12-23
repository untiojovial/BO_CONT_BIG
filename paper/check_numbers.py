"""Checks that every number of the manuscript comes from the JSON records.  Exit code 1 and a list of problems otherwise.

1. paper/generated/* is exactly what make_macros.py produces now from results/ (no stale or edited value).
2. Every \\res... macro used in main.tex exists, and every macro generated is used.
3. Every generated table is included.
4. main.tex has no decimal number typed by hand, and the section of experiments has no number of two or more digits typed by hand,
   except the literals in ALLOWED, each with its reason."""
import pathlib
import re
import sys

import make_macros

HERE = pathlib.Path(__file__).resolve().parent
ALLOWED = {                      # regular expression -> why it is not a result
    r"v?4\.20\.0": "version of Lean and Mathlib",
    r"[01]?\.\d+\\(textwidth|linewidth|baselineskip)": "length",
    r"\d+(\.\d+)?(pt|em|ex|mm|cm|in)\b": "length",
    r"10\^\{-(2|4|6|7|8|12|13|14|15)\}": "noise level of the protocol, not a result",
    r"10\^\{-(?=\\res)": "power of ten whose exponent is a macro",
    r"_\{(12|21)\}": "matrix entry",
    r"``200 geom.''|\b200(?= geometrically)": "size of the dense sweep fixed in the protocol",
    r"\{\d+\}\{(l|c)\}": "table column",
    r"65E05|47A57|41A25|30E05|82C10|68V20|\b\d\d[A-Z]\d\d\b": "MSC code",
}


def strip(tex):
    tex = re.sub(r"(?<!\\)%.*", "", tex)
    return re.sub(r"\\(label|ref|eqref|cite|input|includegraphics|href|url|cref|Cref|texttt|lstinline|arxiv|doi)(\[[^\]]*\])?\{[^}]*\}", " ", tex)


def problems(main=None, gen=None):
    main, gen = main or HERE / "main.tex", gen or HERE / "generated"
    bad, raw = [], main.read_text()
    want = make_macros.files()
    for name, text in want.items():
        f = gen / name
        if not f.exists() or f.read_text() != text:
            bad.append(f"generated/{name} is not what make_macros.py produces: run `python paper/make_macros.py`")
    body = re.sub(r"(?<!\\)%.*", "", raw)
    used, have = set(re.findall(r"\\res([A-Za-z]+)", body)), set(re.findall(r"\\newcommand\{\\res([A-Za-z]+)\}", want["macros.tex"]))
    bad += [f"macro \\res{m} is used but not generated" for m in sorted(used - have)]
    bad += [f"macro \\res{m} is generated but never used" for m in sorted(have - used)]
    bad += [f"table generated/{t} is never included" for t in want if t.startswith("tab_") and f"generated/{t[:-4]}" not in body]
    if "generated/macros" not in body:
        bad.append("main.tex does not input generated/macros")
    text = strip(raw)
    for pat in ALLOWED:
        text = re.sub(pat, " ", text)
    for i, line in enumerate(text.split("\n"), 1):
        bad += [f"main.tex:{i}: decimal number typed by hand: {m}" for m in re.findall(r"\d+(?:\.|\{,\})\d+", line)]
    m = re.search(r"\\section\{Numerical experiments\}(.*?)\\section", text, re.S)
    if not m:
        bad.append("section `Numerical experiments' not found")
    else:
        off = text[: m.start(1)].count("\n") + 1
        for i, line in enumerate(m.group(1).split("\n")):
            bad += [f"main.tex:{off + i}: number typed by hand in the experiments: {x}" for x in re.findall(r"(?<![\w.])\d{2,}(?![\w.])", line)]
    return bad


if __name__ == "__main__":
    p = problems()
    print("\n".join("FAIL " + x for x in p) if p else f"OK: {len(make_macros.build()[0])} macros and {len(make_macros.build()[1])} tables match results/, and no number is typed by hand")
    sys.exit(bool(p))
