"""Formulas of docs/THEORY.md section 2.  [NUM]: consistency checks, not proofs."""
import glob
import json
import math
import pathlib

import mpmath as mp
import pytest

from herglotzor.continuum import Window
from herglotzor.multiband import Multiband
from herglotzor.potential import Arcs, band_segments, ray_segment

DPS = 50
ROOT = pathlib.Path(__file__).resolve().parents[1]


@pytest.mark.parametrize("bands,zeros,M,modes", [
    ([(1, 2)], [1j, -1j, 3j, -3j], (4,), 40),
    ([(-3, -2), (1, "1.5")], [2j, -2j, 5j, -5j], (2, 2), 36),
    ([(-3, -2), (1, "1.5")], [2j, -2j, mp.mpc(1, 4), mp.mpc(1, -4)], (1, 3), 36)])
def test_lemma_2_3_and_2_4(bands, zeros, M, modes):
    """|h| constant on each band, max 1; R has no jump on the bands and equals its partial fraction expansion."""
    H, g, tol = Multiband(bands, zeros, M, modes), len(bands), mp.mpf(10) ** -30
    ph = [mp.mpf("0.3"), mp.mpf("1.1"), mp.mpf("2.9")]
    assert abs(max(H.c)) < mp.mpf(10) ** -45
    for k in range(g):
        for p in ph:
            assert abs(abs(H.h(None, (k, p))) - mp.exp(H.c[k])) < tol
            assert abs(H.h(None, (k, p)) - mp.conj(H.h(None, (k, -p)))) < tol
            assert abs(H.R(None, (k, p)) - H.R(None, (k, -p))) < tol * 100
            assert abs(mp.im(H.R(None, (k, p)))) < tol * 100
    rinf = H.R(mp.mpf(10) ** 60)
    for z in (mp.mpc("0.3", "0.2"), mp.mpf("0.2"), mp.mpc(7, -3)):
        assert abs(H.R(z) - rinf - sum(1 / H.dh(j) / (z - x) for j, x in enumerate(H.zeros))) < mp.mpf(10) ** -40
        assert abs(H.h(z)) < 1


@pytest.mark.parametrize("w2", [None, 4])
def test_lemma_2_2_exponentially_small_discretisation_error(w2):
    """One band [1,5]: the Green function is explicit, so |B_n| can be compared with exp(-NV) |2 T_m|."""
    mp.mp.dps = 30
    W = Window([(1, 5)], 1, w2, 40)
    J = Multiband.__new__(Multiband)
    J.bands = [(mp.mpf(1), mp.mpf(5))]
    green = lambda z, a: -mp.log(abs((1 / J.w(0, z) - 1 / J.w(0, a)) / (1 - 1 / (J.w(0, z) * mp.conj(J.w(0, a))))))
    err = []
    for n in (2, 4, 6):
        m = 2 * n if W.ray else n
        up = [W.node(mp.mpf(2 * j - 1) / (2 * m)) for j in range(1, m + 1)]
        zer = up if W.ray else up + [mp.conj(z) for z in up]
        t = mp.mpf("0.137")
        on = -sum(green(W.node(t), a) for a in zer) + 2 * n * W.V - mp.log(abs(2 * mp.cos(m * mp.pi * t)))
        off = -sum(green(mp.mpf(0), a) for a in zer) + 2 * n * W.V * W.gamma
        err.append(max(abs(on), abs(off)))
    assert err[1] < err[0] / 5 and err[2] < err[1] / 5 and err[2] < mp.mpf("1e-3")


