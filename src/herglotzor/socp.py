"""Arbitrary-precision primal-dual interior-point solver for the affine-rule problem.

    minimise_{v,E}   E + sum_g e_g |v_g|_2
    subject to       |F_i - (A v)_i| <= E      (i = 1..M)

``v`` splits into free entries (weight 0, e.g. the additive constant c) and groups v_g of size
1 or 2 (size 2 = one complex coefficient).  The conic dual is

    maximise  sum_i w_i F_i,   w = z+ - z-,  sum(z+ + z-) = 1,
    A_free^T w = 0,   |A_g^T w|_2 <= e_g,

so 2 w is a signed measure on the grid with total variation <= 2 whose noise-free readings differ
by at most 2 e_g: a feasible point of the *primal* ambiguity problem.  The optimal value is
therefore Delta/2 for the problem restricted to the grid.

Mehrotra predictor-corrector with Nesterov-Todd scaling.  Both iterates start strictly feasible,
and high precision keeps them feasible, so the duality gap is s'z at every step.
"""
from __future__ import annotations

from dataclasses import dataclass

from flint import arb, arb_mat, ctx


@dataclass
class Solution:
    value: arb          # (primal+dual)/2 on the grid
    gap: arb            # duality gap on the grid (absolute)
    v: list             # rule coefficients (length q)
    E: arb
    w: list             # signed weights on the grid, TV <= 1
    iterations: int


def _soc_nt(s, z):
    """Return (beta, wbar) of the NT scaling W = beta * [[w0, w1'], [w1, I + w1 w1'/(1+w0)]]."""
    sj = (s[0] * s[0] - sum((x * x for x in s[1:]), arb(0))).mid().sqrt()
    zj = (z[0] * z[0] - sum((x * x for x in z[1:]), arb(0))).mid().sqrt()
    sb = [x / sj for x in s]
    zb = [x / zj for x in z]
    gam = ((1 + sum((a * b for a, b in zip(sb, zb)), arb(0))) / 2).mid().sqrt()
    w = [((sb[0] + zb[0]) / (2 * gam)).mid()] + [((a - b) / (2 * gam)).mid() for a, b in zip(sb[1:], zb[1:])]
    return (sj / zj).mid().sqrt().mid(), w


def _apply_W(beta, w, x, inv=False):
    sg = -1 if inv else 1
    w1x = sum((a * b for a, b in zip(w[1:], x[1:])), arb(0))
    y0 = w[0] * x[0] + sg * w1x
    f = sg * x[0] + w1x / (1 + w[0])
    y = [y0] + [xi + f * wi for xi, wi in zip(x[1:], w[1:])]
    return [(yi / beta).mid() if inv else (yi * beta).mid() for yi in y]


def _soc_prod(u, v):
    return [sum((a * b for a, b in zip(u, v)), arb(0)).mid()] + [
        (u[0] * b + v[0] * a).mid() for a, b in zip(u[1:], v[1:])]


def _soc_div(lam, d):
    """Solve lam o x = d."""
    det = lam[0] * lam[0] - sum((x * x for x in lam[1:]), arb(0))
    l1d = sum((a * b for a, b in zip(lam[1:], d[1:])), arb(0))
    x0 = (lam[0] * d[0] - l1d) / det
    return [x0.mid()] + [((di - li * x0) / lam[0]).mid() for li, di in zip(lam[1:], d[1:])]


def _soc_step(x, dx):
    """Largest t with x + t dx in the cone (None if unbounded)."""
    a = (dx[0] * dx[0] - sum((q * q for q in dx[1:]), arb(0))).mid()
    b = (x[0] * dx[0] - sum((p * q for p, q in zip(x[1:], dx[1:])), arb(0))).mid()
    c = (x[0] * x[0] - sum((q * q for q in x[1:]), arb(0))).mid()
    cand = []
    if a == 0:
        if b < 0:
            cand.append((-c / (2 * b)).mid())
    else:
        disc = (b * b - a * c).mid()
        if disc >= 0:
            r = disc.sqrt()
            q = -(b + (r if b >= 0 else -r))
            for t in ((q / a).mid(), (c / q).mid() if q != 0 else arb(-1)):
                if t > 0:
                    cand.append(t)
    if dx[0] < 0:
        cand.append((-x[0] / dx[0]).mid())
    return min(cand, key=lambda t: float(t.log())) if cand else None


