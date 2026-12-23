"""Independent Gaussian noise on the whole lattice: does the minimax risk still follow C_* (pi/2)^p L^{-p}?  Exploratory, [NUM].
For each eps = e^{-L} the script builds the zeros of Lemma 1.6 for two values of Lambda and returns
  upper = pi eta * 2 * (bias + E|noise|) of the explicit rule,  lower = pi eta * 2 * (two-point lower bound for E|T - target|).
usage: random_noise.py [out.json]        (about 30 s with 4 processes)"""
import concurrent.futures as cf
import json
import math
import pathlib
import sys

import numpy as np
from scipy.special import loggamma

OUT = pathlib.Path(__file__).resolve().parents[2] / "results" / "phase5" / "random_noise.json"


class Lattice:
    def __init__(s, beta, eta, E0, L, kappa=0.5):
        s.beta, s.eta, s.E0, s.L, s.kappa, s.lam = beta, eta, E0, L, kappa, beta / (2 * math.pi)
        s.X = L * L
        s.w = (np.arange(int(s.lam * s.X) + 2) + kappa) / s.lam

    def zeros(s, Lam):
        """floor(M) jumps, M(w) = int_0^w rho with rho = lam up to w_*, (2 lam/pi) arcsin(w_*/w) beyond."""
        ws, w = 2 * Lam / s.beta, s.w
        t = np.maximum(w / ws, 1.0)
        M = s.lam * ws * np.where(w <= ws, w / ws, 1 + 2 / math.pi * (t * np.arcsin(1 / t) + np.arccosh(t) - math.pi / 2))
        f = np.floor(M + 1e-9)
        return np.nonzero(f[1:] > f[:-1])[0]

    def logq(s, I):                                   # log |B_I(z_*)|
        w = s.w[I]
        return 0.5 * np.sum(np.log(((s.eta - w) ** 2 + s.E0 ** 2) / ((s.eta + w) ** 2 + s.E0 ** 2)))

    def potential(s, K, I):                           # sum_{j in I, j != k} log|(w_k + w_j)/(w_k - w_j)|
        out, wI = np.empty(len(K)), s.w[I]
        for a in range(0, len(K), 2000):
            k = K[a:a + 2000]
            d, u = np.abs(s.w[k][:, None] - wI[None, :]), s.w[k][:, None] + wI[None, :]
            out[a:a + 2000] = np.log(np.where(d == 0, 1.0, u / np.where(d == 0, 1.0, d))).sum(1)
        return out

    def upper(s, Lam):
        """log of q_I and the ratio (mean absolute value of the noise term)/(bias) = eps R_I."""
        I = s.zeros(Lam)
        w = s.w[I]
        J = np.sqrt((s.E0 ** 2 + (w + s.eta) ** 2) / (s.E0 ** 2 + (w - s.eta) ** 2))
        return s.logq(I), float(np.sum(J * 2 * w * np.exp(s.potential(I, I) - s.L)))

    def lower(s, Lam):
        """log of |B(z_*)| and the Kullback-Leibler divergence of the two laws of the data, B = B_I exp(i tau z)."""
        tau, I = s.L ** -0.5, s.zeros(Lam)
        rest = np.setdiff1d(np.arange(min(len(s.w), int(s.lam * 4 * s.L ** 1.5) + 50)), I)
        w = s.w[rest]
        lb = -s.potential(rest, I) - tau * w          # log|B(i w_k)|
        d = 4 * s.eta * np.exp(lb + s.L) / ((1 - np.exp(2 * np.minimum(lb, -1e-12))) * (s.E0 ** 2 + (w + s.eta) ** 2))
        return s.logq(I) - tau * s.eta, float(np.sum(d ** 2))      # complex noise with E|xi|^2 = 1: KL = sum |d|^2


def bisect(f, lo, hi, n=13):                          # f true at hi, false at lo
    for _ in range(n):
        m = 0.5 * (lo + hi)
        lo, hi = (lo, m) if f(m) else (m, hi)
    return hi


def run(beta, eta, E0, L, kl=0.02, noise=0.05):
    s, p = Lattice(beta, eta, E0, L), beta * eta / math.pi
    x = beta / (2 * math.pi) * complex(eta, -E0)
    C = math.exp((loggamma(s.kappa + x) - loggamma(s.kappa - x)).real)
    law = C * (math.pi / 2) ** p * L ** -p
    Ll = bisect(lambda a: s.lower(a)[1] <= kl, 0.5 * L, 1.6 * L + 10)
    Lu = -bisect(lambda a: s.upper(-a)[1] <= noise, -1.5 * L, -0.1 * L)
    lq, k = s.lower(Ll)
    uq, r = s.upper(Lu)
    lo, up = (1 - math.sqrt(k / 2)) * math.exp(lq), math.exp(uq) * (1 + r)      # Pinsker: TV <= sqrt(KL/2)
    return dict(beta=beta, eta=eta, E0=E0, L=L, lower_over_law=lo / law, upper_over_law=up / law, KL=k, noise_over_bias=r,
                Lambda_lower=Ll, Lambda_upper=Lu)


if __name__ == "__main__":
    jobs = [(b, e, E, L) for L in (600, 200, 60, 20) for b, e, E in ((5.0, 1.0, 0.0), (5.0, 1.0, 1.0), (20.0, 0.1, 0.0))]
    with cf.ProcessPoolExecutor(4) as ex:
        rows = sorted(ex.map(run, *zip(*jobs)), key=lambda r: (r["beta"], r["E0"], r["L"]))
    out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else OUT
    out.write_text(json.dumps(dict(experiment="random_noise", label="[NUM]", rows=rows), indent=1))
    for r in rows:
        print(*(f"{v:.4g}" for v in r.values()))
