#!/usr/bin/env python3
"""Second method for one ordering: B by counting distinct subfunctions level by level from a
truth table (no BDD is built). Used to re-run the second reader's own disagreements with the print.

A node at level l is a distinct subfunction, of any output, obtained by fixing the l variables
above it, that depends on the variable at level l; B = their number + 2 sinks.

Usage: profile_eval.py  (evaluates every Table 1-2 entry under the rank/root/msb reading and the
two proposed repairs)
"""
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from eval_printed import T1, T2, levels_mult  # noqa: E402


def size(m, n, mode, L):
    N = m + n
    idx = np.arange(1 << N, dtype=np.int64)
    # flat index bit (N-1-l) is the variable at level l (level 0 most significant)
    x = np.zeros(1 << N, dtype=np.int64)
    y = np.zeros(1 << N, dtype=np.int64)
    for i in range(m):
        x |= ((idx >> (N - 1 - L[i])) & 1) << i
    for j in range(n):
        y |= ((idx >> (N - 1 - L[m + j])) & 1) << j
    z = x * y
    del x, y, idx
    outs = [n - 1] if mode == "mid" else list(range(N))
    tables = [((z >> p) & 1).astype(np.uint8) for p in outs]
    del z
    total = 0
    for lev in range(N):
        rows = []
        for t in tables:
            A = t.reshape(1 << lev, -1)
            h = A.shape[1] // 2
            dep = (A[:, :h] != A[:, h:]).any(axis=1)
            if dep.any():
                rows.append(np.packbits(A[dep], axis=1))
        if rows:
            R = np.concatenate(rows)
            total += len(np.unique(R.view(np.dtype((np.void, R.shape[1]))).ravel()))
    return total + 2


def main():
    print("entry\tcomputed\tprinted\tmatch\tseconds")
    jobs = [(label, m, n, mode, top, bot, printed) for label, m, n, mode, top, bot, printed in T1 + T2]
    t8 = [j for j in T2 if j[0] == "T2 8x8 best"][0]
    t12 = [j for j in T2 if j[0] == "T2 12x12 worst"][0]
    bot12 = list(t12[5])
    k = bot12.index(11)
    assert bot12[k + 1] == 23
    bot12[k], bot12[k + 1] = 23, 11
    jobs.append(("repair 8x8 best, second row reversed", 8, 8, "all", t8[4], t8[5][::-1], 9700))
    jobs.append(("repair 12x12 worst, x11 x23 swapped", 12, 12, "all", t12[4], bot12, 4224195))
    for label, m, n, mode, top, bot, printed in jobs:
        t = time.time()
        b = size(m, n, mode, levels_mult(m, n, top, bot, "rank", "root", "msb"))
        print("%s\t%d\t%d\t%s\t%.1f" % (label, b, printed, "yes" if b == printed else "no",
                                        time.time() - t), flush=True)


if __name__ == "__main__":
    main()
