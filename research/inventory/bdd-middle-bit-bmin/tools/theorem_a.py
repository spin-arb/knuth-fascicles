#!/usr/bin/env python3
"""Theorem A (pf1b p.46, eq. (121)) on small n: for the interleaved ordering
x1, y1, x2, y2, ... (least significant bits first), compute B(f) and the QDD size Q(f)
(distinct subfunctions on every level, sinks included) and compare with (19/7) 2^ceil(6n/5)."""
import math
import sys
from fractions import Fraction
import numpy as np


def zn_table(n):
    N = 2 * n
    i = np.arange(1 << N, dtype=np.uint64)
    x = i & np.uint64((1 << n) - 1)
    y = i >> np.uint64(n)
    return (((x * y) >> np.uint64(n - 1)) & np.uint64(1)).astype(np.uint8)


def sizes(t, order, N):
    a = t.reshape((2,) * N).transpose([N - 1 - v for v in order])
    B, Q = 0, 0
    for i in range(N + 1):
        cur = np.ascontiguousarray(np.packbits(a.reshape(1 << i, 1 << (N - i)), axis=1))
        u = np.unique(cur.view(np.dtype((np.void, cur.shape[1]))).ravel())
        uu = np.unpackbits(np.frombuffer(u.tobytes(), np.uint8).reshape(len(u), -1), axis=1)[:, : 1 << (N - i)]
        Q += len(u)
        if i < N:
            h = 1 << (N - i - 1)
            B += int(np.any(uu[:, :h] != uu[:, h:], axis=1).sum())
        else:
            B += len(u)  # sinks
    return B, Q


def main():
    top = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    for n in range(1, top + 1):
        order = [v for k in range(n) for v in (k, n + k)]   # x1 y1 x2 y2 ...
        B, Q = sizes(zn_table(n), order, 2 * n)
        bound = Fraction(19, 7) * 2 ** math.ceil(6 * n / 5)
        print(f"n={n:2d} B_interleaved={B:6d} Q_interleaved={Q:6d} bound(19/7)2^ceil(6n/5)={float(bound):9.1f} "
              f"B<=Q<bound:{B <= Q < bound}", flush=True)


if __name__ == "__main__":
    main()