@pytest.mark.parametrize("a,b,w,n", [(1, 5, 1, 60), ("0.2", 3, "1.7", 60), (2, "2.5", "0.3", 120)])
def test_2_8_recovers_bo_big_theorem_13(a, b, w, n):
    """Geometric convergence in n was checked for the last, nearly degenerate case (1e-6, 1e-9, 1e-12, 1e-16)."""
    a, b, w = map(mp.mpf, (a, b, w))
    ta, tb = a / mp.sqrt(a * a + w * w), b / mp.sqrt(b * b + w * w)
    lam = (1 + ta) * (1 - tb) / ((1 - ta) * (1 + tb))
    phi = mp.asin(mp.sqrt(ta * (1 + tb) / (tb * (1 + ta))))
    f = lambda t: 1 / mp.sqrt((1 - t * t) * (ta - t) * (tb - t))
    I = lambda lo, hi: mp.quad(f, [lo, (lo + hi) / 2, hi])
    assert abs(I(0, ta) / I(-1, ta) - mp.ellipf(phi, lam) / mp.ellipk(lam)) < mp.mpf(10) ** -20
    mp.mp.dps = 30
    W = Window([(a, b)], w, None, n)
    assert abs(W.gamma - mp.ellipf(phi, lam) / mp.ellipk(lam)) < mp.mpf(10) ** -12
    assert abs(1 / (2 * W.V) - mp.ellipk(1 - lam) / (2 * mp.pi * mp.ellipk(lam))) < mp.mpf(10) ** -12


def test_theorem_2_encloses_the_certified_values():
    files = sorted(glob.glob(str(ROOT / "results/phase2/t2_check_*.json")))
    assert len(files) == 5
    for f in files:
        for r in json.load(open(f))["rows"]:
            assert 1 <= r["upper_over_delta"] < 6 and 1 <= r["delta_over_lower"] < 6


@pytest.mark.parametrize("case", ["above", "asym", "internal", "three", "one_band"])
def test_theorem_2c_short_designs(case):
    recs = [json.load(open(f)) for f in glob.glob(str(ROOT / f"results/phase1/1a/{case}_e*.json"))]
    sb, so = band_segments([tuple(b) for b in recs[0]["bands"]]), ray_segment(*recs[0]["omega"])
    A, fl = Arcs(sb + so, 24), [False] * len(sb) + [True] * len(so)
    _, f = A.harmonic_measure(fl)
    _, fg = A.green()
    q = sum(float(m) for m, o in zip(A.masses(f), fl) if o)
    k0 = min(abs(float(fg[A.off[a] + j])) / abs(float(f[A.off[a] + j]) / q) for a, o in enumerate(fl) if o for j in range(24))
    seen = 0
    for r in recs:
        for n, v in (r.get("n_ratios") or {}).items():
            d = r["eps_exponent"] * math.log(10) - 2 * int(n) / q
            if d > 0 and v:
                seen += 1
                assert math.log(v) >= k0 * d
    assert seen >= 5


def test_proposition_4_2_rule_without_conjugate_nodes():
    H = Multiband([(-3, -2), (1, "1.5")], [2j, 5j, mp.mpc(0, 3)], (1, 2), 36)
    for k in range(2):
        for p in (mp.mpf("0.3"), mp.mpf("1.1"), mp.mpf("2.9")):
            assert abs(H.R(None, (k, p)) - H.R(None, (k, -p))) < mp.mpf(10) ** -28
    rinf = H.R(mp.mpf(10) ** 60)
    for z in (mp.mpc("0.3", "0.2"), mp.mpf("0.2"), mp.mpc(7, -3)):
        assert abs(H.R(z) - rinf - sum(1 / H.dh(j) / (z - x) for j, x in enumerate(H.zeros))) < mp.mpf(10) ** -40


@pytest.mark.parametrize("th", ["0.01", "0.7", "1.5"])
def test_proposition_4_1_norm_inequality(th):
    th = mp.mpf(th)
    P1, P2 = mp.matrix([[1, 0], [0, 0]]), mp.matrix([[mp.cos(th) ** 2, mp.cos(th) * mp.sin(th)], [mp.cos(th) * mp.sin(th), mp.sin(th) ** 2]])
    best = min(mp.svd_c(P1 + mp.mpc(x, y) * P2, compute_uv=False)[0] for x in mp.linspace(-2, 1, 25) for y in (-1, 0, mp.mpf("0.3")))
    assert best >= mp.sin(th) - mp.mpf(10) ** -40
