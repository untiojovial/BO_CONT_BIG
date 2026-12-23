"""Logarithmic potential theory for unions of straight arcs (Symm's equation, spectral accuracy).

Everything is done in the chart w = 1/(z - r0): the target atom r0 sits at infinity, the bands and
the data set become compact segments.  With arcs K = S' u Omega' (disjoint segments):

  harmonic measure:  u(w) = gamma - int log|w-t| dnu(t),  nu(K)=0, u=1 on Omega', u=0 on S';
                     u(infinity) = gamma = omega(r0; Omega, C^ \\ (S_bg u Omega)).
  Green function:    g(w) = V + int log|w-t| dnu(t),  nu(K)=1, g=0 on K  (pole at infinity).

Densities are f(x)/sqrt(1-x^2) on each arc, f discretised at Chebyshev nodes (exponential
convergence for disjoint arcs).
"""
from __future__ import annotations

from flint import acb, arb, arb_mat, ctx


class Arcs:
    def __init__(self, segs, n):
        """segs: list of (p,q) complex end points in the w-plane; n: nodes per arc (int or list)."""
        self.segs = [(acb(p), acb(q)) for p, q in segs]
        self.n = [n] * len(segs) if isinstance(n, int) else list(n)
        pi = arb.pi()
        self.x, self.t, self.arc = [], [], []
        for a, ((p, q), m) in enumerate(zip(self.segs, self.n)):
            for i in range(m):
                x = (pi * (2 * i + 1) / (2 * m)).cos()
                self.x.append(x)
                self.t.append(((p + q) / 2 + (q - p) / 2 * x))
                self.arc.append(a)
        self.N = len(self.t)
        self.off = [sum(self.n[:a]) for a in range(len(segs))]
        self._A = self._matrix()

    def _matrix(self):
        """A[i][j]: int log|t_i - s| f_j(s) dnu with quadrature weights absorbed (f nodal, weight pi/n)."""
        pi = arb.pi()
        A = [[arb(0)] * self.N for _ in range(self.N)]
        for a, m in enumerate(self.n):
            o = self.off[a]
            p, q = self.segs[a]
            lh = (abs(q - p) / 2).log()
            # self block: L[f](x_i) = sum_j f_j (pi/m) [ log h - log 2 - sum_{k=1}^{m-1} (2/k) T_k(x_i)T_k(x_j) ]
            th = [pi * (2 * i + 1) / (2 * m) for i in range(m)]
            cosk = [[(k * t).cos() for k in range(m)] for t in th]
            C = arb_mat(m, m, [cosk[i][k] for i in range(m) for k in range(m)])
            D = arb_mat(m, m, [(cosk[j][k] * (-arb(2) / k if k else lh - arb(2).log())) for k in range(m) for j in range(m)])
            B = (C * D).tolist()
            for i in range(m):
                for j in range(m):
                    A[o + i][o + j] = B[i][j] * pi / m
            for i in range(self.N):
                if self.arc[i] != a:
                    for j in range(m):
                        A[i][o + j] = abs(self.t[i] - self.t[o + j]).log() * pi / m
        return A

    def _bordered(self, rhs, sign, total):
        """Solve sign*A f + c = rhs, sum weights f = total. Returns (f, c)."""
        pi = arb.pi()
        N = self.N
        M = [[sign * self._A[i][j] for j in range(N)] + [arb(1)] for i in range(N)]
        M.append([pi / self.n[self.arc[j]] for j in range(N)] + [arb(0)])
        s = arb_mat(M).solve(arb_mat(N + 1, 1, list(rhs) + [arb(total)])).entries()
        return s[:N], s[N]

    def harmonic_measure(self, in_omega):
        """in_omega: list of bool per arc. Returns (gamma, density)."""
        f, c = self._bordered([arb(1) if in_omega[self.arc[i]] else arb(0) for i in range(self.N)], -1, 0)
        return c, f

    def green(self):
        """Green function with pole at infinity: returns (V, density); g(w)=V+int log|w-t| dnu."""
        f, V = self._bordered([arb(0)] * self.N, 1, 1)
        return V, f

    def potential(self, f, w):
        """int log|w-t| dnu(t) at a point w away from the arcs."""
        pi = arb.pi()
        w = acb(w)
        return sum((abs(w - t).log() * fj * pi / self.n[a] for t, fj, a in zip(self.t, f, self.arc)), arb(0))

    def masses(self, f):
        pi = arb.pi()
        return [sum((f[self.off[a] + j] for j in range(m)), arb(0)) * pi / m for a, m in enumerate(self.n)]


