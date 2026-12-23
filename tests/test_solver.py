"""Independent checks of the Phase 1 numerics."""
import math

import mpmath as mp
import numpy as np
import pytest
from flint import acb, arb, arb_mat, ctx

from herglotzor.certify import PoleSum, sup_leq
from herglotzor.constrained import (U_gapless, U_gapless_closed, U_halfline_closed, minimise, predict, predict_even)
from herglotzor.potential import harmonic_exponent
from herglotzor.recovery import (Omega, Problem, certify_lower, certify_upper, solve_ambiguity, working_dps)
from herglotzor.socp import solve


def one_band(beta, b, N=None):
    return Problem([arb(0)], [(arb(1), None if b is None else arb(b))], Omega("matsubara", beta=arb(beta), N=N), ("atom", 0))


def test_against_clarabel():
    """Same grid problem in double precision with an unrelated solver."""
    cp = pytest.importorskip("cvxpy")
    ctx.dps = 60
    r = [0.0] + list(3 - 2 * np.cos(np.pi * np.arange(40) / 39))
    om = [(2 * k + 1) * math.pi / 5 for k in range(6)]
    rows = [[1.0] + [x for w in om for x in ((1 / (1j * w - s)).real, -(1 / (1j * w - s)).imag)] for s in r]
    F = np.array([1.0] + [0.0] * 40)
    s = solve(arb_mat([[arb(x) for x in row] for row in rows]), [arb(x) for x in F], [([1 + 2 * j, 2 + 2 * j], arb(1e-3)) for j in range(6)])
    v, E = cp.Variable(13), cp.Variable()
    pr = cp.Problem(cp.Minimize(E + 1e-3 * sum(cp.norm(v[[1 + 2 * j, 2 + 2 * j]]) for j in range(6))), [cp.abs(F - np.array(rows) @ v) <= E])
    pr.solve(solver="CLARABEL")
    assert abs(float(s.value) - pr.value) < 1e-7


@pytest.mark.parametrize("n", [1, 2, 3])
def test_small_noise_matches_bo_big(n):
    """n nodes, eps = 1e-10 < eps*: Delta_eps = sech^2(sum h(w_j)) + 2 eps |gamma|_1 (BO_Big Thms 2, 4).
    Tolerance 1e-13 relative: ten times the duality gap requested from the solver."""
    mp.mp.dps = 50
    a, b, beta = mp.mpf(1), mp.mpf(5), mp.mpf(5)
    h = lambda w: mp.acosh((a * mp.sqrt(b * b + w * w) + b * mp.sqrt(a * a + w * w)) / ((b - a) * w))
    exact = mp.sech(sum(h((2 * k + 1) * mp.pi / beta) for k in range(n))) ** 2
    r = solve_ambiguity(one_band(5, 5, N=n), "1e-10", tol=1e-14)
    l1 = sum((abs(g) for g in r.gamma), arb(0))
    exact += 2 * mp.mpf(10) ** -10 * mp.mpf(l1.str(30, radius=False))
    assert abs(mp.mpf(r.value.str(40, radius=False)) - exact) / exact < 1e-13


@pytest.mark.parametrize("b,e", [(5, 4), (5, 10), (None, 4)])
def test_certified_enclosure(b, e):
    P, eps = one_band(5, b), f"1e-{e}"
    r = solve_ambiguity(P, eps)
    ctx.dps = working_dps(eps, 1e-15)
    lo, up = certify_lower(P, eps, r), certify_upper(P, eps, r)
    assert lo is not None and up is not None
    assert float((up.upper() - lo.lower()) / lo.lower()) < 1e-10


def test_certificate_rejects_false_bound():
    ctx.dps = 40
    f = PoleSum(0, [1], [acb(0, 1)])           # 1/(i-y), |f| = 1/sqrt(1+y^2), sup = 1 at y = 0
    assert sup_leq(f, arb(-3), arb(5), arb("1.0000001"), "abs")
    assert not sup_leq(f, arb(-3), arb(5), arb("0.9999999"), "abs")


def test_certify_upper_rejects_tampered_rule():
    P, eps = one_band(5, 5), "1e-4"
    r = solve_ambiguity(P, eps)
    ctx.dps = working_dps(eps, 1e-15)
    r.c = r.c * (1 + arb("1e-6"))
    assert certify_upper(P, eps, r) is None


def test_harmonic_exponent_matches_bo_big():
    ctx.dps = mp.mp.dps = 40
    a, b, w = mp.mpf(1), mp.mpf(2), mp.mpf(3)
    ta, tb = a / mp.sqrt(a * a + w * w), b / mp.sqrt(b * b + w * w)
    lam, s2 = (1 + ta) * (1 - tb) / ((1 - ta) * (1 + tb)), ta * (1 + tb) / (tb * (1 + ta))
    exact = mp.ellipf(mp.asin(mp.sqrt(s2)), lam) / mp.ellipk(lam)
    g = harmonic_exponent([(1, 2)], 3, n=60)
    assert abs(mp.mpf(g.mid().str(38, radius=False)) - exact) < mp.mpf(10) ** -33


@pytest.mark.parametrize("a,beta,L", [(1.0, 5.0, 9.0), (0.3, 20.0, 500.0), (1.0, 5.0, 3.0)])
def test_halfline_closed_form(a, beta, L):
    U, ws = predict([(a, None)], beta, L)
    Uc, wc = U_halfline_closed(a, beta, L)
    assert abs(U - Uc) < 1e-7 * Uc and abs(ws - wc) < 1e-4 * (1 + wc)


@pytest.mark.parametrize("eta,beta,L", [(1.0, 5.0, 10.0), (0.1, 50.0, 200.0)])
def test_gapless_closed_form(eta, beta, L):
    U, ws = minimise(lambda w: U_gapless(eta, beta, L, ws=w), 1.0001 * eta, 100 * L / beta, 1e-7)
    assert abs(U - U_gapless_closed(eta, beta, L)) < 1e-9 * U and abs(ws - 2 * L / beta) < 1e-4 * ws


def test_gapless_is_limit_of_wide_band():
    U, _ = predict_even((0.0, 400.0 ** 2), -1.0, 5.0, 18.42)
    assert abs(U - U_gapless_closed(1.0, 5.0, 18.42)) < 1e-3


@pytest.mark.parametrize("bands", [[(-2, -1), (1, 2)], [(-3, -1.5), (1, 2)]])
def test_ray_lower_bound_is_feasible_on_all_of_omega(bands):
    """Regression (E-010): the dual measure must satisfy |G| <= 2 eps on the whole segment, also beyond the active nodes."""
    eps = arb("1e-2")
    P = Problem([arb(0)], [(arb(a), arb(b)) for a, b in bands], Omega("ray", w1=arb(1), w2=arb(4)), ("atom", 0))
    r = solve_ambiguity(P, eps, tol=1e-10)
    ctx.dps = 60
    lift = max(1.0, float(sum((abs(x) for _, _, x in r.measure), arb(0))) / 2)
    obj = float(sum((x for a, _, x in r.measure if a is not None), arb(0)))
    for i in range(601):
        z = acb(0, 1 + arb(3) * i / 600)
        g = float(abs(sum((x / (z - q) for _, q, x in r.measure), acb(0))) / (2 * eps))
        lift = max(lift, g)
    assert obj / lift >= float(r.lower) * (1 - 1e-9)
