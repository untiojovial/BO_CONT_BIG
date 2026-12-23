"""THEORY.md section 2 made concrete: quantile design, rational rule and dual pair for a continuous window (mpmath)."""
import mpmath as mp
from flint import arb

from .multiband import Multiband
from .potential import Arcs, band_segments, ray_segment


class Window:
    """S = {0} u bands, Omega = i[w1, w2] (w2=None: ray).  gamma, V and the quantile map of the equilibrium measure."""

    def __init__(self, bands, w1, w2=None, n=48):
        self.bands, self.ray = bands, w2 is None
        sb, so = band_segments(bands), ray_segment(arb(str(w1)), None if w2 is None else arb(str(w2)))
        A = Arcs(sb + so, n)
        flag = [False] * len(sb) + [True] * len(so)
        g, f = A.harmonic_measure(flag)
        num = lambda v: mp.mpf(v.mid().str(mp.mp.dps, radius=False))
        self.gamma = num(g)
        i = len(sb)                                                    # first Omega arc, chart 1/z
        self.seg = [mp.mpc(num(p.real), num(p.imag)) for p in A.segs[i]]
        v = [num(f[A.off[i] + j]) for j in range(n)]                   # values at cos(pi(2j+1)/2n)
        self.cheb = [mp.mpf(2) / n * sum(v[j] * mp.cos(l * mp.pi * (2 * j + 1) / (2 * n)) for j in range(n)) for l in range(n)]
        self.cheb[0] /= 2
        q = abs(mp.fsum(num(m) for m, o in zip(A.masses(f), flag) if o))
        self.V = 1 / q                                                 # g_nu = V on E, nu(E) = 1

    def node(self, t):
        """Point of E with equilibrium mass fraction t in (0,1) from the end cos=1 of the first arc."""
        c = self.cheb
        F = lambda th: th + sum(c[l] / c[0] * mp.sin(l * th) / l for l in range(1, len(c)))
        th = mp.findroot(lambda x: F(x) - mp.pi * t, (mp.mpf(0), mp.pi), solver="anderson", tol=mp.mpf(10) ** (-mp.mp.dps + 8), verify=False)
        p, q = self.seg
        return 1 / ((p + q) / 2 + (q - p) / 2 * mp.cos(th))

    def nodes(self, n):
        m = 2 * n if self.ray else n
        z = [self.node(mp.mpf(2 * j - 1) / (2 * m)) for j in range(1, m + 1)]
        return sorted((abs(mp.im(x)) for x in z), key=float)[::2] if self.ray else sorted(abs(mp.im(x)) for x in z)

    def blaschke(self, om, modes=30):
        zer = [s * 1j * x for x in om for s in (1, -1)]
        w = [self._band_mass(zer, k) for k in range(len(self.bands))]
        M, acc, tot = [], mp.mpf(0), 0
        for x in w[:-1]:
            acc += x
            M.append(int(mp.nint(acc)) - tot)
            tot += M[-1]
        return Multiband(self.bands, zer, M + [len(zer) - tot], modes)

    def _band_mass(self, zer, k):
        if len(self.bands) == 1:
            return mp.mpf(len(zer))
        if not hasattr(self, "_hm"):
            self._hm = HarmonicMeasure(self.bands)
        return mp.fsum(self._hm(z, k) for z in zer)


class HarmonicMeasure:
    """omega(z, K_k) in the complement of the bands: a_0 + sum of layer potentials, Chebyshev collocation."""

    def __init__(self, bands, modes=16):
        self.B = Multiband.__new__(Multiband)
        self.B.bands, g = [(mp.mpf(a), mp.mpf(b)) for a, b in bands], len(bands)
        self.modes, n = modes, modes + 1
        size = g * n + 1                                               # charges m_{k,0..modes}, constant
        A = mp.matrix(size, size)
        for k in range(g):
            for i in range(n):
                ph = mp.pi * (2 * i + 1) / (2 * n)
                row = self._row(self.B.point(k, ph), (k, ph))
                for c, x in enumerate(row):
                    A[k * n + i, c] = x
        for q in range(g):
            A[size - 1, q * n] = 1
        self.s = []
        for k in range(g):
            r = mp.matrix(size, 1)
            for i in range(n):
                r[k * n + i] = 1
            self.s.append(mp.lu_solve(A, r))

    def _row(self, z, side=None):
        out = []
        for q in range(len(self.B.bands)):
            w = mp.expj(side[1]) if side and side[0] == q else self.B.w(q, z)
            out += [mp.log(self.B.rho(q) * abs(w) / 2)] + [mp.re(w ** -l) for l in range(1, self.modes + 1)]
        return out + [mp.mpf(1)]

    def __call__(self, z, k):
        return mp.fsum(a * b for a, b in zip(self._row(z), self.s[k]))


def rule_error(H, om, eps, r0=0, grid=80):
    """Worst-case error bound of the rule R(r)/R(r0); H.zeros = (i w_1, -i w_1, i w_2, ...)."""
    sup = max(abs(H.R(None, (k, mp.pi * i / grid))) for k in range(len(H.bands)) for i in range(grid + 1))
    res = mp.fsum(1 / abs(H.dh(2 * j)) for j in range(len(om)))
    return sup, res, abs(H.R(mp.mpf(r0)))


def dual_pair(H, w1, w2=None, r0=0, grid=240):
    """G = h/((z-r0) sqrt((z-a)(z-b))) on the first band [a,b]: (mass at r0, total variation, sup_Omega |G|)."""
    a, b = H.bands[0]
    phi = lambda z: 1 / ((z - r0) * mp.sqrt(z - a) * mp.sqrt(z - b))
    m = abs(H.h(mp.mpf(r0)) / (mp.sqrt(mp.mpc(r0 - a)) * mp.sqrt(mp.mpc(r0 - b))))
    tv, J = m, 60
    for k in range(len(H.bands)):
        for i in range(J):
            ph = mp.pi * (2 * i + 1) / (2 * J)
            x, h = H.point(k, ph), H.h(None, (k, ph))
            root = mp.sqrt(abs((x - a) * (x - b)))
            val = mp.re(h) if k == 0 else mp.im(h)
            tv += abs(val) / (abs(x - r0) * root) * H.rho(k) * mp.sin(ph) / J        # (1/pi) * (pi/J)
    top = 1 / mp.mpf(w1)
    lo = 1 / mp.mpf(w2) if w2 else top / 2000
    sup = max(abs(H.h(1j / s) * phi(1j / s)) for s in (lo + (top - lo) * mp.sin(mp.pi * i / (2 * grid)) ** 2 for i in range(grid + 1)))
    return m, tv, sup
