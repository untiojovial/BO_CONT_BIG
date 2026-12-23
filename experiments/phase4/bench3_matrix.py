"""Benchmark 3: two orbitals, two bands rotated with respect to the orbitals: Sigma = mu_1 P_1 + mu_2 P_2, mu_i in P({0} u S_i),
P_i = v_i v_i^T known, v_1 = (cos phi, sin phi), v_2 = (cos(phi+theta), sin(phi+theta)), phi = 0.2.  Target: tr Sigma({0}).

usage: bench3_matrix.py MODE angles THETA_INDEX | sdp THETA_INDEX | offdiag
full      v_1^T G w_2 = +-sin(theta) G_mu1 with w_2 orthogonal to v_2: scalar problems on S_i with noise eps/sin(theta)
diagonal  G_11 and G_22 together and the known P_i: noise eps (|b|+|d|)/|det|, det = sin(theta) sin(2 phi + theta)
channel   G_11 and G_22 one at a time, support S_1 u S_2, masses m_j: sum_j m_j Delta(eps/m_j)
"""
import math
import sys
import time

import cvxpy as cp
import numpy as np
from common import start
from flint import arb, ctx

from herglotzor.potential import Arcs, band_segments, ray_segment
from herglotzor.recovery import Omega, Problem, certify_lower, certify_upper, solve_ambiguity, working_dps

mode, what = sys.argv[1:3]
cfg, seed, save = start(mode, "bench3")
S1, S2, (w1, w2) = cfg["S1"], cfg["S2"], cfg["window"]
BANDS = {"S1": [S1], "S2": [S2], "union": sorted([S1, S2])}
PHI, t0 = 0.2, time.time()


def gamma(bands, upper_only=False):
    ctx.dps = 30
    sb, so = band_segments(bands), ray_segment(w1, w2)
    so = so[:1] if upper_only else so
    return float(Arcs(sb + so, 40).harmonic_measure([False] * len(sb) + [True] * len(so))[0])


def scalar(key, eps, cache={}):
    """Delta for {0} u bands, continuous window; certified when the ball-arithmetic check succeeds."""
    eps = float(eps)
    if (key, eps) not in cache:
        P = Problem([arb(0)], [(arb(a), arb(b)) for a, b in BANDS[key]], Omega("ray", w1=arb(w1), w2=arb(w2)), ("atom", 0))
        r = solve_ambiguity(P, repr(eps), max_rounds=16, tol=1e-13)
        old, ctx.dps = ctx.dps, working_dps(repr(eps), 1e-15)
        slack = str(max(1e-13, 20 * abs(r.relgap)))
        ok = certify_upper(P, repr(eps), r, slack=slack) is not None and certify_lower(P, repr(eps), r, slack=slack) is not None
        ctx.dps = old
        cache[key, eps] = r, float(r.value), ok, r.relgap
    return cache[key, eps]


def geometry(th):
    v1, v2 = np.array([math.cos(PHI), math.sin(PHI)]), np.array([math.cos(PHI + th), math.sin(PHI + th)])
    return v1, v2, np.array([v1 ** 2, v2 ** 2]).T                          # B[j, i] = |e_j . v_i|^2


def angles(th):
    s, (v1, v2, B) = math.sin(th), geometry(th)
    Bi, mass = np.linalg.inv(B), B.sum(1)
    rows = []
    for e in cfg["e"]:
        eps = 10.0 ** -e
        D = lambda key, x: scalar(key, x)[1]
        noise = np.abs(Bi).sum(1) * eps
        rows.append(dict(e=e, S1=D("S1", eps), S2=D("S2", eps), union=D("union", eps),
                         lower=max(D("S1", eps), D("S2", eps)), full=D("S1", eps / s) + D("S2", eps / s),
                         diagonal=D("S1", noise[0]) + D("S2", noise[1]), channel=sum(m * D("union", eps / m) for m in mass)))
    allr = list(scalar.__defaults__[0].values())
    return dict(theta=th, sin=s, masses=mass.tolist(), diagonal_amplification=np.abs(Bi).sum(1).tolist(), rows=rows, demo=demo(cfg["demo"]) if th == cfg["theta"][0] else None,
                certified=sum(x[2] for x in allr), solved=len(allr), max_relgap=max(abs(x[3]) for x in allr))


