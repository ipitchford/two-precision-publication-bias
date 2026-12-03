#!/usr/bin/env python3
"""Independent numerical spot-check. Python standard library only.

Composite Simpson integration over theta in [-20,20] for v=4, fixed even
mesh count. This computes directly from latent-effect and sampling densities.
It is a numerical check, not a proof, and is separate from verify.py.
"""
from math import erf, exp, pi, sqrt


def density(x, sigma):
    return exp(-0.5*(x/sigma)**2)/(sqrt(2*pi)*sigma)


def simpson(f, lo=-20.0, hi=20.0, n=4000):
    step = (hi-lo)/n
    odd = sum(f(lo+i*step) for i in range(1,n,2))
    even = sum(f(lo+i*step) for i in range(2,n,2))
    return (f(lo)+f(hi)+4*odd+2*even)*step/3


def main():
    errors = []
    for d in (-0.5,0.0,0.5):
        for s in (1,2):
            for z in (-3,-1,0,1,3):
                def full_integrand(theta):
                    skew = 1+d*erf(sqrt(3.0/8.0)*theta)
                    return density(theta,2)*skew*density(z-theta/s,1)
                # h(z) = 2 Phi(sqrt(3/10)z)-1.
                h = erf(sqrt(3.0/20.0)*z)
                publication = (1+0.75*h)/(4*(1+d*h))
                actual = simpson(full_integrand)*publication
                predicted = density(z,sqrt(1+4/s**2))*(1+0.75*h)/4
                err = abs(actual-predicted)
                if err > 1e-12:
                    raise ArithmeticError(f'd={d} s={s} z={z}: discrepancy {err}')
                errors.append(err)
    print('NUMERICAL CHECK ONLY: ordinary double precision, composite Simpson rule.')
    print(f'{len(errors)} convolution checks; maximum absolute discrepancy {max(errors):.3g}.')
    print('Every discrepancy was below 1e-12; the exact proof is in the manuscript.')


if __name__ == '__main__':
    main()
