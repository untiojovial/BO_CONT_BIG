"""Estimators of A_eta(E0) = int F dmu, F = Poisson kernel at E0 + i eta, from noisy G(i w_k), |noise_k| <= eps.

minimax      the affine rule of the cone program (Lemma 0.1), with its worst-case error
backus_gilbert   affine rule minimising an L2 residual plus lam eps^2 |gamma|_2^2 (Hansen-Lupo-Tantalo style)
tikhonov     ridge inversion of the discretised kernel, parameter from the discrepancy principle
nevanlinna_pick  centre of the Weyl disc of the longest initial block of data that passes the Pick test
projection   nearest causal data: non-negative least squares on a grid, then integrate F
The first two are affine, so their worst case is computed exactly; the other three are not.
"""
import math

import mpmath as mp
import numpy as np
from flint import acb, arb, ctx
from scipy.optimize import nnls

from .recovery import Omega, Problem, certify_lower, certify_upper, solve_ambiguity, working_dps


def poisson(E0, eta, r):
    return eta / (np.pi * ((np.asarray(r) - E0) ** 2 + eta ** 2))


def cauchy(r, m, z):
    """G at the points z for the discrete measure (r, m)."""
    return (np.asarray(m)[None, :] / (np.asarray(z)[:, None] - np.asarray(r)[None, :])).sum(1)


class Affine:
    """T(y) = c + Re sum gamma_k y_k."""

    def __init__(self, c, gamma):
        self.c, self.gamma = float(c), np.asarray(gamma, complex)

    def __call__(self, y):
        return self.c + (self.gamma @ np.asarray(y).T).real

    def residual(self, r, z, F):
        return F - self.c - ((self.gamma[:, None] / (np.asarray(z)[:, None] - np.asarray(r)[None, :])).sum(0)).real

    def worst_case(self, r, z, F, eps):
        """sup over the grid r of the residual, plus eps |gamma|_1."""
        return np.abs(self.residual(r, z, F)).max() + eps * np.abs(self.gamma).sum()


