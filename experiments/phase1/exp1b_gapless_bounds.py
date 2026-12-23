"""Explicit two-sided bounds for the smeared density with S = R (candidate theorem for regime B3), z* = E0 + i eta.
B_N(z) = prod_{k<N} (z - i w_k)/(z + i w_k),  D = pi eta Delta_eps.

upper (rule with poles i w_0..i w_{N-1}):  phi(r) = B_N(z*) / (B_N(r)(z*-r)),  |phi| <= |B_N(z*)|/eta on R:
    D <= 2|B_N(z*)| + 2 eps eta sum_k |B_N(z*)| / (|B_N'(i w_k)| |z* - i w_k|)
lower (F = e^{i phase} 2s B_N O /(z+is)^2, s = |z*|, O outer with |O(iw)| <= exp(-lam/2) for w >= w_N):
    D >= 2 s eta |B_N(z*)| |O(z*)| / |z* + i s|^2,  lam = 2 log( s / (eps (w_N+s)^2) )
Compared with the certified enclosures for S = [-W,W] (Delta_W <= Delta_R; the upper bound holds for every W).  [NUM check]
"""
import glob
import json
import pathlib

import mpmath as mp

mp.mp.dps = 50
OUT = pathlib.Path(__file__).resolve().parents[2] / "results" / "phase1"


def bounds(beta, eta, E0, eps):
    zs, w = mp.mpc(E0, eta), lambda k: (2 * k + 1) * mp.pi / beta
    s = abs(zs)
    up, lo, B, nu, nl = mp.inf, mp.mpf(0), mp.mpf(1), 0, 0
    for N in range(0, 60):
        if N:
            B *= abs((zs - 1j * w(N - 1)) / (zs + 1j * w(N - 1)))
        tot = mp.mpf(0)
        for k in range(N):
            d = 1 / (2 * w(k))
            for j in range(N):
                if j != k:
                    d *= abs(mp.mpf(k - j)) / (k + j + 1)
            tot += B / (d * abs(zs - 1j * w(k)))
        u = 2 * B + 2 * eps * eta * tot
        lam = max(mp.mpf(0), 2 * mp.log(s / (eps * (w(N) + s) ** 2)))
        # harmonic measure of {|x| > w_N} at z*, on iR it is 1 - (2/pi) atan(w_N/w)
        h = 1 - (mp.atan((w(N) - E0) / eta) + mp.atan((w(N) + E0) / eta)) / mp.pi
        v = 2 * s * eta * B * mp.exp(-lam * h) / abs(zs + 1j * s) ** 2
        if u < up:
            up, nu = u, N
        if v > lo:
            lo, nl = v, N
    return float(lo), float(up), nl, nu


if __name__ == "__main__":
    rec = []
    for f in sorted(glob.glob(str(OUT / "1b_smeared" / "*W100_*.json"))):
        r = json.load(open(f))
        lo, up, nl, nu = bounds(mp.mpf(r["beta"]), mp.mpf(r["eta"]), mp.mpf(r["E0"]), mp.mpf(10) ** -r["eps_exponent"])
        D = r["delta_normalised"]
        rec.append(dict(beta=r["beta"], eta=r["eta"], E0=r["E0"], e=r["eps_exponent"], lower=lo, value=D, upper=up,
                        N_lower=nl, N_upper=nu, ratio_low=D / lo, ratio_up=up / D))
        print("b=%g eta=%g E0=%g e=%2d  lower %.3e  D %.3e  upper %.3e | D/lower %.2f upper/D %.2f  N %d %d" % (
            r["beta"], r["eta"], r["E0"], r["eps_exponent"], lo, D, up, D / lo, up / D, nl, nu))
    (OUT / "exp1b_gapless_bounds.json").write_text(json.dumps(rec, indent=1))
