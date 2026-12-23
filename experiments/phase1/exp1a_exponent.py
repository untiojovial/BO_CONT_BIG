"""Exp 1A (part 1): gamma = omega(0; Omega, C^ \\ (S_bg u Omega)) to >= 30 digits by Symm's equation.

Convergence is certified empirically by doubling the discretisation; for one band the value is
compared with the elliptic formula of BO_Big, Theorem 13 [CONOCIDO].  [NUM]
"""
import json
import pathlib
import sys
import time

import mpmath as mp
from flint import arb, ctx

from herglotzor.potential import Arcs, band_segments, ray_segment

OUT = pathlib.Path(__file__).resolve().parents[2] / "results" / "phase1"
CASES = {
    "one_band": ([(1, 5)], "1", None),
    "g2_i_asym": ([(-3, -1.5), (1, 2)], "1", None),
    "g2_ii_gap": ([(1, 2), (3, 4)], "1", None),           # r0 = 0 below both bands
    "g2_iii_internal": ([(-1.5, -1), (0.75, 2)], "1", None),   # r0 in the internal gap (b1,a2)
    "g3": ([(-3, -2), (1, 1.5), (2.5, 3)], "1", None),
    "g2_i_segment": ([(-3, -1.5), (1, 2)], "1", "4"),
}


def compute(bands, w1, w2, n):
    sb, so = band_segments(bands), ray_segment(arb(w1), None if w2 is None else arb(w2))
    A = Arcs(sb + so, n)
    flag = [False] * len(sb) + [True] * len(so)
    g, f = A.harmonic_measure(flag)
    mass = A.masses(f)
    q = sum((m for m, o in zip(mass, flag) if o), arb(0))      # charge on Omega for unit potential gap
    V, fg = A.green()
    return g, q, A.masses(fg)


def bo_big_gamma(a, b, w):
    a, b, w = map(mp.mpf, (a, b, w))
    ta, tb = a / mp.sqrt(a * a + w * w), b / mp.sqrt(b * b + w * w)
    lam = (1 + ta) * (1 - tb) / ((1 - ta) * (1 + tb))
    s2 = ta * (1 + tb) / (tb * (1 + ta))
    return mp.ellipf(mp.asin(mp.sqrt(s2)), lam) / mp.ellipk(lam), mp.ellipk(1 - lam) / (2 * mp.pi * mp.ellipk(lam))


if __name__ == "__main__":
    ctx.dps, mp.mp.dps = 50, 50
    rec = {}
    for name in (sys.argv[1].split(",") if len(sys.argv) > 1 else CASES):
        bands, w1, w2 = CASES[name]
        t = time.time()
        n1, n2 = tuple(map(int, sys.argv[2].split(","))) if len(sys.argv) > 2 else (110, 150) if len(bands) == 1 else (70, 95)
        g1, _, _ = compute(bands, w1, w2, n1)
        g2, q, masses = compute(bands, w1, w2, n2)
        err = float(abs((g1 - g2).mid()))
        # q = |Omega-charge| for potential difference 1 in units where potential = -log: modulus log R = 1/q
        r = dict(bands=bands, w1=w1, w2=w2, gamma=g2.mid().str(40, radius=False), convergence_error=err,
                 condenser_charge=q.mid().str(40, radius=False), M_half_charge=(q / 2).mid().str(30, radius=False),
                 green_masses=[m.mid().str(20, radius=False) for m in masses], n=[n1, n2])
        if name == "one_band":
            bg, bM = bo_big_gamma(1, 5, 1)
            r["bo_big_gamma"], r["bo_big_M"] = mp.nstr(bg, 40), mp.nstr(bM, 40)
            r["gamma_abs_diff"] = float(abs(mp.mpf(g2.mid().str(48, radius=False)) - bg))
            r["M_abs_diff"] = float(abs(mp.mpf((q / 2).mid().str(48, radius=False)) - bM))
        rec[name] = r
        print(name, r, round(time.time() - t, 1), flush=True)
    p = OUT / "exp1a_exponent.json"
    old = json.loads(p.read_text()) if p.exists() else {}
    old.update(rec)
    p.write_text(json.dumps(old, indent=1))
