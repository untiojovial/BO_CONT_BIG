"""Falsification of Theorem 1 before proving it: bounds against the certified Phase 1 enclosures (S=[-100,100] c R)."""
import glob
import json
import pathlib

import mpmath as mp

from herglotzor.gapless import lower, upper

mp.mp.dps = 50
ROOT = pathlib.Path(__file__).resolve().parents[2] / "results"
rec = []
for f in sorted(glob.glob(str(ROOT / "phase1" / "1b_smeared" / "*W100_*.json"))):
    r = json.load(open(f))
    a = [mp.mpf(r[k]) for k in ("beta", "eta", "E0")] + [mp.mpf(10) ** -r["eps_exponent"]]
    (lo, nl), (up, nu) = lower(*a), upper(*a)
    D = r["delta_normalised"]
    rec.append(dict(beta=r["beta"], eta=r["eta"], E0=r["E0"], e=r["eps_exponent"], lower=float(lo), value=D, upper=float(up), N_lower=nl, N_upper=nu))
    print("b=%g eta=%g E0=%g e=%2d lower %.4e D %.4e upper %.4e | D/lower %.3f upper/D %.3f N %d %d" % (
        r["beta"], r["eta"], r["E0"], r["eps_exponent"], lo, D, up, D / lo, up / D, nl, nu))
(ROOT / "phase2" / "t1_check.json").write_text(json.dumps(rec, indent=1))
print("all enclosed:", all(r["lower"] <= r["value"] <= r["upper"] for r in rec), len(rec))
