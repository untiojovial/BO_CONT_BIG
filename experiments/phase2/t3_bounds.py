"""Theorem 3: explicit rule and dual pair against certified values.  usage: t3_bounds.py ray|band|two   [NUM]"""
import glob
import json
import math
import pathlib
import sys

import mpmath as mp

from herglotzor.gapped import Gapped

ROOT = pathlib.Path(__file__).resolve().parents[2]
mp.mp.dps = 60
kind = sys.argv[1]
pat = {"ray": "1b/binf_*.json", "band": "1b/b5_*.json", "two": "1b_twosided/*_W1000_*.json"}[kind]
out = []
for f in sorted(glob.glob(str(ROOT / "results/phase1" / pat))):
    r = json.load(open(f))
    beta, e = float(r["beta"]), int(r["eps_exponent"])
    if e > 25:
        continue
    K = Gapped(kind, *((1, 5) if kind == "band" else (1,)))
    eps, L, D = mp.mpf(10) ** -e, e * math.log(10), mp.mpf(r.get("certified_lower") or r["delta"])
    lam, w = beta / (2 * math.pi), lambda k: 2 * mp.pi * (k + mp.mpf(1) / 2) / mp.mpf(beta)
    ups, los = [], []
    for N in range(1, 16):
        for tail in ((), (int(1.5 * N) + 1,), (int(1.5 * N) + 1, 3 * N + 2)):
            om = [w(k) for k in list(range(N)) + [t for t in tail if t >= N]]
            ups.append(K.upper(om, eps))
        lat = [w(k) for k in range(N, N + 12)] + [w(int(N * 1.5 ** i) + 12) for i in range(1, 16)]
        for tau in ((0,) if kind == "band" else (0.1, 0.5, 1.5)):
            los.append(K.lower([w(k) for k in range(N)], eps, lat, tau))
    law = math.sqrt(8 * beta * L / math.pi) if kind == "ray" else beta / math.pi * math.log(L) if kind == "two" else None
    out.append(dict(beta=beta, e=e, upper_over_delta=float(min(ups) / D), delta_over_lower=float(D / max(los)), minus_log_delta=-float(mp.log(D)), minus_law=None if law is None else -float(mp.log(D)) - law))
    q = out[-1]
    print(kind, "beta %g e %d  up/D %.2f  D/lo %.2f  -logD-law %s" % (beta, e, q["upper_over_delta"], q["delta_over_lower"], q["minus_law"] and round(q["minus_law"], 3)), flush=True)
(ROOT / f"results/phase2/t3_bounds_{kind}.json").write_text(json.dumps(out, indent=1))
