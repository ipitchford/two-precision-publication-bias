#!/usr/bin/env python3
"""Check the lattice count against exhaustive enumeration, including ties."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import comb
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))  # works under python -I
from band_test import exact_ks  # noqa: E402


def brute_statistic(x, y):
    return max(abs(Fraction(sum(a <= t for a in x), len(x))
                   - Fraction(sum(b <= t for b in y), len(y))) for t in set(x+y))


def check():
    count = 0
    for pooled in ([0, 1, 2, 3], [1, 1, 1, 1], [0, 0, 1, 1, 2, 2], list(range(8))):
        for n in range(1, len(pooled)):
            pairs = []
            for selected in combinations(range(len(pooled)), n):
                group = set(selected)
                x = [v for j, v in enumerate(pooled) if j in group]
                y = [v for j, v in enumerate(pooled) if j not in group]
                pairs.append((x, y, brute_statistic(x, y)))
            hist = Counter(stat for _, _, stat in pairs)
            total = comb(len(pooled), n)
            for x, y, stat in pairs:
                expected = Fraction(sum(k for v, k in hist.items() if v >= stat), total)
                if exact_ks(x, y) != (stat, expected):
                    raise ArithmeticError(f"Permutation count failed: {x}, {y}")
                count += 1
    if exact_ks([-2, -1, 0, 1], [2, 3, 4, 5]) != (Fraction(1), Fraction(1, 35)):
        raise ArithmeticError("Worked example failed.")
    print(f"PASS: {count} labelled group assignments checked by brute force, including ties.")
    print("PASS: all separated four-versus-four scores give D=1 and p=1/35.")


if __name__ == "__main__":
    check()
