"""THEORY.md section 3 made concrete (mpmath): explicit rule R = h + 1/h and dual pair for S = {0} u K, K connected on the
sphere:  ('ray',a): [a,inf);  ('two',a): R minus (-a,a);  ('band',a,b): [a,b].  Data: Matsubara lattice."""
import mpmath as mp


class Gapped:
    def __init__(self, kind, *ab):
        self.kind, self.ab = kind, tuple(map(mp.mpf, ab))

    def s(self, z):
        """conformal map of the complement of K onto Re s > 0, s(conj z) = conj s(z)"""
        a = self.ab[0]
        if self.kind == "ray":
            return mp.sqrt(a - z)
        return mp.sqrt((a - z) / (a + z)) if self.kind == "two" else mp.sqrt((a - z) / (self.ab[1] - z))

    def ds(self, z):
        a, s = self.ab[0], self.s(z)
        if self.kind == "ray":
            return -1 / (2 * s)
        return -a / (s * (a + z) ** 2) if self.kind == "two" else (a - self.ab[1]) / (2 * s * (self.ab[1] - z) ** 2)

    def h(self, z, om):
        s, v = self.s(z), mp.mpf(1)
        for w in om:
            t = self.s(1j * w)
            v *= (s - t) * (s - mp.conj(t)) / ((s + mp.conj(t)) * (s + t))
        return v

    def residue(self, k, om):
        """1/|h'(i w_k)|"""
        t = self.s(1j * om[k])
        o = [w for j, w in enumerate(om) if j != k]
        own = (t - mp.conj(t)) / (2 * mp.re(t) * 2 * t)
        return 1 / abs(self.h(1j * om[k], o) * own * self.ds(1j * om[k]))

    def upper(self, om, eps):
        """Delta <= 2 E of the rule R(r)/R(0), R = h + 1/h (|R| <= 2 on K)"""
        h0 = mp.re(self.h(mp.mpf(0), om))
        return 2 * (2 + eps * sum(2 * self.residue(k, om) for k in range(len(om)))) / (h0 + 1 / h0)

    def lower(self, om, eps, lattice, tau=0):
        """mass at 0 of G = c0 h e^{-tau p} phi; lattice: frequencies at which |G| <= 2 eps is imposed (first ones; p kills the rest)"""
        a = self.ab[0]
        p = {"ray": lambda z: mp.sqrt(a - z), "two": lambda z: mp.sqrt(a - z) * mp.sqrt(a + z), "band": lambda z: mp.mpf(0)}[self.kind]
        root = {"ray": lambda z: mp.sqrt(a - z), "two": lambda z: mp.sqrt(a - z) * mp.sqrt(a + z),
                "band": lambda z: mp.sqrt(a - z) * mp.sqrt(self.ab[-1] - z)}[self.kind]
        G = lambda z: self.h(z, om) * mp.exp(-tau * p(z)) / (z * root(z))
        # |G_+| <= 1/(|t| |root|) on K, integrated in closed form
        if self.kind == "ray":
            tv = 1 / mp.sqrt(a)                                              # (1/pi) int_a^inf dt/(t sqrt(t-a))
        elif self.kind == "two":
            tv = 1 / a                                                       # (2/pi) int_a^inf dt/(t sqrt(t^2-a^2))
        else:
            tv = 1 / mp.sqrt(a * self.ab[1])
        m = mp.re(self.h(mp.mpf(0), om)) * mp.exp(-tau * p(mp.mpf(0))) / root(mp.mpf(0))
        sup = max([abs(G(1j * w)) for w in lattice if w not in om] or [mp.mpf(0)])
        c0 = min(2 / (tv + m), 2 * eps / sup if sup else mp.inf)
        return c0 * m
