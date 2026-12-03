"""Recheck the three-design identity starting from Gaussian covariances."""
from fractions import Fraction as Q
from itertools import combinations, product


def kernel(s, t, v, m):
    var_s, var_t = 1 + v/s**2, 1 + v/t**2
    covariance = (v + s**2)/(s*t)
    slope = covariance/var_t
    return slope, m/s - slope*m/t, var_s - covariance*slope


def compose(first, second):
    r, d, var = first
    q, k, noise = second
    return q*r, q*d + k, q*q*var + noise


def main():
    count = 0
    triples = combinations(map(Q, range(1, 9)), 3)
    for triple, v, m in product(triples, map(Q,[0,Q(1,4),Q(1,2),1,2,4,9]), map(Q,[-3,0,2])):
        a,b,c = triple
        first, second = kernel(a,b,v,m), kernel(b,c,v,m)
        left, right = compose(first,second), compose(second,first)
        drift = -m*(b-a)*(c-a)*(c-b)/(a*b*(c*c+v))
        delta = -v*(b*b-a*a)*(c*c-a*a)*(c*c-b*b)/(a*a*b*b*(c*c+v)**2)
        if tuple(x-y for x,y in zip(left,right)) != (0,drift,delta):
            raise ArithmeticError(f"Composition identity failed: {triple}, {v}, {m}")
        count += 1
    if count != 1176:
        raise ArithmeticError("Unexpected number of design comparisons.")
    print(f"PASS: both signed composition gaps matched exactly in {count} rational cases.")


if __name__ == "__main__":
    main()
