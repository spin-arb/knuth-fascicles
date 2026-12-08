#!/usr/bin/env python3
"""Exact Bmin and Bmax over all (2n)! orderings of the middle bit Z_n (or, with --base, of the
n x n product base), written by the second reader.

Subset dynamic programme: if the set S of variables is tested above variable v, the number of
v-nodes equals the number of distinct subfunctions f|S=a (a ranging over assignments to S) that
depend on v. B(pi) = 2 + the sum of those counts along pi's chain of top sets. Subfunctions are
computed from a numpy truth table, not from any BDD; tools/robdd.c checks the DP by building
every ordering's BDD for small n (--check).

Usage: fs_dp.py NMAX [--base] [--check ROBDD NCHECK]
  --base: the n x n product base {z_1..z_2n} instead of the middle bit
"""
import itertools
import subprocess
import sys
import time

import numpy as np


def truth_table(n, base=False):
    """Z_n (or, with base, every product bit z_1..z_2n) as bool arrays of shape (2,)*2n;
    axis i is x_(i+1), axis n+j is y_(j+1)."""
    N = 2 * n
    idx = np.arange(1 << N, dtype=np.int64)
    # bit i of the flat index (C order, axis 0 most significant) -> axis N-1-i
    bits = [(idx >> (N - 1 - a)) & 1 for a in range(N)]
    x = sum(bits[i] << i for i in range(n))
    y = sum(bits[n + j] << j for j in range(n))
    outs = range(N) if base else [n - 1]
    return [(((x * y) >> p) & 1).astype(bool).reshape((2,) * N) for p in outs]


def counts(Ts, N):
    """c[S][v] for every subset S (bitmask) and v not in S; subfunctions of all tables in Ts
    are pooled, so equal subfunctions of different outputs count once (a shared base)."""
    c = {}
    for S in range(1 << N):
        top = [a for a in range(N) if S >> a & 1]
        rest = [a for a in range(N) if not S >> a & 1]
        A = np.concatenate([np.transpose(T, top + rest).reshape(1 << len(top), -1) for T in Ts])
        packed = np.packbits(A, axis=1)
        _, first = np.unique(packed, axis=0, return_index=True)
        U = A[first].reshape((len(first),) + (2,) * len(rest))
        cs = {}
        for pos, v in enumerate(rest):
            ax = 1 + pos
            lo = np.take(U, 0, axis=ax).reshape(len(first), -1)
            hi = np.take(U, 1, axis=ax).reshape(len(first), -1)
            cs[v] = int(np.count_nonzero((lo != hi).any(axis=1)))
        c[S] = cs
    return c


def optimise(c, N):
    full = (1 << N) - 1
    best = {0: (0, 0, 1)}  # S -> (min, max, number of minimising chains)
    for S in sorted(range(1, 1 << N), key=lambda s: bin(s).count("1")):
        mn, mx, cnt = None, None, 0
        for v in range(N):
            if S >> v & 1:
                P = S ^ (1 << v)
                pm, pM, pc = best[P]
                w = c[P][v]
                a, b = pm + w, pM + w
                if mn is None or a < mn:
                    mn, cnt = a, pc
                elif a == mn:
                    cnt += pc
                mx = b if mx is None or b > mx else mx
        best[S] = (mn, mx, cnt)
    mn, mx, cnt = best[full]
    return mn + 2, mx + 2, cnt


def check(exe, n):
    """Every ordering of Z_n through robdd: return (min, max, number of minimisers)."""
    N = 2 * n
    p = subprocess.Popen([exe], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
    perms = list(itertools.permutations(range(N)))
    out, _ = p.communicate("".join("mult %d %d mid %s\n" % (n, n, " ".join(map(str, L)))
                                   for L in perms))
    vals = [int(v) for v in out.split()]
    mn = min(vals)
    return mn, max(vals), vals.count(mn)


def main():
    nmax = int(sys.argv[1])
    print("n\tBmin\tBmax\toptimal_orderings\tseconds")
    for n in range(1, nmax + 1):
        t = time.time()
        T = truth_table(n, "--base" in sys.argv)
        mn, mx, cnt = optimise(counts(T, 2 * n), 2 * n)
        print("%d\t%d\t%d\t%d\t%.1f" % (n, mn, mx, cnt, time.time() - t), flush=True)
    if "--check" in sys.argv:
        exe = sys.argv[sys.argv.index("--check") + 1]
        ncheck = int(sys.argv[sys.argv.index("--check") + 2])
        for n in range(1, ncheck + 1):
            print("robdd all orderings n=%d: min %d max %d minimisers %d" % ((n,) + check(exe, n)),
                  flush=True)


if __name__ == "__main__":
    main()
