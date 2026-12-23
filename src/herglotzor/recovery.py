"""Worst-case ambiguity Delta_eps for Cauchy-Stieltjes data: semi-infinite solver.

Delta = sup { L(s) : s real measure on S, s(S)=0, |s|(S)<=2, |G_s(z)| <= 2 eps on Omega }.
S = atoms + bands ([a,b] or [a,oo)).   Omega = Matsubara lattice (all k>=0, or k<N), a finite
list, or an interval of the imaginary axis.  F = indicator of an atom, or a Lorentzian.

Stage 1: interior point on a grid of S with exchange of points and nodes, until the active
structure (contact points, active nodes) is stable.  Stage 2: Newton on the full KKT system with
contact points (and node positions, for a ray) as unknowns: quadratic convergence.  Stage 3: both
sides are evaluated on the full S and the full Omega: `upper` from the affine rule, `lower` from
the rescaled measure.  These are [NUM]; `certify_*` turn them into a rigorous enclosure [ARB].
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field

from flint import acb, arb, arb_mat, ctx

from .certify import PoleSum, sup_leq
from .socp import solve


@dataclass
class Omega:
    """kind 'matsubara': z=i(2k+1)pi/beta for all k>=0, or 0<=k<N if N is given.
    kind 'list': explicit nodes.  kind 'ray': z=i w, w in [w1,w2]."""
    kind: str
    beta: arb = None
    N: int = None
    nodes: list = None
    w1: arb = None
    w2: arb = None

    def z(self, key):
        if self.kind == "matsubara":
            return acb(0, (2 * key + 1) * arb.pi() / self.beta)
        if self.kind == "list":
            return acb(self.nodes[key])
        return acb(0, key)


@dataclass
class Problem:
    atoms: list
    bands: list                 # [(a,b)], b=None for +infinity
    omega: Omega
    target: tuple               # ('atom', index) or ('lorentz', E0, eta)

    def F(self, r, atom_index=None):
        if self.target[0] == "atom":
            return arb(1) if atom_index == self.target[1] else arb(0)
        if r is None:
            return arb(0)
        E0, eta = self.target[1], self.target[2]
        return eta / (arb.pi() * ((r - E0) ** 2 + eta * eta))

    def dF(self, r):
        if self.target[0] == "atom":
            return arb(0), arb(0)
        E0, eta = self.target[1], self.target[2]
        q = (r - E0) ** 2 + eta * eta
        d1 = -2 * (r - E0) * eta / (arb.pi() * q * q)
        d2 = eta / arb.pi() * (8 * (r - E0) ** 2 / q ** 3 - 2 / q ** 2)
        return d1, d2


@dataclass
class Result:
    value: arb
    upper: arb
    lower: arb
    c: arb = None
    keys: list = field(default_factory=list)     # node keys carrying the rule
    gamma: list = field(default_factory=list)
    measure: list = field(default_factory=list)  # (atom index or None, r or None, weight), TV<=2
    rounds: int = 0
    polished: bool = False

    @property
    def relgap(self):
        return float((self.upper - self.lower) / self.upper)


def _cheb(a, b, n):
    pi = arb.pi()
    return [((a + b) / 2 - (b - a) / 2 * (pi * i / (n - 1)).cos()).mid() for i in range(n)]


def _band_grid(band, n, wmax, scale=None):
    a, b = band
    if b is not None:
        if scale is not None and float(b - a) > 30 * scale:      # wide band: resolve all scales around 0
            lo, hi = math.asinh(float(a) / scale), math.asinh(float(b) / scale)
            m = n + int(6 * (hi - lo))
            g = [(arb(scale) * arb(lo + (hi - lo) * i / (m - 1)).sinh()).mid() for i in range(m)]
            g[0], g[-1] = arb(a).mid(), arb(b).mid()
            out = []                                             # plus Chebyshev points: contacts cluster at the band edges
            for r in sorted(g + _cheb(arb(a), arb(b), n), key=float):
                if not out or float(r - out[-1]) > 1e-9 * float(arb(b) - arb(a)):
                    out.append(r)
            return out[:-1] + [arb(b).mid()]
        return _cheb(arb(a), arb(b), n)
    lo, hi = math.log(1e-3), math.log(max(10.0, 30 * wmax / float(arb(a))))
    out = [arb(a).mid()]
    out += [(arb(a) + arb(a) * arb(lo + (hi - lo) * i / (n - 1)).exp()).mid() for i in range(n)]
    return out + [None]


def _top(*v):
    """Exact maximum of mid points (comparing in double precision loses everything below 1e-16)."""
    best = v[0]
    for x in v[1:]:
        if x > best:
            best = x
    return best


def _newton_max(f, x0, xl, xr, steps):
    """(best x, f, converged) for a maximum in (xl, xr)."""
    h = ((xr - xl) * arb(10) ** (-(ctx.dps // 4))).mid()
    best, fb, x = x0, f(x0), x0
    for _ in range(steps):
        fp, fm, f0 = f(x + h), f(x - h), f(x)
        d1, d2 = (fp - fm) / (2 * h), (fp - 2 * f0 + fm) / (h * h)
        if not (d2 < 0):
            return best, fb, False
        dx = (-d1 / d2).mid()
        x = (x + dx).mid()
        if not (x > xl and x < xr):
            return best, fb, False
        fx = f(x)
        if fx > fb:
            best, fb = x, fx.mid()
        if abs(dx) < (xr - xl) * arb(10) ** (-(ctx.dps // 5)):
            return best, fb, True
    return best, fb, False


def _refine_max(f, x0, xl, xr, steps=8):
    """Local maximum in [xl, xr].  x0 may be an end point: then the function may still rise inwards (E-017)."""
    if x0 == xl or x0 == xr:
        other = xr if x0 == xl else xl
        d, f0 = other - x0, f(x0)
        if not (f((x0 + d * arb(10) ** (-(ctx.dps // 4))).mid()) > f0):
            return x0, f0
        best, fb, ok = x0, f0, False
    else:
        best, fb, ok = _newton_max(f, x0, xl, xr, steps)
    if not ok:                                               # golden section, then Newton again
        q = (arb(5).sqrt().mid() - 1) / 2
        lo, hi = xl, xr
        u, v = (hi - q * (hi - lo)).mid(), (lo + q * (hi - lo)).mid()
        fu, fv = f(u), f(v)
        for _ in range(24):
            if fu > fv:
                hi, v, fv = v, u, fu
                u = (hi - q * (hi - lo)).mid()
                fu = f(u)
            else:
                lo, u, fu = u, v, fv
                v = (lo + q * (hi - lo)).mid()
                fv = f(v)
        x, fx = (u, fu) if fu > fv else (v, fv)
        if fx > fb:
            best, fb = x, fx
        y, fy, _ = _newton_max(f, x, xl, xr, 2 * steps)
        if fy > fb:
            best, fb = y, fy
    return best, fb


class _State:
    """A rule (c, gamma on nodes) and a signed measure w (TV<=1) for the problem."""

    def __init__(self, P, eps, keys, c, gam, pts, w):
        self.P, self.eps, self.keys = P, eps, keys
        self.zs = [P.omega.z(k) for k in keys]
        self.c, self.gam, self.pts, self.w = c, gam, pts, w      # pts: (atom index|None, r|None)

    def psi(self, r, ai=None):
        s = self.P.F(r, ai) - self.c
        if r is not None:
            for g, z in zip(self.gam, self.zs):
                s -= (g / (z - r)).real
        return s.mid()

    def G(self, z):
        s = acb(0)
        for (ai, r), x in zip(self.pts, self.w):
            if r is not None:
                s += x / (z - r)
        return abs(2 * s).mid()


def _scan_residual(st: _State, E, tol, base):
    """sup over S of |psi| and the list of contact candidates above E(1+tol)."""
    P = st.P
    sup = arb(0)
    new = []
    for i, r in enumerate(P.atoms):
        sup = _top(sup, abs(st.psi(r, i)).mid())
    coef = [x for g in st.gam for x in (g.real, -g.imag)]
    for bi, band in enumerate(P.bands):
        grid = [r for r in base[bi] if r is not None]
        grid = sorted(set(grid), key=float)
        if band[1] is None:
            sup = _top(sup, abs(st.c).mid())
            if abs(st.c) > E * (1 + tol):
                new.append((None, None))
            top = grid[-1]
            grid += [(top * arb(3) ** i).mid() for i in range(1, 8)]
        R = arb_mat([[x for z in st.zs for u in (1 / (z - r),) for x in (u.real.mid(), u.imag.mid())] for r in grid])
        val = (R * arb_mat(len(coef), 1, coef)).mid().entries() if coef else [arb(0)] * len(grid)
        ph = [(P.F(r) - st.c - v).mid() for r, v in zip(grid, val)]
        n = len(grid)
        for i in range(n):
            a = abs(ph[i])
            if a < E / 2:
                continue
            sg = 1 if ph[i] > 0 else -1
            if (i > 0 and sg * ph[i - 1] > a) or (i < n - 1 and sg * ph[i + 1] > a):
                continue
            x, fx = _refine_max(lambda r: sg * st.psi(r), grid[i], grid[max(i - 1, 0)], grid[min(i + 1, n - 1)])
            sup = _top(sup, fx.mid())
            if fx > E * (1 + tol):
                new.append((None, x))
    return sup, new


def _scan_nodes(st: _State, tol, geom):
    """sup over Omega of |G|/(2 eps) and the violated local maxima not already present."""
    om, eps = st.P.omega, st.eps
    keys = st.keys
    viol, new = arb(0), []
    f = lambda k: (st.G(om.z(k)) / (2 * eps)).mid()
    if om.kind == "list":
        vals = [f(k) for k in range(len(om.nodes))]              # every node, also those left out of the starting set
        new = [k for k, v in enumerate(vals) if v > 1 + tol and k not in keys]
        return _top(*vals), sorted(new, key=lambda k: -float(vals[k]))[:12]
    if om.kind == "matsubara":
        if om.N is not None:
            cand = list(range(om.N))
        else:
            K = max(keys)
            cand = list(range(0, max(60, 2 * len(keys))))
            x = float(cand[-1])
            top = max(1e4, 1e3 * K)
            while x < top:
                x = max(x * geom, x + 1)
                cand.append(int(x))
        vals = [f(k) for k in cand]
        for i, k in enumerate(cand):
            if vals[i] > viol:
                viol = vals[i]
            if (i > 0 and vals[i - 1] > vals[i]) or (i + 1 < len(cand) and vals[i + 1] > vals[i]):
                continue
            lo, hi = cand[max(i - 1, 0)], cand[min(i + 1, len(cand) - 1)]
            while hi - lo > 3:
                m = (lo + hi) // 2
                if f(m) < f(m + 1):
                    lo = m + 1
                else:
                    hi = m
            kb = max(range(lo, hi + 1), key=lambda q: float(f(q)))
            v = f(kb)
            viol = _top(viol, v)
            if v > 1 + tol and kb not in keys:
                new.append(kb)
        return viol, new
    # the whole of [w1, w2] is scanned, whatever nodes have been pruned
    base = [(om.w1 * (om.w2 / om.w1) ** (arb(i) / 24)).mid() for i in range(1, 24)]
    ks = [om.w1.mid()]
    for x in sorted(list(keys) + base, key=float) + [om.w2.mid()]:
        if float((x - ks[-1]) / x) > 1e-12:
            ks.append(x)
    ks[-1] = om.w2.mid()
    grid = []
    for x, y in zip(ks[:-1], ks[1:]):
        grid += [(x * (y / x) ** (arb(i) / 3)).mid() for i in range(3)]
    grid.append(ks[-1])
    vals = [f(x) for x in grid]
    for i in range(len(grid)):
        if (i > 0 and vals[i - 1] > vals[i]) or (i + 1 < len(grid) and vals[i + 1] > vals[i]):
            continue
        x, fx = _refine_max(f, grid[i], grid[max(i - 1, 0)], grid[min(i + 1, len(grid) - 1)])
        viol = _top(viol, fx)
        if fx > 1 + tol:
            new.append(x)
    return viol, new


def _polish(st: _State, E, steps=16, wthr=1e-9):
    """`_polish_once`, retried with more digits when the (badly scaled) linear solve fails."""
    base = ctx.dps
    try:
        for f in (1, 2, 4):
            ctx.dps = f * base
            out = _polish_once(st, E, steps, wthr)
            if out != "singular":
                return out
        return None
    finally:
        ctx.dps = base


def _polish_once(st: _State, E, steps, wthr):
    """Newton on the KKT system starting from the grid solution. Returns a new _State and E or None."""
    P, eps, om = st.P, st.eps, st.P.omega
    ray = om.kind == "ray"
    # active contact points: merge neighbours of equal sign
    order = sorted(range(len(st.pts)), key=lambda i: (st.pts[i][0] is None, 1e300 if st.pts[i][1] is None else float(st.pts[i][1])))
    act, last = [], None
    for i in order:
        ai, r = st.pts[i]
        x = st.w[i]
        if ai is None and abs(float(x)) < wthr:
            continue
        sg = 1 if x > 0 else -1
        bi = None
        if ai is None and r is not None:
            bi = next(j for j, (a, b) in enumerate(P.bands) if r >= a and (b is None or r <= b))
        # same contact iff the residual does not dip below E half-way (a single concave bump)
        if (act and ai is None and r is not None and act[-1][0] is None and act[-1][1] is not None
                and act[-1][3] == sg and act[-1][4] == bi
                and sg * st.psi(((last + r) / 2).mid()) > E * (1 - arb("1e-7"))):
            A = act[-1]
            tot = A[2] + x
            A[1] = ((A[1] * A[2] + r * x) / tot).mid()
            A[2] = tot.mid()
        else:
            act.append([ai, r, x, sg, bi])
        last = r
    if any(a[0] is not None for a in act) is False and P.target[0] == "atom":
        return None
    # Strict complementarity: a node is active iff its share of the noise term exceeds the slack
    # 1 - |A_j'w|/eps.  Saturated nodes (the lowest ones) have a share below the interior-point
    # tolerance, so below the first strictly active node a small slack is enough.  A wrong guess is
    # harmless: the result is accepted only if the two global bounds meet.
    info = [(k, g, float(abs(g) * eps / E), abs(1 - float(st.G(z) / (2 * eps)))) for k, z, g in zip(st.keys, st.zs, st.gam)]
    strict = [float(k) for k, g, sh, sl in info if sh > sl]
    if not strict:
        return None
    nodes = [(k, g) for k, g, sh, sl in info if sh > sl or (sl < 1e-3 and float(k) < min(strict))]
    if ray:   # merge clusters
        nodes.sort(key=lambda t: float(t[0]))
        m = []
        for k, g in nodes:
            if m and float((k - m[-1][0]) / k) < 1e-2 * 5 and float((m[-1][1] * g.conjugate()).real) > 0 and float((k - m[-1][0]) / k) < 0.02:
                a, b = abs(m[-1][1]), abs(g)
                m[-1] = (((m[-1][0] * a + k * b) / (a + b)).mid(), m[-1][1] + g)
            else:
                m.append((k, g))
        nodes = m
    if not nodes:
        return None
    n, p = len(nodes), len(act)
    ends = [x for a, b in P.bands for x in (a, b) if x is not None]
    moving = []
    for i, a in enumerate(act):
        if a[0] is None and a[1] is not None:
            lo, hi = P.bands[a[4]]
            at_end = any(float(abs(a[1] - e)) <= 1e-9 * (1 + abs(float(e))) for e in (lo, hi) if e is not None)
            if at_end:
                # keep at the end point if the residual pushes outwards
                e0 = lo if hi is None or abs(float(a[1] - lo)) < abs(float(a[1] - hi)) else hi
                a[1] = arb(e0).mid()
            else:
                moving.append(i)
    mvn = [j for j, (k, _) in enumerate(nodes) if ray and float(abs(k - om.w1) / k) > 1e-9 and float(abs(k - om.w2) / k) > 1e-9]
    c = st.c
    gam = [g for _, g in nodes]
    ks = [k for k, _ in nodes]
    if ray:
        ks = [arb(om.w1).mid() if float(abs(k - om.w1) / k) <= 1e-9 else arb(om.w2).mid() if float(abs(k - om.w2) / k) <= 1e-9 else k for k in ks]
    r = [a[1] for a in act]
    w = [a[2] for a in act]
    s = [a[3] for a in act]
    N = 2 + 2 * n + p + len(moving) + len(mvn)
    ig = lambda j: 2 + 2 * j
    iw = 2 + 2 * n
    ir = iw + p
    io = ir + len(moving)
    prev = None
    for it in range(steps):
        zs = [om.z(k) for k in ks]
        K1 = [[1 / (z - x) if x is not None else acb(0) for z in zs] for x in r]
        J = [[arb(0)] * N for _ in range(N)]
        R = [arb(0)] * N
        for i in range(p):
            val = P.F(r[i], act[i][0]) - c - s[i] * E
            J[i][0], J[i][1] = arb(-1), arb(-s[i])
            for j in range(n):
                k = K1[i][j]
                val -= (gam[j] * k).real
                J[i][ig(j)], J[i][ig(j) + 1] = -k.real, k.imag
            R[i] = val
        for a, i in enumerate(moving):
            f1, f2 = P.dF(r[i])
            d1, d2 = f1, f2
            row = J[p + a]
            for j in range(n):
                k2 = K1[i][j] ** 2
                k3 = k2 * K1[i][j]
                d1 -= (gam[j] * k2).real
                d2 -= 2 * (gam[j] * k3).real
                row[ig(j)], row[ig(j) + 1] = -k2.real, k2.imag
            J[i][ir + a] = d1
            row[ir + a] = d2
            R[p + a] = d1
        for a, j in enumerate(mvn):     # psi depends on omega_j: d/dw 1/(iw-r) = -i/(iw-r)^2
            for i in range(p):
                J[i][io + a] = -(gam[j] * acb(0, -1) * K1[i][j] ** 2).real
            for b, i in enumerate(moving):
                J[p + b][io + a] = -(gam[j] * 2 * K1[i][j] * acb(0, -1) * K1[i][j] ** 2).real
        q = p + len(moving)
        R[q] = sum(w, arb(0))
        R[q + 1] = sum((a * b for a, b in zip(s, w)), arb(0)) - 1
        for i in range(p):
            J[q][iw + i] = arb(1)
            J[q + 1][iw + i] = arb(s[i])
        q += 2
        for j in range(n):
            g = sum((w[i] * K1[i][j] for i in range(p)), acb(0)) / eps
            m = abs(gam[j])
            u = gam[j] / m
            R[q], R[q + 1] = g.real - u.real, -g.imag - u.imag
            for i in range(p):
                J[q][iw + i], J[q + 1][iw + i] = K1[i][j].real / eps, -K1[i][j].imag / eps
            for b, i in enumerate(moving):
                k2 = w[i] * K1[i][j] ** 2 / eps
                J[q][ir + b], J[q + 1][ir + b] = k2.real, -k2.imag
            J[q][ig(j)] = -(1 - u.real ** 2) / m
            J[q][ig(j) + 1] = J[q + 1][ig(j)] = u.real * u.imag / m
            J[q + 1][ig(j) + 1] = -(1 - u.imag ** 2) / m
            q += 2
        for a, j in enumerate(mvn):
            q0 = p + len(moving) + 2 + 2 * j
            g1 = sum((w[i] * K1[i][j] ** 2 for i in range(p)), acb(0)) * acb(0, -1) / eps
            g2 = sum((w[i] * K1[i][j] ** 3 for i in range(p)), acb(0)) * (-2) / eps
            J[q0][io + a], J[q0 + 1][io + a] = g1.real, -g1.imag
            m = abs(gam[j])
            u = gam[j] / m
            R[q] = (u * g1).real
            J[q][io + a] = (u * g2).real
            J[q][ig(j)] = ((1 - u.real ** 2) * g1.real + u.real * u.imag * g1.imag) / m
            J[q][ig(j) + 1] = (-u.real * u.imag * g1.real - (1 - u.imag ** 2) * g1.imag) / m
            for i in range(p):
                J[q][iw + i] = (u * K1[i][j] ** 2 * acb(0, -1)).real / eps
            for b, i in enumerate(moving):
                J[q][ir + b] = (u * 2 * w[i] * K1[i][j] ** 3 * acb(0, -1)).real / eps
            q += 1
        assert q == N
        try:
            dx = arb_mat(J).mid().solve(arb_mat(N, 1, R).mid()).entries()
        except (ZeroDivisionError, ValueError):
            return "singular"
        if any(not d.is_finite() for d in dx):
            return "singular"
        dx = [d.mid() for d in dx]
        c = (c - dx[0]).mid()
        E = (E - dx[1]).mid()
        gam = [acb((g.real - dx[ig(j)]).mid(), (g.imag - dx[ig(j) + 1]).mid()) for j, g in enumerate(gam)]
        w = [(x - dx[iw + i]).mid() for i, x in enumerate(w)]
        for b, i in enumerate(moving):
            r[i] = (r[i] - dx[ir + b]).mid()
        for a, j in enumerate(mvn):
            ks[j] = (ks[j] - dx[io + a]).mid()
        rel = max([float(abs(dx[1] / E))] + [float(abs(dx[iw + i])) for i in range(p)]
                  + [float(abs(dx[ig(j)]) / abs(gam[j])) + float(abs(dx[ig(j) + 1]) / abs(gam[j])) for j in range(n)])
        if not math.isfinite(rel) or not (E > 0):
            return None
        if rel < 10.0 ** (-min(ctx.dps * 0.45, 200)):
            break
        prev = rel
    else:
        return None
    if any((x > 0) != (sg > 0) for x, sg in zip(w, s)):
        return None
    for i in moving:
        lo, hi = P.bands[act[i][4]]
        if r[i] < lo or (hi is not None and r[i] > hi):
            return None
    return _State(P, eps, ks, c, gam, [(a[0], x) for a, x in zip(act, r)], w), E


def working_dps(eps, tol):
    return int(80 + 2.6 * -math.log10(float(tol)) + 5.0 * float(-(arb(eps).log() / arb(10).log())))


def solve_ambiguity(P: Problem, eps, tol=1e-15, keys=None, n0=None, max_rounds=20, verbose=False,
                    geom=1.12, iptol=1e-13) -> Result:
    old = ctx.dps
    ctx.dps = max(old, working_dps(eps, tol))
    try:
        return _solve(P, arb(eps).mid() if arb(eps).rad() == 0 or not isinstance(eps, str) else arb(eps), tol, keys, n0, max_rounds, verbose, geom, iptol)
    finally:
        ctx.dps = old


def _solve(P, eps, tol, keys, n0, max_rounds, verbose, geom, iptol):
    om = P.omega
    if keys is None:
        if om.kind == "matsubara":
            keys = list(range(om.N if om.N is not None else 10))
        elif om.kind == "list":
            keys = list(range(len(om.nodes)))
        else:
            l1, l2 = math.log(float(om.w1)), math.log(float(om.w2))
            m = 12
            keys = [arb(l1 + (l2 - l1) * i / (m - 1)).exp().mid() for i in range(m)]
            keys[0], keys[-1] = arb(om.w1).mid(), arb(om.w2).mid()
    wmax = max(float(abs(om.z(k)).mid()) for k in keys)
    n0 = n0 or max(24, 3 * len(keys))
    scale = min(float(abs(om.z(k)).mid()) for k in keys) / 2
    if P.target[0] == "lorentz":
        scale = min(scale, float(P.target[2]) / 2)
    base = [_band_grid(b, n0, wmax, scale) for b in P.bands]
    pts = [(i, arb(r).mid()) for i, r in enumerate(P.atoms)] + [(None, r) for g in base for r in g]
    bup, blo = None, None
    polished = False
    block = 0
    while block < len(keys) and om.kind != "ray" and keys[block] == block:
        block += 1
    g1 = 1.0
    for rnd in range(1, max_rounds + 1):
        zs = [om.z(k) for k in keys]
        rows = []
        for ai, r in pts:
            row = [arb(1)]
            for z in zs:
                u = 1 / (z - r) if r is not None else acb(0)
                row += [u.real.mid(), (-u.imag).mid()]
            rows.append(row)
        F = [P.F(r, ai).mid() for ai, r in pts]
        while True:
            A = arb_mat(rows).mid()
            sol = solve(A, F, [([1 + 2 * j, 2 + 2 * j], eps) for j in range(len(zs))], reltol=arb(iptol if g1 < 0.02 else max(iptol, 1e-8)))
            # guard against silent loss of dual feasibility (insufficient working precision)
            At = (A.transpose() * arb_mat(len(pts), 1, sol.w)).mid().entries()
            bad = max([abs(At[0]) / eps] + [(At[1 + 2 * j] ** 2 + At[2 + 2 * j] ** 2).sqrt() / eps - 1 for j in range(len(zs))], key=float)
            if float(bad) < 1e-15:
                break
            if ctx.dps > 6000:
                raise ArithmeticError("dual feasibility lost")
            ctx.dps = int(1.5 * ctx.dps)
            zs = [om.z(k) for k in keys]
            rows = []
            for ai, r in pts:
                row = [arb(1)]
                for z in zs:
                    u = 1 / (z - r) if r is not None else acb(0)
                    row += [u.real.mid(), (-u.imag).mid()]
                rows.append(row)
        gam = [acb(sol.v[1 + 2 * j], sol.v[2 + 2 * j]) for j in range(len(zs))]
        st = _State(P, eps, list(keys), sol.v[0], gam, list(pts), sol.w)
        cands = [(st, sol.E)]

        def evaluate(st, E, t):
            nonlocal bup, blo
            fine = [_densify(g) for g in _regrid(P, base, st)]
            sup, newp = _scan_residual(st, E, arb(t), fine)
            viol, newk = _scan_nodes(st, arb(t), geom)
            l1 = sum((abs(g) for g in st.gam), arb(0))
            up = (2 * (sup + eps * l1)).mid()
            Lv = 2 * sum((P.F(r, ai) * x for (ai, r), x in zip(st.pts, st.w)), arb(0))
            tv = sum((abs(x) for x in st.w), arb(0)).mid()
            lo = (Lv / _top(arb(1), viol, tv)).mid()
            if bup is None or up < bup[0]:
                bup = (up, st)
            if blo is None or lo > blo[0]:
                blo = (lo, st)
            return newp, newk, viol

        newp, newk, viol = evaluate(st, sol.E, tol / 100 if tol > 1e-13 else min(1e-13, iptol))
        g1 = float((bup[0] - blo[0]) / bup[0])
        done = g1 < tol
        if rnd >= 2 and g1 < 0.2:          # always try to polish: certificates need the exact structure
            for wt in (1e-7, 1e-9, 1e-5):
                pol = _polish(st, sol.E, wthr=wt)
                if pol is not None:
                    p2, k2, v2 = evaluate(pol[0], pol[1], tol / 100)
                    if float((bup[0] - blo[0]) / bup[0]) < tol:
                        polished = done = True
                    else:
                        newp = newp + p2 + [q for q in pol[0].pts if q[0] is None]
                        newk = newk + [k for k in k2 if k not in newk]
                    break
        if verbose:
            print(f"  round {rnd}: pts {len(pts)} nodes {len(keys)} ip-it {sol.iterations} grid {(2*sol.value).str(12, radius=False)} "
                  f"lo {blo[0].str(12, radius=False)} up {bup[0].str(12, radius=False)} viol {viol.str(4, radius=False)} "
                  f"+pts {len(newp)} +nodes {len(newk)} polished {polished}", flush=True)
        if done:
            break
        # prune points far from contact, then exchange
        E = sol.E
        keep = [q for q, x in zip(pts, sol.w) if q[0] is not None or q[1] is None or float(abs(x)) > 1e-8
                or abs(st.psi(q[1])) > E * arb("0.6")]
        seen = {str(q[1]) for q in keep if q[0] is None}
        pts = keep + [q for q in newp if str(q[1]) not in seen]
        if om.kind == "ray":
            act = [k for k, g in zip(keys, gam) if float(abs(g) * eps / E) > 1e-8]
            keys = sorted(act + [k for k in newk], key=float) or keys       # no active node: the data are useless, Delta = 1
            ks = [keys[0]]
            for k in keys[1:]:
                if float((k - ks[-1]) / k) > min(1e-13, tol):
                    ks.append(k)
            keys = ks
        else:
            if om.kind == "matsubara" and om.N is None and rnd <= 6:
                # drop clearly slack nodes, never inside the initial contiguous (saturated) block
                keys = [k for k, z, g in zip(keys, zs, gam)
                        if k < block or float(st.G(z) / (2 * eps)) > 0.97 or float(abs(g) * eps / E) > 1e-9]
            keys = sorted(set(keys) | set(newk))
        if not newp and not newk:
            break
    up, s1 = bup
    lo, s2 = blo
    return Result(value=((up + lo) / 2).mid(), upper=up, lower=lo, c=s1.c, keys=s1.keys, gamma=s1.gam,
                  measure=[(ai, r, 2 * x) for (ai, r), x in zip(s2.pts, s2.w)], rounds=rnd, polished=polished)


def _regrid(P, base, st):
    out = []
    for bi, (a, b) in enumerate(P.bands):
        g = [r for r in base[bi] if r is not None]
        g += [r for ai, r in st.pts if ai is None and r is not None and r >= a and (b is None or r <= b)]
        g = sorted(g, key=float)
        h = [g[0]]
        for r in g[1:]:
            if float((r - h[-1]) / (abs(r) + 1)) > 1e-7:
                h.append(r)
        if b is not None and not (h[-1] == arb(b).mid()):
            h[-1] = arb(b).mid()
        out.append(h)
    return out


def _densify(g, m=4):
    out = []
    for x, y in zip(g[:-1], g[1:]):
        out += [(x + (y - x) * i / m).mid() for i in range(m)]
    return out + [g[-1]]


# ---------------------------------------------------------------- rigorous certificates
def certify_upper(P: Problem, eps, res: Result, slack="1e-14"):
    """Rigorous upper bound on Delta from the affine rule (weak direction of Lemma 0.1)."""
    eps, om = arb(eps), P.omega
    zs = [om.z(k) for k in res.keys]
    l1 = sum((abs(g) for g in res.gamma), arb(0))
    T = ((res.upper / 2 - eps * l1) * (1 + arb(slack))).mid()
    G, Z = list(res.gamma), list(zs)
    if P.target[0] == "lorentz":         # F(r) = Re[(i/pi)/(z*-r)], z* = E0 + i eta
        G.append(-acb(0, 1) / arb.pi())
        Z.append(acb(P.target[1], P.target[2]))
    f = PoleSum(res.c, G, Z)             # rule - F on the bands
    for i, r in enumerate(P.atoms):
        if not (abs(f(r).real - (1 if P.target == ("atom", i) else 0)) <= T):
            return None
    for a, b in P.bands:
        if b is not None:
            ok = sup_leq(f, a, b, T, "re")
        else:                            # y=1/r: 1/(z-r) = 1/z + (-1/z^2)/(1/z - y)
            C = acb(res.c) + sum((g / z for g, z in zip(G, Z)), acb(0))
            # 1/(z-1/y) = y/(zy-1);  1/z - (1/z^2)/(1/z-y) = [ (1/z-y) - 1/z ]/(z(1/z-y)) = -y/(1-zy) = y/(zy-1)
            f2 = PoleSum(C, [-g / (z * z) for g, z in zip(G, Z)], [1 / z for z in Z])
            ok = sup_leq(f2, arb(0), 1 / arb(a), T, "re")
        if not ok:
            return None
    return 2 * (T + eps * l1)


def certify_lower(P: Problem, eps, res: Result, slack="1e-14", kcont=10 ** 6):
    """Rigorous lower bound on Delta: the measure, corrected to zero mass and rescaled."""
    eps, om = arb(eps), P.omega
    big = (arb(10) ** max(20, ctx.dps // 3) / eps).mid()      # stands for r = infinity
    # any measure is admissible here, so points at |r| < 1e-40 may be snapped to 0 (1/r^2 appears below)
    pts = [[ai, (big if r is None else arb(0) if float(abs(arb(r))) < 1e-40 else arb(r).mid()), arb(x).mid()]
           for ai, r, x in res.measure]
    s = sum((p[2] for p in pts), arb(0))
    i0 = max(range(len(pts)), key=lambda i: float(abs(pts[i][2])))
    pts[i0][2] = pts[i0][2] - s          # exact zero mass is contained in the ball
    L = sum((P.F(r, ai) * x for ai, r, x in pts), arb(0))
    tv = sum((abs(p[2]) for p in pts), arb(0))
    viol = (L / res.lower).mid()
    T = (2 * eps * (viol if viol > 1 else arb(1)) * (1 + arb(slack))).mid()
    f = PoleSum(0, [acb(0, 1) * p[2] for p in pts], [acb(0, -p[1]) for p in pts])   # G(iw)
    if om.kind == "matsubara":
        o_, s_ = arb.pi() / om.beta, 2 * arb.pi() / om.beta
        if om.N is not None:
            ok = sup_leq(f, None, None, T, "abs", lattice=(o_, s_, 0, om.N - 1))
        else:
            ok = sup_leq(f, None, None, T, "abs", lattice=(o_, s_, 0, kcont)) and _tail_leq(pts, 1 / (o_ + s_ * kcont), T)
    elif om.kind == "ray":
        ok = sup_leq(f, om.w1, om.w2, T, "abs")
    else:
        ok = all(abs(sum((p[2] / (acb(z) - p[1]) for p in pts), acb(0))) <= T for z in om.nodes)
    if not ok:
        return None
    return L / arb(1).max((tv / 2).abs_upper()).max((T / (2 * eps)).abs_upper())


def _tail_leq(pts, xK, T):
    """|G(i/x)| <= T for x in [0,xK], x = 1/w:  w_r x/(i - r x) = -w_r/r + (i w_r/r^2)/(i/r - x) (r != 0),
    and w_0 x/i for r = 0."""
    I = acb(0, 1)
    C, g, zt, lin = acb(0), [], [], acb(0)
    for _, r, w in pts:
        if r == 0:
            lin += w / I
        else:
            C -= w / r
            g.append(I * w / (r * r))
            zt.append(I / r)
    return sup_leq(PoleSum(C, g, zt, lin), arb(0), arb(xK).abs_upper(), T, "abs")
