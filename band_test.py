#!/usr/bin/env python3
"""Exact two-sample permutation test of the global null in the paper's model.

Input: one published signed z and positive precision per independent study.
The split is lower <= cutoff vs higher > cutoff. Decimal/rational strings
are parsed exactly. The test uses both tails of the two-sample KS statistic.
"""
import argparse
import csv
from fractions import Fraction
from itertools import groupby
from math import comb


def exact_ks(low, high):
    """Return the statistic and inclusive permutation p-value as Fractions."""
    n, m = len(low), len(high)
    if not n or not m:
        raise ValueError("Each precision band must contain published studies.")
    ordered = sorted([(x, 0) for x in low] + [(x, 1) for x in high])
    endpoints = set()
    i = j = deviation = 0
    for _, block in groupby(ordered, key=lambda row: row[0]):
        for _, label in block:
            if label == 0:
                i += 1
            else:
                j += 1
        endpoints.add(i + j)
        deviation = max(deviation, abs(m*i - n*j))
    if deviation == 0:
        return Fraction(0), Fraction(1)

    # Number of label orders staying strictly below the observed deviation.
    # Inside a tie block, neither empirical CDF has reached its next value.
    paths = [0] * (m + 1)
    paths[0] = 1
    for i in range(n + 1):
        for j in range(m + 1):
            if i == j == 0:
                continue
            if i + j in endpoints and abs(m*i - n*j) >= deviation:
                paths[j] = 0
            else:
                from_above = paths[j] if i > 0 else 0
                from_left = paths[j-1] if j > 0 else 0
                paths[j] = from_above + from_left
    total = comb(n + m, n)
    return Fraction(deviation, n*m), Fraction(total - paths[m], total)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", help="CSV with headers precision,z")
    parser.add_argument("--cutoff", type=Fraction, required=True,
                        help="split using precision only, e.g. 3/4")
    args = parser.parse_args()
    if args.cutoff <= 0:
        parser.error("The precision cutoff must be positive.")
    low, high = [], []
    with open(args.csv, newline="", encoding="utf-8-sig") as file:
        rows = csv.DictReader(file)
        if not {"precision", "z"}.issubset(rows.fieldnames or []):
            parser.error("CSV needs columns precision and z.")
        for number, row in enumerate(rows, start=2):
            try:
                precision, z = Fraction(row["precision"]), Fraction(row["z"])
                if precision <= 0:
                    raise ValueError("precision must be positive")
            except (ValueError, TypeError, ZeroDivisionError) as error:
                parser.error(f"Invalid entry on CSV row {number}: {error}")
            (low if precision <= args.cutoff else high).append(z)
    try:
        statistic, p_value = exact_ks(low, high)
    except ValueError as error:
        parser.error(str(error))
    print(f"Published studies: {len(low)} lower precision, {len(high)} higher.")
    print(f"Two-sample KS statistic: {statistic}")
    print(f"Inclusive conditional permutation p-value: {p_value} ({float(p_value):.8g})")


if __name__ == "__main__":
    main()
