"""Phase 5: the statements added with the manuscript (finite bandwidth, random noise), the definitions used by the new Lean modules, and the
quality gate itself, which must catch each of a list of deliberate defects.  [NUM]: consistency checks, not proofs."""
import importlib.util
import json
import pathlib
import shutil
import subprocess
import sys

import mpmath as mp
import numpy as np
import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "paper"))
import quality_gate  # noqa: E402


def module(path):
    spec = importlib.util.spec_from_file_location(path.stem, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


# ---- definitions of lean/HerglotzOR/{Extremal,ExtremalPair,LowerBound}.lean, transcribed
W0 = mp.mpc("0.7", "1.3")
disc = lambda w, z: (z - w) / (z - mp.conj(w))
line = lambda w, th: ((w - mp.conj(w) * mp.expj(th)) / (1 - mp.expj(th)))
m_ = lambda w, d, c: (-1j * (w - mp.conj(w) * c)) / ((1 - c) + d * (-1j * (w - mp.conj(w) * c)))
damp = lambda w, tau, d, c: mp.exp(-tau * m_(w, d, c))


def test_lean_circle_coordinates():
    with mp.workdps(30):
        for th in (0.01, 1, 3, 5.5, 6.28):
            t = line(W0, th)
            assert abs(mp.im(t)) < 1e-25 and abs(disc(W0, mp.re(t)) - mp.expj(th)) < 1e-24
            z = mp.mpc("-0.4", "2.1")
            assert abs(1 / (z - t) - (1 - mp.expj(th)) / ((z - mp.conj(W0)) * (disc(W0, z) - mp.expj(th)))) < 1e-24


def test_lean_damping_factor():
    """|damp| <= 1 on the closed disc, exp(-tau x/(1+d x)) at the node ix, and at 0 at least exp(-tau (Im w + d |w|^2))."""
    with mp.workdps(30):
        for d in (mp.mpf("0.01"), mp.mpf(1)):
            for r in (0, 0.5, 1):
                for th in np.linspace(0.05, 6.2, 9):
                    assert mp.re(m_(W0, d, r * mp.expj(float(th)))) >= -1e-25
            for x in (0.3, 2, 50):
                assert abs(damp(W0, 3, d, disc(W0, 1j * mp.mpf(x))) - mp.exp(-3 * mp.mpf(x) / (1 + d * mp.mpf(x)))) < 1e-24
            assert abs(damp(W0, 3, d, 0)) >= mp.exp(-3 * (W0.imag + d * abs(W0) ** 2))


@pytest.mark.parametrize("s", [0.5, 0.95])
def test_lean_exists_pair(s):
    """Two measures on the circle with density Re H_+-; masses, target and transforms by quadrature against the statement."""
    zs = [1j * mp.mpf(1), 1j * mp.mpf(3)]
    a = [disc(W0, z) for z in zs]
    q = mp.fprod(abs(x) for x in a)
    B0 = lambda c: mp.fprod((c - x) / (1 - mp.conj(x) * c) for x in a)
    u = -q / B0(0)
    Th = lambda c: s * c * u * B0(c)
    H = lambda c, sg: mp.re((1 + sg * Th(c)) / (1 - sg * Th(c)))
    n, eta = 4000, W0.imag
    ths = [2 * mp.pi * (k + 0.5) / n for k in range(n)]            # trapezoidal rule: geometric convergence for these densities
    pts, r = [mp.expj(t) for t in ths], [mp.re(line(W0, t)) for t in ths]
    dens = {sg: [H(c, sg) / n for c in pts] for sg in (1, -1)}
    F = [eta / mp.pi / ((x - W0.real) ** 2 + eta ** 2) for x in r]
    assert all(abs(sum(dens[sg]) - 1) < 1e-10 and min(dens[sg]) >= 0 for sg in (1, -1))
    assert abs(sum((p - m) * f for p, m, f in zip(dens[1], dens[-1], F)) - s * q / (mp.pi * eta)) < 1e-10
    G = lambda z: sum((p - m) / (z - x) for p, m, x in zip(dens[1], dens[-1], r))
    assert all(abs(G(z)) < 1e-10 for z in zs)
    for z in (mp.mpc(0, 5), mp.mpc(2, 1), mp.mpc(-3, 0.5)):
        b = abs(B0(disc(W0, z)))
        assert abs(G(z)) <= 4 * eta * b / ((1 - b ** 2) * abs(z - mp.conj(W0)) ** 2) + 1e-10


def test_lean_count_bound():
    """exists_le_ambiguity_of_card rests on: from some k0 on the factors increase, so n nodes do no better than the first k0 + n."""
    beta, w, kap = 5.0, 1.2 + 0.9j, 0.5
    f = lambda k: abs(w - 1j * 2 * np.pi / beta * (k + kap)) / abs(w + 1j * 2 * np.pi / beta * (k + kap))
    k0 = next(k for k in range(100) if 2 * np.pi / beta * (k + kap) >= abs(w)) + 1
    t = f(np.arange(400))
    assert np.all(np.diff(t[k0:]) >= 0)
    rng = np.random.default_rng(5)
    for n in (1, 3, 10):
        for _ in range(200):
            assert np.prod(t[rng.choice(200, n, replace=False)]) >= np.prod(t[:k0 + n]) * (1 - 1e-12)


# ---- statements of the manuscript that are new in Phase 5
def test_random_noise_brackets_the_law():
    rn = module(ROOT / "experiments/phase5/random_noise.py")
    r = rn.run(5.0, 1.0, 0.7, 40)
    assert r["lower_over_law"] < 1 < r["upper_over_law"] and r["KL"] <= 0.021 and r["noise_over_bias"] <= 0.051
    rec = json.loads((ROOT / "results/phase5/random_noise.json").read_text())["rows"]
    for key in {(x["beta"], x["E0"]) for x in rec}:                  # the bracket closes as L grows
        w = [x["upper_over_law"] / x["lower_over_law"] for x in sorted(rec, key=lambda x: x["L"]) if (x["beta"], x["E0"]) == key]
        assert all(b < a * 1.005 for a, b in zip(w, w[1:]))


def finite_band(beta, eta, E0, c0, L, kappa=0.5):
    """L^p pi eta |int F d sigma| for the pair of the proof (best of the two m), and max |G|/2 over the unused nodes, relative to eps."""
    R, N, zs = c0 * L, L, complex(E0, eta)
    w = 2 * np.pi / beta * (np.arange(N + 4000) + kappa)
    zeta = lambda z: R / (z + np.sqrt(z - R + 0j) * np.sqrt(z + R + 0j))
    b = lambda z, u: (zeta(z) - zeta(u)) / (1 - zeta(z) * np.conj(zeta(u)))
    blas = lambda z: np.prod(b(z, 1j * w[:N]) * b(z, -1j * w[:N]))
    dz = -zeta(zs) / (np.sqrt(zs - R) * np.sqrt(zs + R))
    phi = dz / (1 - abs(zeta(zs)) ** 2) * b(zs, zs.conjugate()) / (2j * eta)
    m0, best, noise = int(np.ceil(2 * L / np.arcsinh(2 * np.pi / (beta * c0)))), 0, 0
    for m in (m0, m0 + 1):
        best = max(best, eta * abs((2 * eta * zeta(zs) ** m * blas(zs) * phi).imag))
        z = 1j * w[N:]
        far = np.abs(b(z, zs) * b(z, zs.conjugate()) / ((z - zs) * (z - zs.conjugate())))
        noise = max(noise, np.max(eta * far * np.exp(m * np.log(np.abs(zeta(z))) + L)))
    return best * L ** (beta * eta / np.pi), noise


@pytest.mark.parametrize("beta,eta,E0,c0", [(5, 1, 0.3, 1.0), (5, 1, 0, 0.3), (20, 0.25, 1, 4.0)])
def test_finite_band_pair(beta, eta, E0, c0):
    v, noise = zip(*(finite_band(beta, eta, E0, c0, L) for L in (30, 60, 100, 200, 300, 500, 1000)))
    assert max(noise) < 1                                          # admissible: |G| <= 2 eps at every unused node
    assert min(v) > 0.5 * max(v) > 0                               # L^p D stays bounded below; the phase of G costs at most sqrt 2


# ---- the quality gate
def gate_copy(tmp, edit=None, bib=None):
    r = tmp / "repo"
    for d in ("paper", "lean/HerglotzOR", "docs", "experiments/phase4", "src", "upstream"):
        shutil.copytree(ROOT / d, r / d, ignore=shutil.ignore_patterns("__pycache__", ".lake", "*.log", "*.aux"))
    for f in ("README.md", "lean/HerglotzOR.lean", "lean/lakefile.toml", "lean/lake-manifest.json", "lean/lean-toolchain", "lean/VERIFIED.json"):
        shutil.copy(ROOT / f, r / f)
    if edit:
        f = r / "paper/main.tex"
        t = f.read_text()
        assert edit[0] in t
        f.write_text(t.replace(edit[0], edit[1], 1))
    if bib:
        f = r / "paper/references.bib"
        f.write_text(f.read_text() + bib)
    return {n: (st, p) for n, st, p in quality_gate.run(r)}


def test_gate_accepts_the_manuscript(tmp_path):
    assert [n for n, (st, _) in gate_copy(tmp_path).items() if st == "FAIL"] == []


@pytest.mark.parametrize("check,edit,bib", [
    ("numbers come from results/", (r"\resLimitRatio\ times", "1.31 times"), None),
    ("structure and abstract", (r"\end{abstract}", "word " * 30 + r"\end{abstract}"), None),
    ("labels, figures and tables", (r"\cref{lem:duality}", r"\cref{lem:nothere}"), None),
    ("every statement has a proof", ("\\begin{proof}\nA difference of probabilities", "\nA difference of probabilities"), None),
    ("bibliography", (r"\cite{Clark}", r"\cite{Clarke}"), None),
    ("bibliography", None, "\n@article{Ghost, author={A}, title={B}, year={2000}}\n"),
    ("language", ("The proofs below are complete.", "The proofs below are complete and clearly correct."), None),
    ("language", ("The proofs below are complete.", "All our theorems are formally verified."), None),
    ("Lean and manuscript agree", (r"\texttt{exists\_pair}", r"\texttt{exists\_triple}"), None),
    ("Lean and manuscript agree", (r"\begin{lemma}\label{lem:eq1}", r"\begin{lemma}[\lean]\label{lem:eq1}"), None),
    ("figures", ("figures/fig6_matrix", "figures/fig7_matrix"), None),
])
def test_gate_catches(tmp_path, check, edit, bib):
    assert gate_copy(tmp_path, edit, bib)[check][0] == "FAIL"


def test_gate_catches_sorry_and_protocol(tmp_path):
    gate_copy(tmp_path)
    r = tmp_path / "repo"
    f = r / "lean/HerglotzOR/Basic.lean"
    f.write_text(f.read_text() + "\ntheorem cheat : 1 = 2 := by sorry\n")
    p = r / "docs/PROTOCOL_EXPERIMENTS.md"
    p.write_text(p.read_text() + "\nchanged\n")
    out = {n: st for n, st, _ in quality_gate.run(r)}
    assert out["Lean and manuscript agree"] == out["Lean sources are the verified ones"] == "FAIL" and out["protocol frozen, upstream untouched"] == "FAIL"


def test_review_stamp_notices_changes(tmp_path):
    gate_copy(tmp_path)
    g = quality_gate.Gate(tmp_path / "repo")
    d = g.digest()
    f = tmp_path / "repo/paper/main.tex"
    f.write_text(f.read_text() + "\n% a comment changes nothing\n")
    assert quality_gate.Gate(tmp_path / "repo").digest() == d
    f.write_text(f.read_text().replace("minimax", "Minimax", 1))
    assert quality_gate.Gate(tmp_path / "repo").digest() != d


# ---- the hooks of .claude/settings.json
def hook(event, **payload):
    r = subprocess.run([sys.executable, str(ROOT / ".claude/hooks/q1.py"), event], input=json.dumps(payload), capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    return json.loads(r.stdout) if r.stdout.strip() else {}


def test_hooks_are_wired():
    cfg = json.loads((ROOT / ".claude/settings.json").read_text())["hooks"]
    assert {(e, m.get("matcher", ""), h["command"].split()[-1]) for e, ms in cfg.items() for m in ms for h in m["hooks"]} == {
        ("PreToolUse", "Edit|Write", "guard"), ("PreToolUse", "Bash", "push"), ("PostToolUse", "Edit|Write", "edit"), ("Stop", "", "stop")}


@pytest.mark.parametrize("path,denied", [("docs/PROTOCOL_EXPERIMENTS.md", True), ("experiments/phase4/common.py", True), ("/tmp/bo_big_ref/lean/x.lean", True),
                                         ("paper/main.tex", False), ("docs/THEORY.md", False)])
def test_guard(path, denied):
    out = hook("guard", tool_input=dict(file_path=str(ROOT / path)))
    assert (out.get("hookSpecificOutput", {}).get("permissionDecision") == "deny") == denied


def test_push_detection():
    q1 = module(ROOT / ".claude/hooks/q1.py")
    assert all(map(q1.is_push, ["git push", "git add -A && git push -u origin x", "cd a; git -C /x push", "for i in 1; do git push; done", "timeout 100 git push origin y",
                                'git commit -m "a b" && git push']))
    assert not any(map(q1.is_push, ["ls", "echo 'git push'", "cat > f <<'E'\ngit push now\nE\nls", "git push --no-verify", 'git commit -m "then git push"', "git stash push"]))


def test_stop_does_not_loop():
    assert hook("stop", stop_hook_active=True) == {}
