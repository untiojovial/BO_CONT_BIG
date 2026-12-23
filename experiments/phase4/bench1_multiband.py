"""Benchmark 1: Kondo peak at 0 between two Hubbard bands (g = 2), data on a continuous window of the imaginary axis.

usage: bench1_multiband.py MODE CASE [E]
Ambiguity against eps^gamma, equilibrium design of ceil(L/2V)+1 frequencies against dense sweeps and naive designs of the same size,
the explicit rational rule of Theorem 2, and Monte Carlo coverage of the certified interval.
"""
import sys
import time

import mpmath as mp
import numpy as np
from common import start
from flint import acb, arb, ctx

from herglotzor.continuum import Window, rule_error
from herglotzor.recovery import Omega, Problem, certify_lower, certify_upper, solve_ambiguity, working_dps

mode, case = sys.argv[1:3]
cfg, seed, save = start(mode, "bench1")
C = cfg["cases"][case]
bands, (w1, w2), Z = C["bands"], C["window"], C["Z"]
mp.mp.dps = ctx.dps = 40
W = Window(bands, w1, w2, 40)
A = lambda x: arb(mp.nstr(mp.mpf(x), 38)).mid()


def problem(nodes=None):
    om = Omega("ray", w1=arb(w1), w2=arb(w2)) if nodes is None else Omega("list", nodes=[acb(0, A(x)) for x in nodes])
    return Problem([arb(0)], [(arb(a), arb(b)) for a, b in bands], om, ("atom", 0))


def designs(n):
    m = 200
    return {"equilibrium": W.nodes(n), "uniform": np.linspace(w1, w2, n), "log": np.geomspace(w1, w2, n),
            "dense_uniform": np.linspace(w1, w2, m), "dense_log": np.geomspace(w1, w2, m)}      # end points included in all but the first


def spectrum():
    """Weight Z at 0 and a semi-elliptic band of weight (1-Z)/2 on each side (Gauss-Chebyshev nodes: exact for the transforms used)."""
    k = np.arange(1, 201) * np.pi / 201
    r, m = [np.zeros(1)], [np.array([Z])]
    for a, b in bands:
        r.append((a + b) / 2 + (b - a) / 2 * np.cos(k))
        m.append((1 - Z) / 2 * np.sin(k) ** 2 / (np.sin(k) ** 2).sum())
    return np.concatenate(r), np.concatenate(m)


for e in [int(sys.argv[3])] if len(sys.argv) > 3 else cfg["e"]:
    t0, eps, L = time.time(), f"1e-{e}", e * mp.log(10)
    r = solve_ambiguity(problem(), eps, max_rounds=16, tol=1e-13)
    old, ctx.dps = ctx.dps, working_dps(eps, 1e-15)
    slack = str(max(1e-13, 20 * abs(r.relgap)))
    up, lo = certify_upper(problem(), eps, r, slack=slack), certify_lower(problem(), eps, r, slack=slack)
    ctx.dps = old
    D, n = r.value, max(2, int(mp.ceil(L / (2 * W.V))) + 1)
    rec = dict(case=case, bands=bands, window=[w1, w2], e=e, gamma=mp.nstr(W.gamma, 20), V=mp.nstr(W.V, 20), delta=D.str(20, radius=False),
               certified_lower=lo and lo.lower().str(20, radius=False), certified_upper=up and up.upper().str(20, radius=False),
               log_const=float(D.log()) + float(W.gamma * L), n=n, ratio={}, certified={})
    keep = {}
    for name, nodes in designs(n).items():
        k0 = list(range(len(nodes))) if len(nodes) <= 40 else list(range(0, len(nodes), max(1, len(nodes) // 20)))
        q = solve_ambiguity(problem(nodes), eps, keys=k0, max_rounds=25, tol=1e-7)
        old, ctx.dps = ctx.dps, working_dps(eps, 1e-15)
        qu, ql = certify_upper(problem(nodes), eps, q, slack="1e-5"), certify_lower(problem(nodes), eps, q, slack="1e-5")
        rec["certified"][name] = qu is not None and ql is not None
        ctx.dps = old
        rec["ratio"][name], keep[name] = float(q.value / D), (q, nodes, float(qu.abs_upper()) / 2 if qu is not None else float("nan"))
    om = W.nodes(max(1, n - 1))                                         # Theorem 2 uses ceil(L/2V) nodes
    H = W.blaschke(om, 22)
    sup, res, at = rule_error(H, om, None, grid=24)
    rec["ratio"]["explicit_rule"] = float(2 * (sup + 2 * mp.mpf(eps) * res) / at / mp.mpf(rec["delta"]))

    rng = np.random.default_rng([seed, 1, e])
    x, m = spectrum()
    rec["monte_carlo"] = {}
    for name in ("equilibrium", "dense_uniform"):
        q, nodes, half = keep[name]
        z = 1j * np.array([float(nodes[k]) for k in q.keys])
        g, c = np.array([complex(v) for v in q.gamma]), float(q.c)
        y = (m[None, :] / (z[:, None] - x[None, :])).sum(1)
        u = np.sqrt(rng.random((cfg["draws"], len(z)))) * np.exp(2j * np.pi * rng.random((cfg["draws"], len(z))))
        err = c + ((y + 10.0 ** -e * u) @ g).real - Z
        adv = abs(c + (y @ g).real - Z) + 10.0 ** -e * abs(g).sum()
        rec["monte_carlo"][name] = dict(half_width=half, covered=int((abs(err) <= half).sum()), draws=len(err), rms=float(np.sqrt((err ** 2).mean())),
                                        max=float(abs(err).max()), aligned_noise=float(adv), nodes_used=len(z))
    rec["seconds"] = round(time.time() - t0, 1)
    save(f"{case}_e{e:02d}", rec)
    print(case, e, "Delta", rec["delta"][:12], "logC %.3f" % rec["log_const"], "n", n, {k: round(v, 3) for k, v in rec["ratio"].items()},
          "cert", rec["certified_upper"] is not None, all(rec["certified"].values()), {k: (v["covered"], v["draws"], round(v["max"] / v["half_width"], 2)) for k, v in rec["monte_carlo"].items()}, rec["seconds"], "s", flush=True)
