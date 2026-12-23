"""Exp 1C: matrix measures (d=2), double-precision conic solver, eps in [1e-5, 1e-2].  [NUM]

control   scalar collapse: v*Sigma({0})v, full 2x2 data in operator norm  ==  scalar problem
offdiag   Re Sigma_12({0}): full G on C_+ / G_12 on W u conj(W) / G_12 on W in C_+ only
friedrichs  bands S1=[1,2], S2=[3,5] carried by rank-one projections P1, P2 at angle theta
usage: exp1c_matrix.py control|offdiag|friedrichs
"""
import json
import math
import pathlib
import sys

import cvxpy as cp
import numpy as np

OUT = pathlib.Path(__file__).resolve().parents[2] / "results" / "phase1"


def grid(a, b, m):
    return (a + b) / 2 - (b - a) / 2 * np.cos(np.pi * np.arange(m) / (m - 1))


def scalar(rs, F, zs, eps, complex_measure=False):
    """sup Re int F dnu, nu(S)=0, |nu|<=2, |G_nu(z)|<=2 eps.  Real or complex measures on the grid."""
    K = 1 / (np.asarray(zs)[:, None] - rs[None, :])
    n = len(rs)
    if complex_measure:
        x, y = cp.Variable(n), cp.Variable(n)
        t = cp.Variable(n)
        cons = [cp.sum(x) == 0, cp.sum(y) == 0, cp.sum(t) <= 2, cp.norm(cp.vstack([x, y]), axis=0) <= t]
        re, im = K.real @ x - K.imag @ y, K.imag @ x + K.real @ y
    else:
        x = cp.Variable(n)
        cons = [cp.sum(x) == 0, cp.norm1(x) <= 2]
        re, im = K.real @ x, K.imag @ x
    cons.append(cp.norm(cp.vstack([re, im]) / (2 * eps), axis=0) <= 1)
    p = cp.Problem(cp.Maximize(F @ x), cons)
    p.solve(solver="CLARABEL", tol_gap_abs=1e-11, tol_gap_rel=1e-9, tol_feas=1e-10)
    return p.value


def opnorm_le(re, im, t):
    """|| re + i im ||_op <= t for 2x2 affine expressions (real embedding)."""
    M = cp.bmat([[re, -im], [im, re]])
    return cp.sigma_max(M) <= t


def matrix_problem(rs, zs, eps, objective, dirs=None, isotropic=True):
    """Two PSD 2x2 measures with total mass I.  Complex Hermitian = [[a, u+iv],[u-iv, b]]."""
    n = len(rs)
    V = [[cp.Variable(n) for _ in range(4)] for _ in range(2)]      # a, b, u, v
    cons = []
    for a, b, u, v in V:
        # PSD: (a+b)/2 >= |((a-b)/2,u,v)|
        cons += [cp.norm(cp.vstack([(a - b) / 2, u, v]), axis=0) <= (a + b) / 2, cp.sum(a) == 1, cp.sum(b) == 1, cp.sum(u) == 0, cp.sum(v) == 0]
    d = [x - y for x, y in zip(*V)]
    K = 1 / (np.asarray(zs)[:, None] - rs[None, :])
    for k in K:
        R, I = k.real, k.imag
        a, b, u, v = d
        # G = sum k(r) [[a,u+iv],[u-iv,b]]
        re = cp.bmat([[R @ a, R @ u - I @ v], [R @ u + I @ v, R @ b]])
        im = cp.bmat([[I @ a, I @ u + R @ v], [I @ u - R @ v, I @ b]])
        cons.append(opnorm_le(re, im, 2 * eps))
    p = cp.Problem(cp.Maximize(objective(d)), cons)
    p.solve(solver="CLARABEL", tol_gap_abs=1e-10, tol_gap_rel=1e-8, tol_feas=1e-9)
    return p.value


