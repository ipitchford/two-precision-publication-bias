#!/usr/bin/env python3
"""Checks for the results added in revision (asymmetric two-sided counterexample,
sub-Gaussian threshold, band-test power and the per-study chi-square cost of a third
design). Symbolic identities use SymPy; the numerical parts use mpmath at 40 digits
with explicit tolerances. Every check raises ArithmeticError on failure, so the script
also fails under python -O."""
import sympy as sp
import mpmath as mp

mp.mp.dps = 40


def require(ok, msg):
    if not ok:
        raise ArithmeticError("FAILED: " + msg)
    print("PASS ", msg)


# ---------------------------------------------------------------- symbolic part
h, g, d, phi = sp.symbols("h g d phi", real=True)
# asymmetric rule: w = (1+|h|)/(8(1+d h)); latent density factor (1+d h)
w_pos = (1 + h) / (8 * (1 + d * h))           # z > 0, h = H(K z) in (0,1)
w_neg = (1 + g) / (8 * (1 - d * g))           # z < 0, h = -g, g in (0,1)
require(sp.simplify(w_pos * phi * (1 + d * h) - phi * (1 + h) / 8) == 0,
        "z>0: published subdensity phi(1+|h|)/8 does not depend on d")
require(sp.simplify(w_neg * phi * (1 - d * g) - phi * (1 + g) / 8) == 0,
        "z<0: published subdensity phi(1+|h|)/8 does not depend on d")
require(sp.simplify(sp.diff(w_pos, h) - (1 - d) / (8 * (1 + d * h) ** 2)) == 0,
        "z>0: dw/dh = (1-d)/(8(1+dh)^2) > 0 for |d|<1")
require(sp.simplify(sp.diff(w_neg, g) - (1 + d) / (8 * (1 - d * g) ** 2)) == 0,
        "z<0: dw/d|h| = (1+d)/(8(1-d|h|)^2) > 0 for |d|<1")
wp, wm = w_pos.subs(h, 1), w_neg.subs(g, 1)
require(sp.simplify(wp / wm - (1 - d) / (1 + d)) == 0, "tail ratio w+/w- = (1-d)/(1+d)")
# bounds over |d|<=1/2, |h|<=1: numerator in [1,2], denominator in [4,12]
lo = min(sp.Rational(1, 8) * (1 + a) / (1 + dd * s * a) for a in (0, 1) for dd in (-sp.Rational(1, 2), sp.Rational(1, 2)) for s in (-1, 1))
hi = max(sp.Rational(1, 8) * (1 + a) / (1 + dd * s * a) for a in (0, 1) for dd in (-sp.Rational(1, 2), sp.Rational(1, 2)) for s in (-1, 1))
require(lo == sp.Rational(1, 8) and hi == sp.Rational(1, 2), "rule takes values in [1/8, 1/2]: (1+x)/(8(1+|d|x)) increases in x, so the minimum 1/8 is at z=0")
require(sp.simplify((wp / wm).subs(d, sp.Rational(1, 2)) - sp.Rational(1, 3)) == 0
        and sp.simplify((wp / wm).subs(d, -sp.Rational(1, 2)) - 3) == 0, "tail ratio ranges over [1/3, 3]")

# ---------------------------------------------------------------- numerical part
s, t, v = 1, 2, 4
k = mp.sqrt(mp.mpf(v) ** 2 / (s * t) ** 2 - 1) / mp.sqrt(v)     # 1 + k^2 v = v^2/(s t)^2
Kstar = lambda a: k * v * a / mp.sqrt((1 + v * a * a) * (1 + v * a * a + k * k * v))
require(abs(Kstar(1) ** 2 - mp.mpf(3) / 10) < mp.mpf(10) ** -35 and abs(Kstar(mp.mpf(1) / 2) ** 2 - mp.mpf(3) / 10) < mp.mpf(10) ** -35,
        "K(1)^2 = K(1/2)^2 = 3/10 at s=1, t=2, v=4")
K = mp.sqrt(mp.mpf(3) / 10)
H = lambda x: mp.erf(x / mp.sqrt(2))
npdf = lambda x, var: mp.exp(-x * x / (2 * var)) / mp.sqrt(2 * mp.pi * var)


def unselected(z, a, dd):
    f = lambda th: npdf(th, v) * (1 + dd * H(k * th)) * npdf(z - a * th, 1)
    return mp.quad(f, [-mp.inf, -5, 0, 5, mp.inf])


def w_asym(z, dd):
    hh = H(K * z)
    return (1 + abs(hh)) / (8 * (1 + dd * hh))


