"""Check the closed asymptotic forms of the constrained-equilibrium value U against U itself.

B2: U ~ sqrt(8/pi) sqrt(a beta L), N_sat ~ (2/pi^2) L.     threshold L_c = pi a beta/2.
B1: U = g(0,oo) y + O(beta),  y = L/W0(4L/(e beta cap)),  N_sat ~ y/pi.
[NUM, double precision]
"""
import json
import math
import pathlib

from scipy.special import lambertw

from herglotzor.constrained import predict

OUT = pathlib.Path(__file__).resolve().parents[2] / "results" / "phase1"
rec = {"B2": [], "B2_threshold": [], "B1": []}
for a, beta in ((1.0, 5.0), (0.3, 20.0)):
    for L in (1e2, 1e3, 1e4, 1e6, 1e8):
        U, ws = predict([(a, None)], beta, L)
        rec["B2"].append(dict(a=a, beta=beta, L=L, U=U, ratio=U / math.sqrt(8 / math.pi * a * beta * L),
                              nsat_ratio=ws * beta / (2 * math.pi) / (2 * L / math.pi ** 2)))
    Lc = math.pi * a * beta / 2
    for f in (0.9, 0.99, 1.01, 1.1):
        U, ws = predict([(a, None)], beta, f * Lc)
        rec["B2_threshold"].append(dict(a=a, beta=beta, L_over_Lc=f, w_star=ws, U_over_L=U / (f * Lc)))
for a, b, beta in ((1.0, 5.0, 5.0), (1.0, 2.0, 20.0)):
    g = math.acosh((a + b) / (b - a))      # Green function of C^ minus [a,b] at (0, infinity)
    cap = (b - a) / 4
    for L in (1e2, 1e3, 1e4, 1e5, 1e6):
        U, ws = predict([(a, b)], beta, L)
        y = L / lambertw(4 * L / (math.e * beta * cap)).real
        rec["B1"].append(dict(a=a, b=b, beta=beta, L=L, U=U, gy=g * y, difference=U - g * y, ratio=U / (g * y),
                              nsat_ratio=ws * beta / (2 * math.pi) / (y / math.pi),
                              crude_ratio=U / (g * L / math.log(L))))
(OUT / "exp1b_asymptotics.json").write_text(json.dumps(rec, indent=1))
for k, v in rec.items():
    for r in v:
        print(k, {x: (round(y, 6) if isinstance(y, float) else y) for x, y in r.items()})