def friedrichs(theta, eps, zs, S1, S2):
    """dSigma = Z delta_0 + P1 dmu1 + P2 dmu2, Z = I - m1 P1 - m2 P2 >= 0.  Data in operator norm.
    Target tr Z = 2 - m1 - m2.  Constraints are divided by 2 eps for conditioning."""
    p1, p2 = np.array([1.0, 0.0]), np.array([math.cos(theta), math.sin(theta)])
    P1, P2 = np.outer(p1, p1), np.outer(p2, p2)
    X = [[cp.Variable(len(S1), nonneg=True), cp.Variable(len(S2), nonneg=True)] for _ in range(2)]
    c2 = math.cos(theta) ** 2
    cons = []
    for x1, x2 in X:        # I - m1 P1 - m2 P2 >= 0  <=>  sqrt(((m1-m2))^2 + 4 m1 m2 c^2) <= 2 - m1 - m2
        cons.append(np.eye(2) - cp.sum(x1) * P1 - cp.sum(x2) * P2 >> 0)
    d1, d2 = X[0][0] - X[1][0], X[0][1] - X[1][1]
    for z in zs:
        k1, k2 = (1 / (z - S1) - 1 / z) / (2 * eps), (1 / (z - S2) - 1 / z) / (2 * eps)
        cons.append(opnorm_le((k1.real @ d1) * P1 + (k2.real @ d2) * P2, (k1.imag @ d1) * P1 + (k2.imag @ d2) * P2, 1))
    p = cp.Problem(cp.Maximize(-cp.sum(d1) - cp.sum(d2)), cons)
    p.solve(solver="CLARABEL", tol_gap_abs=1e-9, tol_gap_rel=1e-6, tol_feas=1e-8)
    return p.value


def main(what):
    OUT.mkdir(parents=True, exist_ok=True)
    rec = []
    beta = 5.0
    zs = [1j * (2 * k + 1) * math.pi / beta for k in range(4)]
    if what == "control":
        rs = np.concatenate([[0.0], grid(1, 5, 25)])
        F = np.eye(len(rs))[0]
        for eps in (1e-1, 1e-2, 1e-3, 1e-4):
            s = scalar(rs, F, zs, eps)
            for th in (0.0, 0.7):
                v = np.array([math.cos(th), math.sin(th)])
                m = matrix_problem(rs, zs, eps, lambda d: v[0] ** 2 * d[0][0] + v[1] ** 2 * d[1][0] + 2 * v[0] * v[1] * d[2][0])
                rec.append(dict(eps=eps, angle=th, scalar=s, matrix=m, rel_diff=abs(m - s) / s))
    elif what == "offdiag":
        rs = np.concatenate([[0.0], grid(1, 5, 31)])
        F = np.eye(len(rs))[0]
        for eps in (1e-1, 1e-2, 1e-3, 1e-4, 1e-5):
            s = scalar(rs, F, zs, eps)
            full = matrix_problem(rs, zs, eps, lambda d: d[2][0]) if eps >= 1e-4 else None
            sym = scalar(rs, F, zs + [z.conjugate() for z in zs], eps, True)
            up = scalar(rs, F, zs, eps, True)
            rec.append(dict(eps=eps, scalar=s, full_matrix=full, g12_symmetric=sym, g12_upper_only=up, gain=up / s))
    elif what == "friedrichs":
        S1, S2 = grid(1, 2, 17), grid(3, 5, 17)
        zs = [1j * w for w in np.geomspace(1, 4, 6)]
        for eps in (1e-1, 1e-2, 1e-3, 1e-4):
            ref = {}
            for name, bg in (("S1", S1), ("S2", S2), ("union", np.concatenate([S1, S2]))):
                rs = np.concatenate([[0.0], bg])
                ref[name] = scalar(rs, np.eye(len(rs))[0], zs, eps)
            for th in (0.0, 0.01, 0.1, 0.3, 0.8, math.pi / 2):
                rec.append(dict(eps=eps, theta=th, delta_trace=friedrichs(th, eps, zs, S1, S2), scalar_union=ref["union"],
                                scalar_S1=ref["S1"], scalar_S2=ref["S2"]))
    (OUT / f"exp1c_{what}.json").write_text(json.dumps(rec, indent=1))
    for r in rec:
        print({k: (float("%.7g" % v) if isinstance(v, float) else v) for k, v in r.items()}, flush=True)


if __name__ == "__main__":
    main(sys.argv[1])
