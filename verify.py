#!/usr/bin/env python3
"""Exact algebraic certificate for the two-precision publication examples.

Requires Python 3 and SymPy (tested with 1.14). Run `python verify.py`.
Failed identities raise an exception even under `python -O`. The paper proves
conjugacy, normalisation, and the implications from the polynomial signs.
"""
import sympy as sp


def equal(label, lhs, rhs):
    residual = sp.factor(lhs - rhs)
    if residual != 0:
        raise ArithmeticError(f'{label}: nonzero residual {residual}')
    print(f'PASS  {label}')


def log_coefficients(standard_error, mean, variance):
    """Coefficients of z^2, z in log f_s, when the latent law is normal."""
    total = standard_error**2 + variance
    return -standard_error**2 / (2 * total), mean * standard_error / total


def normal_contrasts(a, b, mean, variance):
    ca = log_coefficients(a, mean, variance)
    cb = log_coefficients(b, mean, variance)
    return tuple(x - y for x, y in zip(ca, cb))


def probit_slope_squared(s, v, b_squared):
    # Theta|z,s ~ N(k z,r) under the centred Gaussian reference distribution.
    k = s * v / (s**2 + v)
    r = v * s**2 / (s**2 + v)
    return b_squared * k**2 / (1 + b_squared * r)