def demo(p):
    """Monte Carlo: weights Z_i at 0, semi-elliptic bands, complex Ginibre noise rescaled to operator norm eps sqrt(u)."""
    th, Z = p["theta"], p["Z"]
    v1, v2, B = geometry(th)
    P = [np.outer(v1, v1), np.outer(v2, v2)]
    k = np.arange(1, 201) * np.pi / 201
    mu = [(np.r_[0, (a + b) / 2 + (b - a) / 2 * np.cos(k)], np.r_[z, (1 - z) * np.sin(k) ** 2 / (np.sin(k) ** 2).sum()]) for (a, b), z in zip((S1, S2), Z)]
    s, Bi, mass, out = math.sin(th), np.linalg.inv(B), B.sum(1), []
    left = [v1, v2]
    right = [np.array([v2[1], -v2[0]]), np.array([v1[1], -v1[0]])]
    for e in cfg["e"][::2]:
        eps, rng = 10.0 ** -e, np.random.default_rng([seed, 3, e])
        jobs = {"full": [("S1", eps / s, 1), ("S2", eps / s, 1)], "diagonal": [(f"S{i + 1}", np.abs(Bi[i]).sum() * eps, 1) for i in (0, 1)],
                "channel": [("union", eps / m, m) for m in mass]}
        err = {}
        for name, lst in jobs.items():
            tot, half = np.zeros(cfg["draws"]), 0.0
            g0 = np.random.default_rng([seed, 3, e])
            for i, (key, ep, m) in enumerate(lst):
                r = scalar(key, ep)[0]
                w = np.array([float(x) for x in r.keys])
                G = sum(((mm[None, :] / (1j * w[:, None] - rr[None, :])).sum(1))[:, None, None] * Q for (rr, mm), Q in zip(mu, P))
                X = g0.normal(size=(cfg["draws"], len(w), 2, 2)) + 1j * g0.normal(size=(cfg["draws"], len(w), 2, 2))
                X *= (eps * np.sqrt(g0.random((cfg["draws"], len(w)))) / np.linalg.norm(X, 2, axis=(-2, -1)))[..., None, None]
                Y = G + X
                if name == "full":
                    y = np.einsum("a,dkab,b->dk", left[i], Y, right[i]) / (left[i] @ right[i])
                elif name == "diagonal":
                    y = Bi[i, 0] * Y[..., 0, 0] + Bi[i, 1] * Y[..., 1, 1]
                else:
                    y = Y[..., i, i] / m
                tot += m * (float(r.c) + (y @ np.array([complex(x) for x in r.gamma])).real)
                half += m * float(r.upper) / 2
            d = tot - sum(Z)
            err[name] = dict(half_width=half, rms=float(np.sqrt((d ** 2).mean())), max=float(abs(d).max()), covered=int((abs(d) <= half).sum()))
        out.append(dict(e=e, draws=cfg["draws"], **err))
    return dict(theta=th, Z=Z, rows=out)


# ---- double precision conic programs on grids of S and of the window [NUM] ----
def grid(a, b, m):
    return (a + b) / 2 - (b - a) / 2 * np.cos(np.pi * np.arange(m) / (m - 1))


ZS = 1j * np.geomspace(w1, w2, 13)


def solve(obj, cons):
    p = cp.Problem(cp.Maximize(obj), cons)
    p.solve(solver="CLARABEL", tol_gap_abs=1e-8, tol_gap_rel=1e-6, tol_feas=1e-8)
    return float(p.value), p.status


def sdp(th, eps):
    """The true Delta_theta: G_tau1 P_1 + G_tau2 P_2 in operator norm; the frame phi is irrelevant for this norm."""
    v1, v2, _ = geometry(th)
    P1, P2, T, cons, K = np.outer(v1, v1), np.outer(v2, v2), [], [], []
    for S in (S1, S2):
        r = np.r_[0, grid(*S, 25)]
        x = cp.Variable(len(r))
        cons += [cp.sum(x) == 0, cp.norm1(x) <= 2]
        T.append(x)
        K.append(1 / (ZS[:, None] - r[None, :]) / (2 * eps))
    for a, b in zip(*K):
        re = (a.real @ T[0]) * P1 + (b.real @ T[1]) * P2
        im = (a.imag @ T[0]) * P1 + (b.imag @ T[1]) * P2
        cons.append(cp.sigma_max(cp.bmat([[re, -im], [im, re]])) <= 1)
    return solve(T[0][0] + T[1][0], cons)


def offdiag(eps):
    """Re Sigma_12({0}), Sigma(S) = I: G_12 on the window only (complex measure) against the full matrix (scalar value, Prop. 0.6)."""
    r = np.r_[0, grid(*S2, 25), grid(*S1, 25)]
    x, y = cp.Variable(len(r)), cp.Variable(len(r))
    K = 1 / (ZS[:, None] - r[None, :])
    cons = [cp.sum(x) == 0, cp.sum(y) == 0, cp.sum(cp.norm(cp.vstack([x, y]), axis=0)) <= 2,
            cp.norm(cp.vstack([K.real @ x - K.imag @ y, K.imag @ x + K.real @ y]) / (2 * eps), axis=0) <= 1]
    return solve(x[0], cons)


if what == "angles":
    i = int(sys.argv[3])
    rec = dict(bands=[S1, S2], window=[w1, w2], phi=PHI, gamma={k: gamma(b) for k, b in BANDS.items()}, **angles(cfg["theta"][i]))
    name = f"angles_{i}"
    for r in rec["rows"]:
        print({k: float("%.4g" % v) for k, v in r.items()})
    for r in (rec["demo"] or dict(rows=[]))["rows"]:
        print({k: (v if not isinstance(v, dict) else {a: float("%.3g" % b) for a, b in v.items()}) for k, v in r.items()})
    print(rec["gamma"], "certified", rec["certified"], rec["solved"], rec["max_relgap"])
elif what == "sdp":
    i = int(sys.argv[3])
    rec = dict(theta=cfg["theta"][i], rows=[dict(e=e, **dict(zip(("value", "status"), sdp(cfg["theta"][i], 10.0 ** -e)))) for e in cfg["sdp"]])
    name = f"sdp_{i}"
    print(rec)
else:
    rec = dict(gamma_upper=gamma(BANDS["union"], True), gamma_full=gamma(BANDS["union"]),
               rows=[dict(e=e, full=scalar("union", 10.0 ** -e)[1], **dict(zip(("g12_only", "status"), offdiag(10.0 ** -e)))) for e in cfg["sdp"]])
    name = "offdiag"
    print(rec)
save(name, dict(seconds=round(time.time() - t0, 1), **rec))
print(name, round(time.time() - t0, 1), "s", flush=True)