def to_w(z, r0=0):
    return 1 / (acb(z) - acb(r0))


def ray_segment(w1, w2=None):
    """Image of {|Im z| in [w1,w2]} on the imaginary axis (r0=0) as arcs in the w chart."""
    w1 = arb(w1)
    if w2 is None:
        return [(acb(0, -1 / w1), acb(0, 1 / w1))]
    w2 = arb(w2)
    return [(acb(0, -1 / w1), acb(0, -1 / w2)), (acb(0, 1 / w2), acb(0, 1 / w1))]


def band_segments(bands, r0=0):
    return [(1 / (acb(a) - acb(r0)), 1 / (acb(b) - acb(r0))) for a, b in bands]


def harmonic_exponent(bands, w1, w2=None, r0=0, n=60):
    """gamma = omega(r0; Omega, C^ \\ (S_bg u Omega)) for Omega = +-i[w1,w2] (w2=None: infinity).
    Only r0 = 0 is supported for the imaginary-axis data (shift the bands otherwise)."""
    assert r0 == 0
    sb, so = band_segments(bands), ray_segment(w1, w2)
    A = Arcs(sb + so, n)
    return A.harmonic_measure([False] * len(sb) + [True] * len(so))[0]


# ------------------------------------------------------------------ constrained equilibrium
def constrained_value(bands, beta, L, wstar, n=40, exact_nodes=None):
    """U(w*) = L gamma(w*) + (beta/pi) int_0^{w*} g_{w*}(1/(i w)) dw  (or the exact node sum)."""
    sb = band_segments(bands)
    A = Arcs(sb + ray_segment(wstar), n)
    gam, _ = A.harmonic_measure([False] * len(sb) + [True])
    V, f = A.green()
    g = lambda w: V + A.potential(f, acb(0, -1 / arb(w)))
    beta, wstar = arb(beta), arb(wstar)
    if exact_nodes is not None:
        s = sum((2 * g((2 * k + 1) * arb.pi() / beta) for k in range(exact_nodes)), arb(0))
        return arb(L) * gam + s, gam
    # int_0^{w*} g dw : potential of the measure is explicit in the arcs; use Gauss-Legendre after
    # w = w* s^2 (2 - s)^... ; sqrt behaviour at w*, log at 0  ->  tanh-sinh
    tot = arb(0)
    h = arb(1) / 16
    pi = arb.pi()
    for k in range(-64, 65):
        t = h * k
        x = ((pi / 2 * t.sinh()).tanh() + 1) / 2
        dx = pi / 4 * t.cosh() / (pi / 2 * t.sinh()).cosh() ** 2
        w = wstar * x
        if float(x) < 1e-25 or float(1 - x) < 1e-25:
            continue
        tot += g(w) * dx * wstar * h
    return arb(L) * gam + beta / pi * tot, gam


def constrained_equilibrium(bands, beta, L, n=40, wlo=1e-3, whi=None, it=60):
    """Minimise U over w* (golden section on log w*). Returns (U_min, w*)."""
    import math
    whi = whi or max(50.0, 60.0 * float(L) / float(beta))
    f = lambda lw: float(constrained_value(bands, beta, L, math.exp(lw), n)[0])
    a, b = math.log(wlo), math.log(whi)
    r = (math.sqrt(5) - 1) / 2
    c, d = b - r * (b - a), a + r * (b - a)
    fc, fd = f(c), f(d)
    for _ in range(it):
        if fc < fd:
            b, d, fd = d, c, fc
            c = b - r * (b - a)
            fc = f(c)
        else:
            a, c, fc = c, d, fd
            d = a + r * (b - a)
            fd = f(d)
        if b - a < 1e-6:
            break
    w = math.exp((a + b) / 2)
    return min(fc, fd), w
