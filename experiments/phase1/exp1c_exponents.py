"""Exp 1C: exponents for matrix data on Omega = i[1,4] (13 geometric nodes, double precision).  [NUM]

(a) friedrichs: bands S1=[1,2], S2=[3,5] on rank-one projections at angle theta.  From
    ||a P1 + b P2||_op >= |a| sin(theta):   D_S1(eps) <= D_theta(eps) <= D_S1(eps/sin) + D_S2(eps/sin)
    so the exponent is min(gamma(S1), gamma(S2)) for theta != 0 and gamma(S1 u S2) for theta = 0.
(b) offdiag: complex measure, G_12 known on W in C_+ only: exponent omega(0; W) instead of omega(0; W u W*).
usage: exp1c_exponents.py friedrichs|offdiag
"""
import json
import math
import sys

import numpy as np
from exp1c_matrix import OUT, friedrichs, grid, scalar
from flint import ctx

from herglotzor.potential import Arcs, band_segments, ray_segment

ZS = [1j * w for w in np.geomspace(1, 4, 13)]


def gamma(bands, upper_only=False, n=40):
    ctx.dps = 30
    sb, so = band_segments(bands), ray_segment(1, 4)
    so = so[:1] if upper_only else so
    g, _ = Arcs(sb + so, n).harmonic_measure([False] * len(sb) + [True] * len(so))
    return float(g)


def atom(bg, eps, cplx=False):
    rs = np.concatenate([[0.0], bg])
    return scalar(rs, np.eye(len(rs))[0], ZS, eps, cplx)


if __name__ == "__main__":
    E, rec = [1, 2, 3, 4, 5], []
    S1, S2 = grid(1, 2, 21), grid(3, 5, 21)
    if sys.argv[1] == "friedrichs":
        g = dict(S1=gamma([(1, 2)]), S2=gamma([(3, 5)]), union=gamma([(1, 2), (3, 5)]))
        for e in E:
            eps = 10.0 ** -e
            r = dict(e=e, S1=atom(S1, eps), S2=atom(S2, eps), union=atom(np.concatenate([S1, S2]), eps))
            for th in (0.03, 0.3, math.pi / 2):
                s = math.sin(th)
                r[f"theta{th:.2f}"] = friedrichs(th, eps, ZS, S1, S2)
                r[f"upper{th:.2f}"] = atom(S1, eps / s) + atom(S2, eps / s)
            rec.append(r)
    else:
        g = dict(both=gamma([(1, 5)]), upper=gamma([(1, 5)], True))
        for e in E:
            rec.append(dict(e=e, both=atom(grid(1, 5, 41), 10.0 ** -e), upper=atom(grid(1, 5, 41), 10.0 ** -e, True)))
    print("gamma", g)
    for r in rec:
        print({k: float("%.5g" % v) for k, v in r.items()})
    print("slopes per decade, last three:", {k: [round(math.log10(a[k] / b[k]), 3) for a, b in zip(rec[1:], rec[2:])] for k in rec[0] if k != "e"})
    (OUT / f"exp1c_exponents_{sys.argv[1]}.json").write_text(json.dumps(dict(gamma=g, data=rec), indent=1))
