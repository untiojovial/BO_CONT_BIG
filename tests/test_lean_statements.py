"""The definitions and closed forms of lean/HerglotzOR, transcribed and compared with independent numerics.

Lean checks the proofs; these tests check that the statements say what the paper says."""
import mpmath as mp
import numpy as np
import pytest
from flint import arb, arb_mat, ctx
from scipy.optimize import linprog

from herglotzor.socp import solve

DPS = 90


def minimax(points, F, nodes, eps):
    """Ambiguity on a finite spectrum, from the primal cone program (value = Delta / 2)."""
    rows = [[arb(1)] + [x for z in nodes for x in ((1 / (z - r)).real, -(1 / (z - r)).imag)] for r in points]
    A = arb_mat([[arb(mp.nstr(x, 80)) if isinstance(x, mp.mpf) else x for x in row] for row in rows])
    groups = [([1 + 2 * j, 2 + 2 * j], arb(eps)) for j in range(len(nodes))]
    return 2 * mp.mpf(solve(A, [arb(f) for f in F], groups).value.mid().str(30, radius=False))


@pytest.mark.parametrize("eps, expected", [("0.01", "0.4"), ("0.1", "0.625"), ("0.25", "1"), ("0.4", "1")])
def test_example_ambiguity(eps, expected):
    """example_ambiguity: 3/8 + 5 eps / 2 up to eps* = 1/4; beyond it the value stays at the trivial maximum 1."""
    got = minimax([-2, -1, 0, 1, 2], [0, 0, 1, 0, 0], [mp.mpc(0, 1)], eps)
    assert abs(got - mp.mpf(expected)) < mp.mpf(10) ** -10


def witness(P1, P2):
    """Largest gap of the mass at 0 with noiseless matrix data at z = i: variables mu1, mu1' on {0,1}, mu2, mu2' on {0,2,3}."""
    k = lambda r: 1 / (1j - r)
    cols = [(k(0), P1, 1, 1), (k(1), P1, 0, 1), (k(0), P1, -1, 2), (k(1), P1, 0, 2)]
    cols += [(k(0), P2, 1, 3), (k(2), P2, 0, 3), (k(3), P2, 0, 3), (k(0), P2, -1, 4), (k(2), P2, 0, 4), (k(3), P2, 0, 4)]
    A, b = [], []
    for i in range(2):
        for j in range(2):
            v = [c * P[i, j] * (1 if s in (1, 3) else -1) for c, P, _, s in cols]
            A += [[x.real for x in v], [x.imag for x in v]]
            b += [0, 0]
    for s in (1, 2, 3, 4):
        A.append([1.0 if c[3] == s else 0.0 for c in cols])
        b.append(1)
    return -linprog([-c[2] for c in cols], A_eq=np.array(A), b_eq=b, bounds=(0, None), method="highs").fun


def test_witness():
    """witness_rotated and witness_aligned."""
    e, t = np.array([1.0, 0.0]), np.array([0.6, 0.8])
    P, Q = np.outer(e, e), np.outer(t, t)
    assert np.linalg.norm(P @ Q - Q @ P) > 0.1
    assert abs(witness(P, Q)) < 1e-12
    assert abs(witness(P, P) - 1 / 15) < 1e-12


def gap_data(a, om):
    """gapProduct and the terms of gapWeight."""
    sg = [mp.sqrt(a * a + w * w) for w in om]
    q = mp.fprod((s - a) / (s + a) for s in sg)
    cross = [mp.fprod((sg[j] + sg[i]) / (sg[j] - sg[i]) for i in range(len(om)) if i != j) for j in range(len(om))]
    return sg, q, cross


@pytest.mark.parametrize("a, beta, N", [("1", 5, 1), ("1", 5, 4), ("0.4", 11, 6)])
def test_gapped_rule(a, beta, N):
    """exists_gapped_rule: R = 2 - sum 4 s_j^2 c_j / (r^2 + w_j^2) is at most 2 for |r| >= a and q + 1/q at 0 in modulus;
    ambiguity_le_gapped lies above the ambiguity computed on a grid of three bands."""
    a = mp.mpf(a)
    om = [(2 * k + 1) * mp.pi / beta for k in range(N)]
    sg, q, cross = gap_data(a, om)
    R = lambda r: 2 - mp.fsum(4 * s * s * c / (r * r + w * w) for s, c, w in zip(sg, cross, om))
    assert abs(abs(R(mp.mpf(0))) / (q + 1 / q) - 1) < mp.mpf(10) ** -30
    grid = [a + mp.mpf(j) ** 2 / 40 for j in range(200)]
    assert max(abs(R(r)) for r in grid) <= 2 + mp.mpf(10) ** -25
    weight = mp.fsum(4 * s * s / w * abs(c) for s, c, w in zip(sg, cross, om))
    pts = [mp.mpf(0)] + [a * (1 + mp.mpf(j) / 8) for j in range(9)] + [a * (3 + mp.mpf(j) / 8) for j in range(9)] + [-a * (1 + mp.mpf(j) / 4) for j in range(9)]
    eps = "0.001"
    got = minimax(pts, [1] + [0] * (len(pts) - 1), [mp.mpc(0, w) for w in om], eps)
    assert 0 < got <= 2 * q * (2 + mp.mpf(eps) * weight)


@pytest.mark.parametrize("beta, kappa, w", [(5, "0.5", ("0", "0.7")), (3, "1", ("0.8", "0.5")), (8, "0.3", ("-1.5", "2"))])
def test_lattice(beta, kappa, w):
    """tendsto_blaschkeAbs, prod_lattice_le and sum_residueWeight_le."""
    kappa, E, eta = mp.mpf(kappa), mp.mpf(w[0]), mp.mpf(w[1])
    z = lambda k: mp.mpc(0, 2 * mp.pi / beta * (k + kappa))
    t = mp.mpc(E, eta)
    x = mp.mpf(beta) / (2 * mp.pi) * (-1j * t)
    C = abs(mp.gamma(kappa + x) / mp.gamma(kappa - x))
    p = beta * eta / mp.pi
    q = lambda N: mp.fprod(abs(t - z(k)) / abs(t - mp.conj(z(k))) for k in range(N))
    err = [abs(N ** p * q(N) / C - 1) for N in (200, 800)]
    assert err[1] < err[0] / 3 and err[1] < 0.02
    K = max(abs(z(k) - mp.conj(t)) / abs(z(k) - t) for k in range(200))
    s = 1 + mp.sqrt(2)
    for N in (1, 2, 5, 12, 25):
        prod = [mp.fprod((j + i + 2) / mp.mpf(abs(j - i)) for i in range(N) if i != j) for j in range(N)]
        assert max(prod) <= (N + 1) / mp.mpf(2) * s ** (2 * N - 1)
        total = mp.fsum(2 * z(j).imag * mp.fprod(abs(z(j) - mp.conj(z(i))) / abs(z(j) - z(i)) for i in range(N) if i != j)
                        * abs(z(j) - mp.conj(t)) / abs(z(j) - t) for j in range(N))
        assert total <= K * 2 * mp.pi / beta * N ** 2 * (N + 1) * s ** (2 * N - 1)