def solve(A: arb_mat, F: list, groups: list, reltol=None, maxit=400, verbose=False) -> Solution:
    """groups: list of (list_of_column_indices, weight e_g>0). Columns in no group are free."""
    M, q = A.nrows(), A.ncols()
    G = len(groups)
    one, zero = arb(1), arb(0)
    if reltol is None:
        reltol = arb(10) ** (-30)
    reltol = arb(reltol)
    AT = A.transpose()
    A_rows = A.entries()
    Fm = arb_mat(M, 1, F)
    ordF = max(abs(float(f)) for f in F)
    v = [zero] * q
    E = arb(ordF) + 1
    zp = [one / (2 * M)] * M
    zm = [one / (2 * M)] * M
    mu0 = E / (2 * M)
    t = [(mu0 / e).mid() for _, e in groups]
    zs = [[arb(e).mid()] + [zero] * len(ix) for ix, e in groups]
    nu = 2 * M + G  # barrier degree (with e = (1,0,..) and s'z normalisation)
    it = 0
    value = gap = None
    for it in range(1, maxit + 1):
        Av = (A * arb_mat(q, 1, v)).mid().entries()
        res = [(f - a).mid() for f, a in zip(F, Av)]
        sp = [(E - r).mid() for r in res]
        sm = [(E + r).mid() for r in res]
        ss = [[t[g]] + [v[i] for i in groups[g][0]] for g in range(G)]
        gap = sum((a * b for a, b in zip(sp, zp)), zero) + sum((a * b for a, b in zip(sm, zm)), zero)
        gap = (gap + sum((a * b for x, y in zip(ss, zs) for a, b in zip(x, y)), zero)).mid()
        pobj = (E + sum((e * tt for (_, e), tt in zip(groups, t)), zero)).mid()
        value = (pobj - gap / 2).mid()
        if verbose:
            print(it, value.str(12, radius=False), gap.str(3, radius=False))
        if gap <= reltol * abs(pobj):
            break
        mu = (gap / nu).mid()
        # scalings
        d_p = [(z / s).mid() for z, s in zip(zp, sp)]
        d_m = [(z / s).mid() for z, s in zip(zm, sm)]
        nt = [_soc_nt(s, z) for s, z in zip(ss, zs)]
        lam = [_apply_W(b, w, z) for (b, w), z in zip(nt, zs)]
        # reduced normal matrix in (v, E)
        dsum = [a + b for a, b in zip(d_p, d_m)]
        ddif = [(a - b).mid() for a, b in zip(d_p, d_m)]
        DA = arb_mat(M, q, [A_rows[i * q + j] * dsum[i] for i in range(M) for j in range(q)]).mid()
        H11 = (AT * DA).mid()
        h12 = (AT * arb_mat(M, 1, ddif)).mid().entries()
        h22 = sum(dsum, zero).mid()
        H = arb_mat(q + 1, q + 1)
        ent = H11.entries()
        rows = [[ent[i * q + j] for j in range(q)] + [h12[i]] for i in range(q)]
        rows.append(list(h12) + [h22])
        W2 = []
        for g, (ix, e) in enumerate(groups):
            b, w = nt[g]
            # W^{-2} = (2 (Jw)(Jw)' - J)/beta^2
            jw = [w[0]] + [-x for x in w[1:]]
            ib2 = 1 / (b * b)
            k = len(jw)
            m = [[((2 * jw[i] * jw[j] - ((1 if i == 0 else -1) if i == j else 0)) * ib2).mid() for j in range(k)] for i in range(k)]
            W2.append(m)
            for i in range(1, k):
                for j in range(1, k):
                    rows[ix[i - 1]][ix[j - 1]] = (rows[ix[i - 1]][ix[j - 1]] + m[i][j] - m[i][0] * m[0][j] / m[0][0]).mid()
        H = arb_mat(rows)

        # dual residuals (zero in exact arithmetic); feeding them back stops round-off drift
        rxv = (AT * arb_mat(M, 1, [(a - b_).mid() for a, b_ in zip(zp, zm)])).mid().entries()
        for g, (ix, _) in enumerate(groups):
            for i, col in enumerate(ix):
                rxv[col] = (rxv[col] + zs[g][i + 1]).mid()
        rxE = (sum(zp, zero) + sum(zm, zero) - 1).mid()
        rxt = [(zs[g][0] - e).mid() for g, (_, e) in enumerate(groups)]

        def newton(qp, qm, qs):
            """Solve with complementarity targets: ds + D^{-1} dz = q (LP) ; W^{-1}ds + W dz = q (SOC)."""
            # LP: dz = d (q - P dx)
            up = [d * x for d, x in zip(d_p, qp)]
            um = [d * x for d, x in zip(d_m, qm)]
            r1 = (AT * arb_mat(M, 1, [(a - b).mid() for a, b in zip(up, um)])).mid().entries()
            r1 = [(a + b_).mid() for a, b_ in zip(r1, rxv)]
            r2 = (sum(up, zero) + sum(um, zero) + rxE).mid()
            rt = []
            ys = []
            for g, (ix, e) in enumerate(groups):
                b, w = nt[g]
                y = _apply_W(b, w, qs[g], inv=True)  # W^{-2} W q
                ys.append(y)
                m = W2[g]
                y0 = (y[0] + rxt[g]).mid()
                rt.append(y0)
                for i in range(1, len(y)):
                    r1[ix[i - 1]] = (r1[ix[i - 1]] + y[i] - m[i][0] * y0 / m[0][0]).mid()
            sol = H.solve(arb_mat(q + 1, 1, list(r1) + [r2]), algorithm="approx").mid().entries()
            dv, dE = sol[:q], sol[q]
            Adv = (A * arb_mat(q, 1, dv)).mid().entries()
            dsp = [(dE + a).mid() for a in Adv]
            dsm = [(dE - a).mid() for a in Adv]
            dzp = [(d * (x - s)).mid() for d, x, s in zip(d_p, qp, dsp)]
            dzm = [(d * (x - s)).mid() for d, x, s in zip(d_m, qm, dsm)]
            dt, dss, dzs = [], [], []
            for g, (ix, e) in enumerate(groups):
                m = W2[g]
                dvg = [dv[i] for i in ix]
                dtg = ((rt[g] - sum((m[0][i + 1] * x for i, x in enumerate(dvg)), zero)) / m[0][0]).mid()
                ds = [dtg] + dvg
                dz = [(ys[g][i] - sum((m[i][j] * ds[j] for j in range(len(ds))), zero)).mid() for i in range(len(ds))]
                dt.append(dtg)
                dss.append(ds)
                dzs.append(dz)
            return dv, dE, dt, dsp, dsm, dss, dzp, dzm, dzs

        def maxstep(d):
            _, _, _, dsp, dsm, dss, dzp, dzm, dzs = d
            best = None
            for xs, dxs in ((sp, dsp), (sm, dsm), (zp, dzp), (zm, dzm)):
                for x, dx in zip(xs, dxs):
                    if dx < 0:
                        r = (-x / dx).mid()
                        if best is None or r < best:
                            best = r
            for xs, dxs in ((ss, dss), (zs, dzs)):
                for x, dx in zip(xs, dxs):
                    r = _soc_step(x, dx)
                    if r is not None and (best is None or r < best):
                        best = r
            return best

        # predictor
        qp = [-s for s in sp]
        qm = [-s for s in sm]
        qs = [[-x for x in l] for l in lam]
        aff = newton(qp, qm, qs)
        a = maxstep(aff)
        a = one if (a is None or a > 1) else a
        sig = ((1 - a) ** 3).mid()
        _, _, _, dsp, dsm, dss, dzp, dzm, dzs = aff
        smu = (sig * mu).mid()
        qp = [((smu - ds * dz) / z - s).mid() for s, z, ds, dz in zip(sp, zp, dsp, dzp)]
        qm = [((smu - ds * dz) / z - s).mid() for s, z, ds, dz in zip(sm, zm, dsm, dzm)]
        qs = []
        for g in range(G):
            b, w = nt[g]
            c = _soc_prod(_apply_W(b, w, dss[g], inv=True), _apply_W(b, w, dzs[g]))
            rhs = [-x - y for x, y in zip(_soc_prod(lam[g], lam[g]), c)]
            rhs[0] = rhs[0] + smu
            qs.append(_soc_div(lam[g], rhs))
        step = newton(qp, qm, qs)
        a = maxstep(step)
        a = one if a is None else (a * arb("0.995") if a * arb("0.995") < 1 else one)
        a = a.mid()
        dv, dE, dt, _, _, _, dzp, dzm, dzs = step
        v = [(x + a * d).mid() for x, d in zip(v, dv)]
        E = (E + a * dE).mid()
        t = [(x + a * d).mid() for x, d in zip(t, dt)]
        zp = [(x + a * d).mid() for x, d in zip(zp, dzp)]
        zm = [(x + a * d).mid() for x, d in zip(zm, dzm)]
        zs = [[(x + a * d).mid() for x, d in zip(p, dp)] for p, dp in zip(zs, dzs)]
    return Solution(value=value, gap=gap, v=v, E=E, w=[(a - b).mid() for a, b in zip(zp, zm)], iterations=it)
