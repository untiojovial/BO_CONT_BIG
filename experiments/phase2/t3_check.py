"""Falsification of the constrained-equilibrium densities and of the sharp laws they imply.  [NUM]
  gapless   : rho = lam (w<ws), (2 lam/pi) asin(ws/w) (w>ws), ws = 2L/beta;   L^p D -> C_* (pi/2)^p
  half line : rho = lam (1 - sqrt(1-ws/w)_+), ws = 4L/(pi beta);              -log Delta = sqrt(8 a beta L/pi) + O(1)
usage: t3_check.py potential|gapless|halfline|data"""
import glob
import json
import math
import pathlib
import sys

import mpmath as mp
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]


def mass(kind, w, ws, lam):
    """mu*((0,w))"""
    w = np.asarray(w, float)
    r = np.maximum(w / ws, 1.0)
    if kind == "gapless":        # int_1^r asin(1/u) du = r asin(1/r) + arccosh r - pi/2
        up = 1 + 2 / np.pi * (r * np.arcsin(1 / r) + np.arccosh(r) - np.pi / 2)
    else:                        # int_1^r (1 - sqrt(1-1/u)) du
        up = 1 + (r - 1) - (np.sqrt(r * (r - 1)) - np.arccosh(np.sqrt(r)))
    return lam * ws * np.where(w < ws, w / ws, up)


def chosen(kind, beta, Lp, X, kappa=0.5):
    lam, ws = beta / (2 * math.pi), (2 * Lp / beta if kind == "gapless" else 4 * Lp / (math.pi * beta))
    k = np.arange(int(X * lam) + 1)
    w = (k + kappa) / lam
    M = np.floor(mass(kind, np.append(w, w[-1] + 1 / lam), ws, lam) + 1e-9)
    return w, M[1:] > M[:-1], ws


def self_potential(kind, w, a=None):
    """max over nodes k of sum_{j != k} kernel + log of the residue prefactor"""
    out = []
    for i in np.unique(np.concatenate([np.arange(0, len(w), max(1, len(w) // 400)), np.arange(min(50, len(w)))])):
        o = np.delete(w, i)
        if kind == "gapless":
            out.append(np.sum(np.log((w[i] + o) / abs(w[i] - o))) + math.log(2 * w[i]))
        else:
            s, so = np.sqrt(a - 1j * w[i]), np.sqrt(a - 1j * o)
            g = np.sum(np.log(abs((s + so.conj()) * (s + so) / ((s - so) * (s - so.conj())))))
            out.append(g + math.log(abs((s + s) / (s - np.conj(s)))) + math.log(4 * abs(s) * s.real))
    return max(out)


def potential():
    mp.mp.dps = 20
    for kind in ("gapless", "halfline"):
        for y in (0.3, 0.9, 1.0001, 2, 30):
            if kind == "gapless":
                rho = lambda w: 1 if w < 1 else 2 / mp.pi * mp.asin(1 / w)
                ker, exact = lambda w: mp.log(abs((y + w) / (y - w))), 2 * mp.quad(lambda u: mp.acosh(1 / u), [0, min(y, 1)])
            else:
                rho = lambda w: 1 if w < 1 else 1 - mp.sqrt(1 - 1 / w)
                ker = lambda w: mp.log(abs((mp.sqrt(y) + mp.sqrt(w)) / (mp.sqrt(y) - mp.sqrt(w))))
                exact = 2 * mp.pi * mp.quad(lambda u: mp.sqrt(1 - u * u), [0, mp.sqrt(min(y, 1))])
            pts = sorted({0, 1, y, 2 * max(y, 1), 100, 10 ** 4, 10 ** 7, mp.inf}, key=float)
            v = mp.quad(lambda w: ker(w) * rho(w), pts)
            print(kind, "y=%s" % y, "v =", mp.nstr(v, 10), " closed form", mp.nstr(exact, 10))


def gapless(beta=5.0, eta=1.0, E0=0.0):
    mp.mp.dps = 30
    p, x = beta * eta / math.pi, beta * mp.mpc(eta, -E0) / (2 * mp.pi)
    C = float(abs(mp.gamma(0.5 + x) / mp.gamma(0.5 - x)))
    lam = beta / (2 * math.pi)
    qs = lambda w: float(np.sum(np.log(abs((lam * w - complex(x)) / (lam * w + complex(x))))))
    for L in (100, 1000, 10000):
        best = -1e9
        for c in (2, 4, 6, 8, 12):
            w, I, ws = chosen("gapless", beta, L - c * math.log(L), 60 * L)
            if self_potential("gapless", w[I]) + math.log(len(w) * 3) < L:       # eps * R_I < 1/... small
                best = max(best, -qs(w[I]))
        print("gapless L=%d  upper bound: L^p q_I / (C_* (pi/2)^p) = %.4f" % (L, math.exp(-best + p * math.log(L)) / C / (math.pi / 2) ** p), flush=True)


def halfline(beta=5.0, a=1.0):
    q = lambda w: np.log((u(w) + math.sqrt(a)) / (u(w) - math.sqrt(a)))
    u = lambda w: np.sqrt((np.sqrt(a * a + w * w) + a) / 2)
    for L in (100, 1000, 10000):
        best = -1e9
        for c in (1, 2, 4, 6, 8, 12):
            w, I, ws = chosen("halfline", beta, L - c * math.log(L), 200 * L)
            if self_potential("halfline", w[I], a) + math.log(len(w)) < L:
                best = max(best, float(np.sum(q(w[I]))))
        print("halfline L=%d  -log|h(0)| - sqrt(8 a beta L/pi) = %.3f  (sqrt = %.1f; cut at 200L costs up to %.2f)" % (
            L, best - math.sqrt(8 * a * beta * L / math.pi), math.sqrt(8 * a * beta * L / math.pi), 2 * math.sqrt(2 * a) * beta / (2 * math.pi) * 4 * L / math.pi / beta / math.sqrt(200 * L)), flush=True)


def data():
    mp.mp.dps = 30
    rows = {}
    for f in glob.glob(str(ROOT / "results/phase1/1b_smeared/*W100_*.json")):
        r = json.load(open(f))
        b, et, E0, e = float(r["beta"]), float(r["eta"]), float(r["E0"]), r["eps_exponent"]
        x = b * mp.mpc(et, -E0) / (2 * mp.pi)
        C, p, L = float(abs(mp.gamma(0.5 + x) / mp.gamma(0.5 - x))), b * et / math.pi, e * math.log(10)
        D = float(mp.mpf(r["certified_lower"]) * mp.pi * et)
        rows.setdefault((b, et, E0), []).append((e, round(D * L ** p / C / (math.pi / 2) ** p, 3)))
    for k, v in sorted(rows.items()):
        print("certified, W=100, (beta,eta,E0)=%s: L^p D/limit" % (k,), sorted(v))


if __name__ == "__main__":
    globals()[sys.argv[1]]()
