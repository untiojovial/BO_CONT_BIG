"""Regression tests for the solver errors found while piloting Phase 4 (E-017), and checks of the competing estimators."""
import numpy as np
import pytest
from flint import acb, arb, ctx

from herglotzor.estimators import Setting, cauchy, poisson
from herglotzor.recovery import Omega, Problem, certify_lower, certify_upper, solve_ambiguity, working_dps

DPS = 40


def enclosure(P, eps, r, slack):
    old, ctx.dps = ctx.dps, working_dps(eps, 1e-15)
    up, lo = certify_upper(P, eps, r, slack=slack), certify_lower(P, eps, r, slack=slack)
    ctx.dps = old
    return up, lo


@pytest.mark.parametrize("N, m", [(32, 8), (32, 14), (None, 10)])
def test_wide_band_contacts_near_the_edges(N, m):
    """E-017: the scan of the residual stopped at the band edges; the answer depended on the starting nodes in the 5th digit."""
    P = Problem([], [(arb(-9), arb(9))], Omega("matsubara", beta=arb(7), N=N), ("lorentz", arb(-0.5), arb(0.625)))
    r = solve_ambiguity(P, "1e-4", keys=list(range(m)), tol=1e-12)
    up, lo = enclosure(P, "1e-4", r, "1e-11")
    assert up is not None and lo is not None and lo <= r.value <= up
    ref = Problem([], P.bands, Omega("matsubara", beta=arb(7), N=20), P.target)
    s = solve_ambiguity(ref, "1e-4", tol=1e-12)
    assert abs(float(s.value / r.value) - 1) < 1e-9               # the active nodes are among the first 20 in all the cases


def test_list_of_nodes_uses_every_node():
    """E-017: with a starting subset, the nodes left out of a finite list were never looked at."""
    nodes = [acb(0, arb(1 + i / 8)) for i in range(33)]
    P = Problem([arb(0)], [(arb(1), arb(3))], Omega("list", nodes=nodes), ("atom", 0))
    a, b = solve_ambiguity(P, "1e-3", keys=[0, 15], tol=1e-9), solve_ambiguity(P, "1e-3", tol=1e-9)
    assert abs(float(a.value / b.value) - 1) < 1e-7


@pytest.mark.parametrize("eps, value", [("0.36", 1), ("2", 1), ("0.2", None)])
def test_noise_so_large_that_the_data_are_useless(eps, value):
    """Phase 4, amendment 1: with no active node the solver crashed.  Delta = 1 once 2 eps >= |G(delta_0 - delta_1)(i)| = 1/sqrt 2."""
    P = Problem([arb(0)], [(arb(1), arb(2))], Omega("ray", w1=arb(1), w2=arb(4)), ("atom", 0))
    r = solve_ambiguity(P, eps, tol=1e-13)
    up, lo = enclosure(P, eps, r, "1e-8")
    assert up is not None and lo is not None
    assert abs(float(r.value) - 1) < 1e-8 if value else float(r.value) < 0.7


def test_certificate_beyond_double_precision():
    P = Problem([arb(0)], [(arb(1), arb(3))], Omega("matsubara", beta=arb(4)), ("atom", 0))
    r = solve_ambiguity(P, "1e-3", tol=1e-50)
    old, ctx.dps = ctx.dps, working_dps("1e-3", 1e-50)
    up, lo = certify_upper(P, "1e-3", r, slack="1e-45"), certify_lower(P, "1e-3", r, slack="1e-45")
    assert lo < up and (up - lo) / lo < arb("1e-43")
    ctx.dps = old


@pytest.fixture(scope="module")
def setting():
    S = Setting(-3.0, 3.0, 8.0, 12, 0.5, 1e-3)
    r = np.linspace(-2.5, 2.0, 40)
    m = np.exp(-(r - 0.4) ** 2)
    return S, r, m / m.sum()


def test_minimax_is_certified_and_optimal_among_affine_rules(setting):
    S, r, m = setting
    F = poisson(0.75, S.eta, S.r)
    T, half, pts, width = S.minimax(0.75)
    assert width < 1e-5 and T.worst_case(S.r, S.z, F, S.eps) <= half * (1 + 1e-9)
    _, w1, _, w2 = S.backus_gilbert(0.75, 10.0 ** np.arange(-6, 7))
    assert half <= w2 <= w1
    x, w = pts[:, 0], pts[:, 1]                                    # least favourable pair: indistinguishable, and Delta apart
    assert abs(w.sum()) < 1e-9 and abs(w).sum() <= 2 + 1e-9 and abs(cauchy(x, w, S.z)).max() <= 2 * S.eps * (1 + 1e-6)
    assert abs(poisson(0.75, S.eta, x) @ w - 2 * half) < 1e-5 * half
    assert abs(T(cauchy(r, m, S.z)) - poisson(0.75, S.eta, r) @ m) <= half


def test_nevanlinna_pick_disc(setting):
    """Exact data: the disc contains the truth, and its radius is the noiseless value |prod (z*-z_k)/(z*-conj z_k)| times the free disc."""
    S, r, m = setting
    y, z = cauchy(r, m, S.z), 0.75 + 0.5j
    c, rad, used = S.nevanlinna_pick(y, [0.75])
    assert used == 12 and abs(c[0] - poisson(0.75, S.eta, r) @ m) <= rad[0] < 1e-3
    c1, rad1, used1 = S.nevanlinna_pick(np.where(np.arange(12) < 1, y, 2j), [0.75])     # Im G > 0 is not causal: only one datum is used
    assert used1 == 1
    w = -y[0]                                                      # one datum, by hand: {(w - conj(w) t)/(1 - t) : |t| <= |b|}, b = (z - z0)/(z - conj z0)
    b = abs((z - S.z[0]) / (z - S.z[0].conjugate()))
    assert abs(rad1[0] - 2 * w.imag * b / (1 - b * b) / np.pi) < 1e-12
    assert abs(c1[0] - w.imag * (1 + b * b) / (1 - b * b) / np.pi) < 1e-12


def test_regularised_competitors_on_nearly_exact_data(setting):
    S, r, m = setting
    S.tikhonov_prepare()
    S.projection_prepare()
    y, F = cauchy(r, m, S.z), poisson(0.75, S.eta, r) @ m
    assert abs(S.projection(y, [0.75])[0] - F) < 5e-3
    assert abs(S.tikhonov(y, [0.75])[0] - F) < 5e-2
    rng = np.random.default_rng(0)
    for _ in range(20):                                            # Morozov with a safety factor never fits the noise
        u = np.sqrt(rng.random(12)) * np.exp(2j * np.pi * rng.random(12))
        assert abs(S.tikhonov(y + S.eps * u, [0.75])[0] - F) < 0.1


def test_final_results_belong_to_the_frozen_protocol():
    """Every final record carries the SHA-256 of the protocol, and the frozen files have not changed since."""
    import hashlib
    import json
    import pathlib
    root = pathlib.Path(__file__).resolve().parents[1]
    frozen = json.loads((root / "experiments/phase4/FREEZE.json").read_text())["sha256"]
    for name, sha in frozen.items():
        assert hashlib.sha256((root / name).read_bytes()).hexdigest() == sha, name
    records = sorted((root / "results/phase4").glob("bench*/*.json"))
    assert len(records) >= 45
    for f in records:
        r = json.loads(f.read_text())
        assert r["mode"] == "final" and r["protocol_sha256"] == frozen["docs/PROTOCOL_EXPERIMENTS.md"], f.name
