"""Formulas of docs/THEORY.md 1.5-1F and section 3.  [NUM]: consistency checks, not proofs."""
import json
import math
import pathlib

import mpmath as mp
import pytest

from herglotzor.gapped import Gapped

DPS = 50
ROOT = pathlib.Path(__file__).resolve().parents[1]
TOL = mp.mpf(10) ** -40


def split(f, pts):
    return mp.fsum(mp.quad(f, [a, b]) for a, b in zip(pts, pts[1:]))


@pytest.mark.parametrize("y", ["0.4", "1.5"])
def test_lemma_1_5(y):
    """omega_* = 1, lambda = 1; the tail w > 2 is mapped to u = 1/w."""
    y = mp.mpf(y)
    rho = lambda w: mp.mpf(1) if w <= 1 else 2 / mp.pi * mp.asin(1 / w)
    f = lambda w: mp.log(abs((y + w) / (y - w))) * rho(w)
    v = split(f, sorted({mp.mpf(0), mp.mpf(1), y, mp.mpf(2)})) + split(lambda u: f(1 / u) / u ** 2, [mp.mpf(0), mp.mpf(1) / 4, mp.mpf(1) / 2])
    c = min(y, 1)
    assert abs(v - 2 * (c * mp.acosh(1 / c) + mp.asin(c))) < TOL                    # 2 int_0^c arccosh(1/u) du
    assert abs(2 / mp.pi * mp.quad(lambda t: t * mp.cot(t), [0, mp.pi / 2]) - mp.log(2)) < TOL


@pytest.mark.parametrize("y", ["0.4", "1.5"])
def test_lemma_3_1(y):
    """omega_* = 1, lambda = 1, in the variable w = sqrt(omega)."""
    y = mp.sqrt(mp.mpf(y))
    phi = lambda w: 2 * (w - mp.sqrt(max(w * w - 1, 0)))
    f = lambda w: mp.log(abs((y + w) / (y - w))) * phi(w)
    g = lambda u: mp.log(abs((1 + y * u) / (1 - y * u))) / u * 2 / (1 + mp.sqrt(1 - u * u)) if u else 2 * y              # w = 1/u
    v = split(f, sorted({mp.mpf(0), mp.mpf(1), y, mp.mpf(2)})) + split(g, [mp.mpf(0), mp.mpf(1) / 4, mp.mpf(1) / 2])
    c = min(y, 1)
    assert abs(v - mp.pi * (c * mp.sqrt(1 - c * c) + mp.asin(c))) < TOL
    tail = 2 * mp.quad(lambda t: mp.cos(t) / (1 + mp.cos(t)), [0, mp.pi / 2])                     # w = 1/sin t
    assert abs(2 + tail - mp.pi) < TOL                                                             # int phi(w)/w dw


@pytest.mark.parametrize("K", [Gapped("ray", 1), Gapped("two", "0.7"), Gapped("band", 1, 5)], ids=["ray", "two", "band"])
def test_rule_h_plus_inverse(K):
    """R = h + 1/h has no jump on K, |R| <= 2 there, and equals its partial fraction expansion."""
    om = [mp.mpf(x) for x in ("0.6", "1.9", "4")]
    R = lambda z: K.h(z, om) + 1 / K.h(z, om)
    t, d = mp.mpf("1.8"), mp.mpf(10) ** -45
    up, dn = K.h(mp.mpc(t, d), om), K.h(mp.mpc(t, -d), om)
    assert abs(abs(up) - 1) < TOL and abs(up - mp.conj(dn)) < TOL and abs(up + 1 / up - 2 * mp.re(up)) < TOL
    res = []
    for k, w in enumerate(om):
        s = K.s(1j * w)
        dh = K.h(1j * w, [x for x in om if x != w]) * (s - mp.conj(s)) / (2 * mp.re(s) * 2 * s) * K.ds(1j * w)
        assert abs(1 / abs(dh) - K.residue(k, om)) < TOL * 100
        res.append(1 / dh)
    F = lambda z: sum(r / (z - 1j * w) + mp.conj(r) / (z + 1j * w) for r, w in zip(res, om))
    zs = [mp.mpc("0.3", "0.2"), mp.mpc(-3, 1), mp.mpc(2, "-0.4"), mp.mpf(0)]
    c = [R(z) - F(z) for z in zs]
    assert max(abs(x - c[0]) for x in c) < TOL * 100


@pytest.mark.parametrize("w", ["0.4", 3, 50])
def test_green_function_at_the_target(w):
    a, w = mp.mpf("0.7"), mp.mpf(w)
    u = mp.sqrt((mp.sqrt(a * a + w * w) + a) / 2)
    assert abs(-mp.log(abs(Gapped("ray", a).h(mp.mpf(0), [w]))) - mp.log((u + mp.sqrt(a)) / (u - mp.sqrt(a)))) < TOL
    assert abs(-mp.log(abs(Gapped("two", a).h(mp.mpf(0), [w]))) - 2 * mp.asinh(a / w)) < TOL
    for y in (mp.mpf("0.9"), mp.mpf(20)):                                          # a -> 0 kernel, squared to avoid the branch
        s, t = mp.sqrt(-1j * y), mp.sqrt(-1j * w)
        k = mp.log(abs((s + mp.conj(t)) * (s + t) / ((s - t) * (s - mp.conj(t)))))
        assert abs(k - mp.log(abs((mp.sqrt(y) + mp.sqrt(w)) / (mp.sqrt(y) - mp.sqrt(w))))) < TOL


@pytest.mark.parametrize("kind", ["ray", "band", "two"])
def test_theorem_3_encloses_the_certified_values(kind):
    rows = json.loads((ROOT / f"results/phase2/t3_bounds_{kind}.json").read_text())
    assert len(rows) >= 9
    for r in rows:
        assert r["upper_over_delta"] >= 1 and r["delta_over_lower"] >= 1 and r["upper_over_delta"] < 2


def test_theorem_1f_limit_is_approached_from_above():
    x = mp.mpf(5) / (2 * mp.pi)
    lim = (mp.pi / 2) ** (2 * x) * abs(mp.gamma(0.5 + x) / mp.gamma(0.5 - x))
    seq = []
    for e in (6, 8, 10, 12, 14):
        f = ROOT / f"results/phase1/1b_smeared/beta5_eta1_E0_W100_e{e:03d}.json"
        r = json.loads(f.read_text())
        seq.append(float(mp.mpf(r["certified_lower"]) * mp.pi * (e * mp.log(10)) ** (2 * x) / lim))
    assert all(p > q > 1 for p, q in zip(seq, seq[1:]))
