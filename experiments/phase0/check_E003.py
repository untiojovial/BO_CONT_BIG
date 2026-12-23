#!/usr/bin/env python3
"""Phase 0, erratum E-003 (docs/ERRATA_AND_KILLS.md).

Checks, in 40-digit arithmetic, that the constant M of BO_Big's Theorem 13,
    M = K(1-lam) / (2 pi K(lam)),   (elliptic integrals of PARAMETER lam)
equals 1/(2 log R), where log R = (pi/4) K'(rho^2)/K(rho^2) (MODULUS rho^2) is the conformal modulus of the
ring {|t|<1} \\ [-rho, rho] onto which BO_Big's change of variables maps the condenser domain
C \\ ([a,b] U Omega). Also checks BO_Big's identity lam = ((1-rho)/(1+rho))^4.
Writes results/phase0_E003.json.  Tag of the conclusion: [NUM].
"""
import json, sys, platform
from pathlib import Path
import mpmath
from mpmath import mp, mpf, sqrt, atan, tan, atanh, tanh, ellipk, pi

mp.dps = 40
CASES = [("0.1", "10", "1"), ("1", "5", "1"), ("0.2", "1", "1"), ("3", "300", "2")]
rows = []
for a, b, w in CASES:
    a, b, w = mpf(a), mpf(b), mpf(w)
    ta, tb = a / sqrt(a**2 + w**2), b / sqrt(b**2 + w**2)
    lam = (1 + ta) * (1 - tb) / ((1 - ta) * (1 + tb))
    M = ellipk(1 - lam) / (2 * pi * ellipk(lam))
    pa, pb = tan(atan(a / w) / 2), tan(atan(b / w) / 2)
    rho = tanh((atanh(pb) - atanh(pa)) / 2)
    k = rho**2
    logR = pi / 4 * ellipk(1 - k**2) / ellipk(k**2)
    rows.append({"a": str(a), "b": str(b), "omega_min": str(w), "M": mp.nstr(M, 30),
                 "one_over_2logR": mp.nstr(1 / (2 * logR), 30),
                 "rel_diff": mp.nstr(abs(M - 1 / (2 * logR)) / M, 3),
                 "lam_minus_landen": mp.nstr(abs(lam - ((1 - rho) / (1 + rho))**4), 3)})
out = {"experiment": "phase0/check_E003", "digits": mp.dps, "mpmath": mpmath.__version__,
       "python": platform.python_version(), "cases": rows,
       "max_rel_diff": max(float(r["rel_diff"]) for r in rows)}
Path(__file__).resolve().parents[2].joinpath("results", "phase0_E003.json").write_text(json.dumps(out, indent=1) + "\n")
print(json.dumps(out, indent=1))
sys.exit(0 if out["max_rel_diff"] < 1e-30 else 1)
