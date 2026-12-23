"""Benchmark 2: smeared density A_eta(E0) from N Matsubara frequencies with a noise bound eps.

usage: bench2_matsubara.py MODE SPECTRUM EPS_INDEX
Certified affine minimax rule (support known, and support replaced by [-wide, wide]) against Nevanlinna-Pick with Pick selection, nearest causal data (NNLS), Backus-Gilbert
with a balanced parameter and with the parameter that minimises its own worst case, and Tikhonov with the discrepancy principle.
(1) random noise, uniform in the disc of radius eps;  (2) the least favourable pair of the minimax problem with midpoint data, where no estimator can beat Delta/2.
"""
import sys
import time

import numpy as np
from common import start

from herglotzor.estimators import Setting, cauchy, poisson

mode, name, ie = sys.argv[1], sys.argv[2], int(sys.argv[3])
cfg, seed, save = start(mode, "bench2")
P, eps, N = cfg["spectra"][name], cfg["eps"][ie], cfg["N"]
lo, hi, beta, eta = P["S"][0], P["S"][1], P["beta"], P["eta"]
LAMS = 10.0 ** np.arange(-10, 10.5, 0.5)


def pieces():
    """The true spectrum as a fine quadrature (r, m), total mass 1, carried by S."""
    x, w = np.polynomial.legendre.leggauss(600)
    if name == "bw":                                                      # Breit-Wigner cut to S, variable r = Er + (Gamma/2) tan t
        h = P["Gamma"] / 2
        a, b = np.arctan((lo - P["Er"]) / h), np.arctan((hi - P["Er"]) / h)
        r, m = P["Er"] + h * np.tan((a + b) / 2 + (b - a) / 2 * x), w
        return r, m / m.sum()
    if name == "hubbard":
        R, M = [], []
        for c, h, weight in P["bands"]:
            m = w * np.sqrt(1 - x * x)
            R.append(c + h * x)
            M.append(weight * m / m.sum())
        return np.concatenate(R), np.concatenate(M)
    # baryon-like: a stable state, a two-particle threshold with a resonance on top, and a smooth decaying continuum; r = th + t^2
    b = np.sqrt(hi - P["th"])
    t, dt = b * (1 + x) / 2, b * w / 2
    r = P["th"] + t * t
    ps = np.sqrt(1 - (P["th"] / r) ** 2)
    rho = ps * ((P["Gamma"] / 2) / ((r - P["Er"]) ** 2 + (P["Gamma"] / 2) ** 2) / np.pi + P["cont"] * np.exp(-r))
    m = rho * 2 * t * dt
    return np.concatenate([[P["m"]], r]), np.concatenate([[P["Z"]], (1 - P["Z"]) * m / m.sum()])


t0 = time.time()
r, m = pieces()
E = np.linspace(P["E"][0], P["E"][1], cfg["points"])
truth = np.array([poisson(e, eta, r) @ m for e in E])
S = Setting(lo, hi, beta, N, eta, eps)
Wd = Setting(-cfg["wide"], cfg["wide"], beta, N, eta, eps, 10)
S.tikhonov_prepare()
S.projection_prepare()
exact = cauchy(r, m, S.z)
rng = np.random.default_rng([seed, 2, ie, sorted(cfg["spectra"]).index(name)])
u = np.sqrt(rng.random((cfg["draws"], N))) * np.exp(2j * np.pi * rng.random((cfg["draws"], N)))
Y = exact + eps * u

rules, half, wide, pair, bg = [], [], [], [], []
for e in E:
    T, h, pts, gap = S.minimax(e)
    Tw, hw, _, gw = Wd.minimax(e)
    b1, w1, b2, w2 = S.backus_gilbert(e, LAMS)
    rules.append((T, Tw, b1, b2))
    half.append((h, hw, w1, w2, max(abs(gap), abs(gw))))
    pair.append(pts)
half = np.array(half)


def estimates(y, targets, rows):
    """All the estimators on one data vector: dict name -> values at the targets (rows = their indices in E)."""
    c, rad, used = S.nevanlinna_pick(y, targets)
    out = {k: np.array([rules[i][j](y) for i in rows]) for j, k in enumerate(("minimax", "minimax_wide", "bg_balanced", "bg_worst_case"))}
    out.update(tikhonov=S.tikhonov(y, targets), projection=S.projection(y, targets), pick=c)
    return out, rad, used


rows, errs, used, inside = range(len(E)), {}, [], 0
for y in Y:
    o, rad, k = estimates(y, E, rows)
    used.append(k)
    inside += int((abs(o["pick"] - truth) <= rad).sum())
    for key, v in o.items():
        errs.setdefault(key, []).append(v - truth)
errs = {k: np.array(v) for k, v in errs.items()}

worst = {}
for i in rows:                                                            # least favourable pair, data half way between its two members
    x, w = pair[i][:, 0], pair[i][:, 1]
    plus, minus = np.maximum(w, 0), np.maximum(-w, 0)
    plus, minus = plus / plus.sum(), minus / minus.sum()
    y1, y2, F = cauchy(x, plus, S.z), cauchy(x, minus, S.z), poisson(E[i], eta, x)
    dist = abs(y1 - y2).max() / (2 * eps)
    o, _, _ = estimates((y1 + y2) / 2, E[i:i + 1], [i])
    for key, v in o.items():
        worst.setdefault(key, []).append(float(max(abs(v[0] - F @ plus), abs(v[0] - F @ minus)) / half[i, 0]))
    worst.setdefault("distance", []).append(float(dist))

summary = {k: dict(rms=float(np.sqrt((v ** 2).mean())), max=float(abs(v).max()), rms_by_point=np.sqrt((v ** 2).mean(0)).tolist()) for k, v in errs.items()}
save(f"{name}_{ie}", dict(
    spectrum=name, parameters=P, eps=eps, N=N, E=E.tolist(), truth=truth.tolist(), mean_estimate={k: (v.mean(0) + truth).tolist() for k, v in errs.items()},
    example={k: (v[0] + truth).tolist() for k, v in errs.items()},
    half_width=half[:, 0].tolist(), half_width_wide=half[:, 1].tolist(), bound_bg_balanced=half[:, 2].tolist(), bound_bg_worst_case=half[:, 3].tolist(), max_relgap=float(half[:, 4].max()),
    covered=int((abs(errs["minimax"]) <= half[:, 0]).sum()), covered_wide=int((abs(errs["minimax_wide"]) <= half[:, 1]).sum()),
    trials=int(errs["minimax"].size), pick_disc_contains_truth=int(inside), pick_block_length=[int(min(used)), float(np.mean(used)), int(max(used))],
    random=summary, least_favourable=worst, seconds=round(time.time() - t0, 1)))
print(name, eps, "cover", (abs(errs["minimax"]) <= half[:, 0]).sum(), (abs(errs["minimax_wide"]) <= half[:, 1]).sum(), errs["minimax"].size, "pick in disc", inside, "len", min(used), max(used),
      "\n  half width mean %.4f wide %.4f bg %.4f bgwc %.4f" % tuple(half[:, :4].mean(0)), "\n  rms", {k: float("%.3g" % v["rms"]) for k, v in summary.items()},
      "\n  worst/half", {k: (round(min(v), 3), round(max(v), 3)) for k, v in worst.items()}, round(time.time() - t0, 1), "s", flush=True)
