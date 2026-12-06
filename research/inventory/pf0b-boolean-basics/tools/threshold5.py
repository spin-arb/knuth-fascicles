#!/usr/bin/env python3
"""List all threshold functions of n variables (default 5), LP-decided, for boolcount.c.

Point i has bit j = x_{j+1}. A threshold function is unate, so complementing the variables in
which it is decreasing makes it a positive (monotone) threshold function (pf0b p.29, the remark
after (80)). Hence: enumerate the monotone functions (up-sets of the n-cube, by recursion on the
last variable: f = f0 when x_n = 0, f1 when x_n = 1, monotone iff f0 <= f1 both monotone), decide
each by LP feasibility with margin 1, then close the positive ones under complementation of
variables. Prints the count of positive threshold functions and of all threshold functions to
stderr and the truth tables to stdout. A second check enumerates integer weights |wj| <= B and
reports whether it reaches the same set.

Usage: threshold5.py [n] [B] > list.txt
"""
import itertools
import sys

from scipy.optimize import linprog


def monotone(n):
    if n == 0:
        return [0, 1]
    prev = monotone(n - 1)
    h = 1 << (n - 1)
    return [f0 | (f1 << h) for f0 in prev for f1 in prev if f0 & ~f1 == 0]


def is_threshold(t, n):
    A, b = [], []
    for i in range(1 << n):
        x = [(i >> j) & 1 for j in range(n)]
        if (t >> i) & 1:
            A.append([-v for v in x] + [1]); b.append(0)
        else:
            A.append(x + [-1]); b.append(-1)
    return linprog([0] * (n + 1), A_ub=A, b_ub=b, bounds=[(None, None)] * (n + 1), method="highs").status == 0


def flip(t, n, c):
    return sum(1 << (i ^ c) for i in range(1 << n) if (t >> i) & 1)


def by_weights(n, B):
    out = set()
    for w in itertools.product(range(-B, B + 1), repeat=n):
        sums = [sum(w[j] for j in range(n) if (i >> j) & 1) for i in range(1 << n)]
        for th in sorted(set(sums)) + [max(sums) + 1]:
            out.add(sum(1 << i for i in range(1 << n) if sums[i] >= th))
    return out


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    B = int(sys.argv[2]) if len(sys.argv) > 2 else 5
    mono = monotone(n)
    pos = [t for t in mono if is_threshold(t, n)]
    allt = {flip(t, n, c) for t in pos for c in range(1 << n)}
    print(f"n={n}: monotone {len(mono)}, positive threshold {len(pos)}, threshold {len(allt)}", file=sys.stderr)
    wt = by_weights(n, B)
    print(f"n={n}: integer weights |w| <= {B} give {len(wt)}; equal to LP set: {wt == allt}", file=sys.stderr)
    for t in sorted(allt):
        print(t)


if __name__ == "__main__":
    main()