class Setting:
    """S = [lo, hi] (all the estimators know this and mu(S)=1), N Matsubara frequencies, noise bound eps, width eta."""

    def __init__(self, lo, hi, beta, N, eta, eps, m=1500):
        self.lo, self.hi, self.beta, self.N, self.eta, self.eps = lo, hi, beta, N, eta, eps
        self.z = 1j * (2 * np.arange(N) + 1) * np.pi / beta
        # quadrature on S, refined where the kernels live (|r| ~ w_0)
        s = np.pi / beta
        x, w = np.polynomial.legendre.leggauss(m)
        a, b = math.asinh(lo / s), math.asinh(hi / s)
        t = (a + b) / 2 + (b - a) / 2 * x
        self.r, self.w = s * np.sinh(t), s * np.cosh(t) * w * (b - a) / 2
        self.K = 1 / (self.z[:, None] - self.r[None, :])
        self.A = np.vstack([np.ones(m), self.K.real, -self.K.imag]).T          # residual = F - A x, x = (c, Re g, Im g)

    def minimax(self, E0):
        """(rule, certified half width, least favourable signed measure, relative width of the certified enclosure of Delta).
        The rule is certified in ball arithmetic after rounding its coefficients to double precision."""
        P = Problem([], [(arb(self.lo), arb(self.hi))], Omega("matsubara", beta=arb(self.beta), N=self.N), ("lorentz", arb(E0), arb(self.eta)))
        eps = arb(self.eps)
        res = solve_ambiguity(P, eps, keys=list(range(min(self.N, 14))), max_rounds=20, tol=1e-8)
        pts = np.array([[float(r), float(w)] for _, r, w in res.measure])
        old, ctx.dps = ctx.dps, working_dps(eps, 1e-15)
        try:
            lower = certify_lower(P, eps, res, slack="1e-7")
            res.c, res.gamma = arb(float(res.c)), [acb(complex(v)) for v in res.gamma]
            upper = certify_upper(P, eps, res, slack="1e-6")
            if lower is None or upper is None:
                raise ArithmeticError(f"no certificate at E0={E0}, eps={self.eps}")
            half, width = float(upper.abs_upper()) / 2, float((upper - lower) / lower)
        finally:
            ctx.dps = old
        g = np.zeros(self.N, complex)
        for k, v in zip(res.keys, res.gamma):
            g[k] = complex(v)
        return Affine(float(res.c), g), half, pts, width

    def _bg(self, F, lam):
        sw = np.sqrt(self.w)
        reg = np.zeros((2 * self.N, 2 * self.N + 1))
        reg[:, 1:] = np.eye(2 * self.N) * math.sqrt(lam) * self.eps
        x = np.linalg.lstsq(np.vstack([self.A * sw[:, None], reg]), np.concatenate([F * sw, np.zeros(2 * self.N)]), rcond=None)[0]
        return Affine(x[0], x[1:self.N + 1] + 1j * x[self.N + 1:])

    def backus_gilbert(self, E0, lams):
        """(balanced rule, best worst-case rule, its bound).  Balanced: L2 residual / |S|^(1/2) = eps |gamma|_2."""
        F = poisson(E0, self.eta, self.r)
        best, bal = (np.inf, None), (np.inf, None)
        for lam in lams:
            T = self._bg(F, lam)
            wc = T.worst_case(self.r, self.z, F, self.eps)
            res = math.sqrt((self.w * T.residual(self.r, self.z, F) ** 2).sum() / (self.hi - self.lo))
            d = abs(math.log(max(res, 1e-300) / max(self.eps * np.linalg.norm(T.gamma), 1e-300)))
            best = min(best, (wc, id(T), T))
            bal = min(bal, (d, wc, id(T), T))
        return bal[-1], bal[1], best[-1], best[0]

    def tikhonov_prepare(self, m=400):
        r, w = np.polynomial.legendre.leggauss(m)
        a, b = math.asinh(self.lo * self.beta / np.pi), math.asinh(self.hi * self.beta / np.pi)
        t = (a + b) / 2 + (b - a) / 2 * r
        self.tr = np.pi / self.beta * np.sinh(t)
        self.tw = np.pi / self.beta * np.cosh(t) * w * (b - a) / 2
        self.m0 = np.sqrt(self.tw) / (self.hi - self.lo)                        # flat default density, unknowns u = rho sqrt(w)
        K = 1 / (self.z[:, None] - self.tr[None, :]) * np.sqrt(self.tw)[None, :]
        Q = np.vstack([K.real, K.imag])
        n = np.sqrt(self.tw)                                                   # sum rule: n.u = 1, removed by projection (n.n = |S|)
        self.tn = n / np.linalg.norm(n)
        self.tQ = Q
        self.U, self.s, self.Vt = np.linalg.svd(Q - np.outer(Q @ self.tn, self.tn), full_matrices=False)

    def tikhonov(self, y, E0s):
        """Morozov: |K rho - y|_2 = 1.2 (N eps^2 / 2)^(1/2); N eps^2 / 2 is the mean squared norm of uniform noise in the disc.
        Without the safety factor the noise is fitted whenever its norm exceeds the mean, and the inversion explodes."""
        d = np.concatenate([y.real, y.imag]) - self.tQ @ self.m0
        c, goal = self.U.T @ d, 1.44 * self.N * self.eps ** 2 / 2
        rest = max(d @ d - c @ c, 0)
        f = lambda la: rest + ((la / (self.s ** 2 + la) * c) ** 2).sum() - goal
        lo, hi = -40.0, 10.0
        if f(10 ** lo) > 0:
            la = 10 ** lo
        else:
            for _ in range(80):
                mid = (lo + hi) / 2
                lo, hi = (mid, hi) if f(10 ** mid) < 0 else (lo, mid)
            la = 10 ** lo
        u = self.m0 + self.Vt.T @ (self.s / (self.s ** 2 + la) * c)
        return np.array([(poisson(E, self.eta, self.tr) * np.sqrt(self.tw)) @ u for E in E0s])

    def projection_prepare(self, m=300, weight=1e3):
        """Grid of S for the non-negative fit; the sum rule is a row with a large weight."""
        s = np.pi / self.beta
        self.pr = s * np.sinh(np.linspace(math.asinh(self.lo / s), math.asinh(self.hi / s), m))
        K = 1 / (self.z[:, None] - self.pr[None, :])
        self.pA, self.pw = np.vstack([K.real, K.imag, weight * np.ones(m)]), weight

    def projection(self, y, E0s):
        m, res = nnls(self.pA, np.concatenate([y.real, y.imag, [self.pw]]), maxiter=20000)
        return np.array([poisson(E, self.eta, self.pr) @ m for E in E0s])

    def nevanlinna_pick(self, y, E0s, dps=60):
        """Schur algorithm for -G (which maps C_+ to itself).  Returns the centres, the radii and the block length used."""
        with mp.workdps(dps):
            z = [mp.mpc(0, mp.mpf(float(v.imag))) for v in self.z]
            th, used, T = [], 0, []
            for k in range(self.N):
                w = -mp.mpc(complex(y[k]))
                v = (w - 1j) / (w + 1j)
                # strip the previous parameters: theta = (h t + g)/(1 + conj(g) h t)
                for j in range(k):
                    h = (z[k] - z[j]) / (z[k] - mp.conj(z[j]))
                    v = (v - th[j]) / (h * (1 - mp.conj(th[j]) * v))
                if abs(v) >= 1:
                    break
                th.append(v)
                used += 1
            cen, rad = [], []
            for E in E0s:
                x = mp.mpc(E, self.eta)
                a, b, c, d = mp.mpc(1), mp.mpc(0), mp.mpc(0), mp.mpc(1)
                for j in range(used):
                    h = (x - z[j]) / (x - mp.conj(z[j]))
                    g = th[j]
                    a, b, c, d = a * h + b * mp.conj(g) * h, a * g + b, c * h + d * mp.conj(g) * h, c * g + d
                # -G = i(1+theta)/(1-theta), theta = (a t + b)/(c t + d): Moebius image of the unit disc
                A, B, C, D = 1j * (a + c), 1j * (b + d), c - a, d - b
                q = abs(D) ** 2 - abs(C) ** 2
                cen.append(float(mp.im((B * mp.conj(D) - A * mp.conj(C)) / q) / mp.pi))
                rad.append(float(abs(A * D - B * C) / q / mp.pi))
            return np.array(cen), np.array(rad), used
