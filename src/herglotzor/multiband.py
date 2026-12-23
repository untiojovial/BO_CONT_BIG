"""Multiband Blaschke-type function and explicit rational rule (THEORY.md section 2), mpmath.

Bands K_k = [a_k, b_k], distinct zeros zeta_j off the bands, integers M_k with sum M_k = n.  There is a unique
    h(z) = e^C prod_j (z - zeta_j) exp(-int log(z - t) dm(t)),   m real on the bands, m(K_k) = M_k,
with |h| = e^{c_k} constant on K_k and max c_k = 0.  h is single valued because the M_k are integers.
R = 1/h + sum_k e^{-2 c_k} h*^{(k)} is rational: R = R(inf) + sum_j 1/(h'(zeta_j)(z - zeta_j)), bounded on the bands.
Chebyshev form: w_k = Joukowski variable of band k (|w_k| > 1), rho_k = half length,
    exp(-int log(z-t) dm) = prod_k (2/(rho_k w_k))^{M_k} exp(sum_{l>=1} m_{k,l} w_k^{-l} / l).
"""
import mpmath as mp


class Multiband:
    def __init__(self, bands, zeros, M, modes=40):
        self.bands = [(mp.mpf(a), mp.mpf(b)) for a, b in bands]
        self.zeros, self.M, self.modes = [mp.mpc(z) for z in zeros], list(M), modes
        assert sum(M) == len(zeros)
        g, n = len(bands), modes + 1
        size = g * modes + g                                   # m_{k,l} (l=1..modes) and d_k = c_k - C
        A, rhs = mp.matrix(size, size), mp.matrix(size, 1)
        for k in range(g):
            for i in range(n):
                row, ph = k * n + i, mp.pi * (2 * i + 1) / (2 * n)
                x = self.point(k, ph)
                rhs[row] = -sum(mp.log(abs(x - z)) for z in self.zeros)
                for q in range(g):
                    w = mp.expj(ph) if q == k else self.w(q, x)
                    rhs[row] -= self.M[q] * mp.log(2 / (self.rho(q) * abs(w)))
                    for l in range(1, n):
                        A[row, q * modes + l - 1] = mp.re(w ** -l) / l
                A[row, g * modes + k] = -1
        s = mp.lu_solve(A, rhs)
        self.m = [[s[k * modes + l] for l in range(modes)] for k in range(g)]
        d = [s[g * modes + k] for k in range(g)]
        self.C = -max(d)
        self.c = [x + self.C for x in d]
        self._jump()

    def rho(self, k):
        return (self.bands[k][1] - self.bands[k][0]) / 2

    def point(self, k, ph):
        a, b = self.bands[k]
        return (a + b) / 2 + (b - a) / 2 * mp.cos(ph)

    def w(self, k, z):
        a, b = self.bands[k]
        u = (2 * z - a - b) / (b - a)
        r = mp.sqrt(u - 1) * mp.sqrt(u + 1)
        return u + r if abs(u + r) >= 1 else u - r

    def h(self, z, side=None):
        """side = (k, phi): boundary value on band k at w_k = e^{i phi}."""
        if side:
            z = self.point(*side)
        v = mp.exp(self.C) * mp.fprod(z - x for x in self.zeros)
        for q in range(len(self.bands)):
            w = mp.expj(side[1]) if side and side[0] == q else self.w(q, z)
            v *= (2 / (self.rho(q) * w)) ** self.M[q] * mp.exp(sum(self.m[q][l - 1] * w ** -l / l for l in range(1, self.modes + 1)))
        return v

    def dh(self, j):
        z = self.zeros[j]                                       # h/(z - zeta_j) at zeta_j
        rest = [x for i, x in enumerate(self.zeros) if i != j]
        v = mp.exp(self.C) * mp.fprod(z - x for x in rest)
        for q in range(len(self.bands)):
            w = self.w(q, z)
            v *= (2 / (self.rho(q) * w)) ** self.M[q] * mp.exp(sum(self.m[q][l - 1] * w ** -l / l for l in range(1, self.modes + 1)))
        return v

    def _jump(self):
        """h*(z) = conj h(conj z) = h*(inf) + sum_k h*^{(k)},  h*^{(k)}(z) = sum_l a_{k,l} w_k^{-l} (jump on band k only)."""
        J = 2 * self.modes + 2
        self.a = []
        for k in range(len(self.bands)):
            v = [self.h(None, (k, mp.pi * i / J)) for i in range(1, J)]
            u = [self.h(None, (k, -mp.pi * i / J)) for i in range(1, J)]
            jump = [(mp.conj(y) - mp.conj(x)) / (-2j) for x, y in zip(v, u)]                # (h*_+ - h*_-)/(-2i)
            self.a.append([mp.mpf(2) / J * sum(q * mp.sin(mp.pi * l * i / J) for i, q in enumerate(jump, 1)) for l in range(1, J)])

    def part(self, k, z, side=None):
        w = mp.expj(side[1]) if side and side[0] == k else self.w(k, z)
        return sum(c * w ** -l for l, c in enumerate(self.a[k], 1))

    def R(self, z, side=None):
        if side:
            z = self.point(*side)
        return 1 / self.h(z, side) + sum(mp.exp(-2 * self.c[k]) * self.part(k, z, side) for k in range(len(self.bands)))
