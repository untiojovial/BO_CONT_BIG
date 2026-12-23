"""Rigorous sup bounds for sums of simple poles, in ball arithmetic (Arb).

All certificates reduce to functions  f(y) = C + sum_j g_j / (zeta_j - y)  of a real variable y
that stay away from the poles zeta_j.  On a panel |y-m| <= h with h <= min_j|zeta_j-m|/3 the
function is replaced by its Taylor polynomial of degree K plus the explicit remainder
sum_j |g_j| (h/d_j)^{K+1} / (d_j - h),  d_j = |zeta_j - m|;  the polynomial is then bounded by
adaptive bisection.  Every inequality is decided with balls, so a True answer is a proof (modulo
the correctness of Arb and of this code).
"""
from __future__ import annotations

from flint import acb, arb, ctx


class PoleSum:
    def __init__(self, C, g, zeta, lin=0):
        """C + lin*y + sum g/(zeta - y)."""
        self.C, self.g, self.zeta = acb(C), [acb(x) for x in g], [acb(x) for x in zeta]
        self.lin = acb(lin)

    def __call__(self, y):
        s = self.C + self.lin * y
        for g, z in zip(self.g, self.zeta):
            s += g / (z - y)
        return s


def _size(val: acb, mode: str) -> arb:
    return abs(val.real) if mode == "re" else abs(val)


def _upper(x: arb) -> arb:
    return x.abs_upper()


def _ball(m, h):
    return arb(m, _upper(arb(h)))


def _polyval(c, x):
    s = acb(0)
    for ck in reversed(c):
        s = s * x + ck
    return s


def sup_leq(f: PoleSum, p, q, target, mode="re", lattice=None, max_depth=None) -> bool:
    """Prove  size(f(y)) <= target for all y in [p,q] (or for lattice points y=o+k*s, k1<=k<=k2).

    mode: 're' bounds |Re f|, 'abs' bounds |f|.  lattice = (o, s, k1, k2) replaces [p,q].
    Returns False if the bound could not be proved.  At a contact point a slack of 10^-s needs about 1.7 s bisections.
    """
    max_depth = max_depth or max(70, ctx.prec // 4)
    target = arb(target)
    if lattice is not None:
        o, s, k1, k2 = lattice
        stack = [(k1, k2)]
        bounds = lambda t: (o + s * t[0], o + s * t[1])
    else:
        stack = [(arb(p), arb(q))]
        bounds = lambda t: t
    npanel = 0
    while stack:
        t = stack.pop()
        if lattice is not None and t[0] > t[1]:
            continue
        lo, hi = bounds(t)
        if lattice is not None and t[0] == t[1]:
            if not (_size(f(lo), mode) <= target):
                return False
            continue
        m = ((lo + hi) / 2).mid()
        h = _upper((hi - lo) / 2 + arb(0, 0)) * (1 + arb(2) ** (-ctx.prec // 2))
        ds = [abs(z - m) for z in f.zeta]
        dmin = min((d.abs_lower() for d in ds), key=float)
        if not (3 * h <= dmin):
            if lattice is not None:
                c = (t[0] + t[1]) // 2
                stack += [(t[0], c), (c + 1, t[1])]
            else:
                stack += [(t[0], m), (m, t[1])]
            npanel += 1
            if npanel > 20000:
                return False
            continue
        K = int(ctx.prec / 2 / 1.584) + 8  # (1/3)^K ~ 2^{-prec/2}
        coef = []
        pw = [g / (z - m) for g, z in zip(f.g, f.zeta)]
        inv = [1 / (z - m) for z in f.zeta]
        for k in range(K + 1):
            coef.append(sum(pw, acb(0)))
            pw = [a * b for a, b in zip(pw, inv)]
        coef[0] += f.C + f.lin * m
        coef[1] += f.lin
        rem = arb(0)
        for g, d in zip(f.g, ds):
            rem += abs(g) * (h / d) ** (K + 1) / (d - h)
        rem = _upper(rem)
        c1 = [k * coef[k] for k in range(1, K + 1)]
        c2 = [k * c1[k] for k in range(1, K)]
        # bisection in the local variable
        if lattice is not None:
            sub = [(t[0], t[1], 0)]
        else:
            sub = [(-h, h, 0)]
        while sub:
            u, w, dep = sub.pop()
            if lattice is not None:
                if u > w:
                    continue
                ulo, uhi = o + s * u - m, o + s * w - m
                if u == w:
                    if not (_size(_polyval(coef, ulo), mode) + rem <= target):
                        return False
                    continue
            else:
                ulo, uhi = u, w
            x = ((ulo + uhi) / 2).mid()
            dl = _upper((uhi - ulo) / 2) * (1 + arb(2) ** (-ctx.prec // 2))
            B = _polyval(c2, acb(_ball(x, dl)))
            v0, v1 = _polyval(coef, x), _polyval(c1, x)
            if mode == "re":
                bd = abs(v0.real) + abs(v1.real) * dl + abs(B.real) * dl * dl / 2 + rem
            else:
                # |f|: use d|f|^2 for a sharp first-order term: |f(x+t)|^2 <= |v0|^2 + 2 Re(conj v0 v1) t + ...
                q2 = abs(v0) ** 2 + 2 * abs((v0.conjugate() * v1).real) * dl
                q2 += dl * dl * (abs(v1) ** 2 + abs(v0) * abs(B)) + dl ** 3 * abs(v1) * abs(B) + dl ** 4 * abs(B) ** 2 / 4
                bd = _upper(q2).sqrt() + rem
            if bd <= target:
                continue
            if dep >= max_depth:
                return False
            if lattice is not None:
                c = (u + w) // 2
                sub += [(u, c, dep + 1), (c + 1, w, dep + 1)]
            else:
                sub += [(u, x, dep + 1), (x, w, dep + 1)]
    return True