def main():
    a, b, v, u = sp.symbols('a b v u', positive=True)
    mu, nu = sp.symbols('mu nu', real=True)
    quad, lin = normal_contrasts(a, b, mu, v)
    dual_mu, dual_v = -a*b*mu/v, (a*b)**2/v
    dual_quad, dual_lin = normal_contrasts(a, b, dual_mu, dual_v)
    equal('reciprocal variances, identical quadratic contrast', quad, dual_quad)
    equal('transformed means, identical linear contrast', lin, dual_lin)
    quadratic_alt, _ = normal_contrasts(a, b, nu, u)
    denominators = (a*a + v)*(b*b + v)*(a*a + u)*(b*b + u)
    equal('variance branches exhaust the possibilities',
          2*(quad - quadratic_alt)*denominators,
          (a*a-b*b)*(a*a*b*b-u*v)*(u-v))
    _, critical_lin = normal_contrasts(a, b, mu, a*b)
    equal('critical variance erases the mean in the slope', critical_lin, 0)
    # The linear exponential tilt between critical laws with means +mu and -mu
    # is the same at either design; their z-independent Gaussian terms coincide.
    for s in (a, b):
        equal(f'critical opposite-mean log-density tilt at s={s}',
              2*mu*s/(s*s+a*b), 2*mu/(a+b))
    # Toolkit example: unrestricted selection can absorb the contrast intercept.
    for m,t in ((sp.Integer(3), sp.Integer(1)),
                (sp.Integer(-6), sp.Integer(4))):
        q, l = normal_contrasts(sp.Integer(1), sp.Integer(2), m, t)
        equal(f's=1,2; mu={m}, v={t}; quadratic coefficient', q, sp.Rational(3,20))
        equal(f's=1,2; mu={m}, v={t}; linear coefficient', l, sp.Rational(3,10))

    # Complete the square in both densities. The step function used for
    # Figure 8 may multiply either side and therefore also cancels here.
    z = sp.symbols('z', real=True)
    def gaussian_exponent(s, mean, variance):
        return -(s*z-mean)**2/(2*(variance+s**2))

    divisors = []
    bell_exponent = -sp.Rational(3,20)*(z-9)**2
    for s in (sp.Integer(1),sp.Integer(2)):
        shifted = gaussian_exponent(s,3,1) - gaussian_exponent(s,-6,4)
        equal(f'normal selector at s={s}: exact exponent after completing the square',
              shifted-bell_exponent, sp.Rational(27,2))
        divisors.append(sp.sqrt((s**2+4)/(s**2+1)))
    equal('ratio of density constants across designs',divisors[0]/divisors[1],sp.Rational(5,4))
    freq = [sp.Rational(5,9),sp.Rational(4,9)]
    equal('adjusted design frequencies sum to one', sum(freq), 1)
    equal('published design odds match with (1/2,1/2) versus (5/9,4/9)',
          freq[0]/divisors[0], freq[1]/divisors[1])

    c = sp.symbols('c',positive=True)
    def comparison(s,t):
        r = t*(s**2+v)/(s*(t**2+v))
        drift = mu*(t**2-s**2)/(s*(t**2+v))
        noise = (s**2+v)*(t**2-s**2)/(s**2*(t**2+v))
        return r, drift, noise
    r1, d1, w1 = comparison(a,b)
    r2, d2, w2 = comparison(b,c)
    equal('variance gap between Gaussian operator compositions',
          (r2**2*w1+w2)-(r1**2*w2+w1),
          -v*(b*b-a*a)*(c*c-a*a)*(c*c-b*b)/(a*a*b*b*(c*c+v)**2))
    equal('drift gap between Gaussian operator compositions',
          (r2*d1+d2)-(r1*d2+d1),
          -mu*(b-a)*(c-a)*(c-b)/(a*b*(c*c+v)))

    h,d = sp.symbols('h d', real=True)
    b2_general = (v**2/(a*b)**2 - 1)/v
    ka = probit_slope_squared(a, v, b2_general)
    kb = probit_slope_squared(b, v, b2_general)
    equal('standardised probit slopes agree if v > ab', ka, kb)
    slopes = [probit_slope_squared(sp.Integer(s), sp.Integer(4), sp.Rational(3,4)) for s in (1,2,3)]
    equal('skew example: slope^2 at s=1', slopes[0], sp.Rational(3,10))
    equal('skew example: slope^2 at s=2', slopes[1], sp.Rational(3,10))
    equal('third precision check: slope^2 at s=3', slopes[2], sp.Rational(27,130))
    # Here h=2 Phi(kz)-1 and |d|<=1/2 is the latent perturbation coefficient.
    # The algebra treats h and d as indeterminates, so this check is not a grid.
    density_factor = 1 + d*h
    target = (1 + sp.Rational(3,4)*h) / 4
    publication = target / density_factor
    equal('unnormalised published density is identical for every d',
          density_factor * publication, target)
    equal('antisymmetry gives published mass 1/4 at each standard error',
          (target + target.subs(h,-h))/2, sp.Rational(1,4))
    equal('each latent density has mass one by antisymmetry',
          (density_factor + density_factor.subs(h,-h))/2, 1)
    equal('strictly increasing rule: 4(1+dh)^2 dp/dh = 3/4-d',
          sp.diff(publication,h)*4*density_factor**2, sp.Rational(3,4)-d)
    # Its minimum over h is at h=-1, its maximum at h=+1. Substitute both
    # endpoints of d to verify the extrema of these fractional linear maps.
    corners = [publication.subs({h:x, d:y}) for x in (-1,1)
               for y in (-sp.Rational(1,2), sp.Rational(1,2))]
    equal('global lower bound on the publication rates', min(corners), sp.Rational(1,24))
    equal('global upper bound on the publication rates', max(corners), sp.Rational(7,8))
    # Gaussian integration by parts, proved in the manuscript, gives
    # E[theta * (2 Phi(b theta)-1)] = v*b*sqrt(2/pi)/sqrt(1+v*b*b).
    mean_scale = 4*sp.sqrt(sp.Rational(3,4))*sp.sqrt(2/sp.pi)/sp.sqrt(1+4*sp.Rational(3,4))
    equal('mean of the perturbed latent law is d * sqrt(6/pi)', mean_scale, sp.sqrt(6/sp.pi))
    print('All checks passed. No floating-point arithmetic or simulation was used.')


if __name__ == '__main__':
    main()