worst = 0
for a in (mp.mpf(1), mp.mpf(1) / 2):
    for z in (-6, -2.5, -0.3, 0, 0.7, 3.1, 7):
        z = mp.mpf(z)
        vals = [w_asym(z, dd) * unselected(z, a, dd) for dd in (-mp.mpf(1) / 2, 0, mp.mpf(1) / 2)]
        worst = max(worst, max(abs(x - vals[1]) for x in vals))
require(worst < mp.mpf(10) ** -30, f"published subdensities agree for d=-1/2,0,1/2 at 14 (a,z) points (max diff {mp.nstr(worst, 3)})")
for a in (mp.mpf(1), mp.mpf(1) / 2):
    sig = mp.sqrt(1 + v * a * a)
    closed = mp.mpf(1) / 8 + mp.atan(K * sig) / (4 * mp.pi)
    numer = mp.quad(lambda z: npdf(z, 1 + v * a * a) * (1 + abs(H(K * z))) / 8, [-mp.inf, 0, mp.inf])
    require(abs(closed - numer) < mp.mpf(10) ** -30, f"publication rate at a={a}: {mp.nstr(closed, 12)} (closed form 1/8+atan(K sigma_a)/(4 pi))")
m_end = mp.sqrt(mp.mpf(3) / (2 * mp.pi))
require(abs(m_end - mp.mpf("0.690988298942670788")) < mp.mpf(10) ** -15, f"endpoint means +-{mp.nstr(m_end, 6)}")

# sub-Gaussian proxy: mgf of f_d is exp(l^2 v/2)[1 + d H(c l)], c = k v / sqrt(1+k^2 v)
c = k * v / mp.sqrt(1 + k * k * v)
for dd in (mp.mpf(1) / 2, mp.mpf(1) / 10):
    for lam in (-3, -0.7, 0.4, 2.5):
        lam = mp.mpf(lam)
        direct = mp.quad(lambda th: mp.exp(lam * th) * npdf(th, v) * (1 + dd * H(k * th)), [-mp.inf, 0, mp.inf])
        closed = mp.exp(lam * lam * v / 2) * (1 + dd * H(c * lam))
        if abs(direct / closed - 1) > mp.mpf(10) ** -25:
            raise ArithmeticError("mgf formula failed")
print("PASS  mgf E exp(l Theta) = exp(l^2 v/2)[1 + d H(c l)] at 8 points")
C0 = 1 / mp.sqrt(3 * mp.pi)
Dfun = lambda x: H(x) - mp.sqrt(2 / mp.pi) * x
ratio = max(abs(Dfun(mp.mpf(x) / 100)) / (mp.mpf(x) / 100) ** 2 for x in range(1, 3001))
require(ratio <= C0, f"|H(x)-H'(0)x| <= x^2/sqrt(3 pi) on (0,30] (max ratio {mp.nstr(ratio, 6)} <= {mp.nstr(C0, 6)})")
for dd in (mp.mpf(1) / 2, mp.mpf(1) / 20):
    md = dd * mp.sqrt(2 / mp.pi) * c
    bound = v + 2 * dd * c * c * C0
    worst_proxy = max(2 * (lam * lam * v / 2 + mp.log(1 + dd * H(c * lam)) - lam * md) / lam ** 2
                      for lam in [mp.mpf(j) / 50 for j in range(-2000, 2001) if j != 0])
    require(worst_proxy <= bound, f"d={mp.nstr(dd, 3)}: sub-Gaussian proxy on grid {mp.nstr(worst_proxy, 6)} <= v + 2|d|c^2/sqrt(3 pi) = {mp.nstr(bound, 6)}")

# band-test power: n = m needed so that 2 r_n(alpha) + 2 r_n(beta) <= delta
r = lambda n, gam: mp.sqrt(mp.log(4 / gam) / (2 * n))
for delta in (mp.mpf("0.1"), mp.mpf("0.2")):
    n = 1
    while 2 * r(n, mp.mpf("0.05")) + 2 * r(n, mp.mpf("0.2")) > delta:
        n += 1
    print(f"INFO  KS distance {delta}: n = m = {n} published studies per band guarantee power 0.8 at level 0.05")

# chi-square cost of a third design at SE 3 in the exact instance (d = 1/2)
Kthird = Kstar(mp.mpf(1) / 3)
require(abs(Kthird ** 2 - mp.mpf(27) / 130) < mp.mpf(10) ** -35, "K(1/3)^2 = 27/130")
e3 = 1 * mp.sqrt(2 / (mp.pi * mp.e)) * abs(mp.log(Kthird / K))
B3 = e3 ** 2 / 3
Nhalf = mp.log(2) / mp.log(1 + B3)
print(f"INFO  third design at SE 3, P_(d=1/2) vs P_0 (means 0.691 vs 0): per-study chi-square bound {mp.nstr(B3, 4)}; TV bound reaches 1/2 only for N >= {int(mp.ceil(Nhalf))}")
print("All checks passed.")
