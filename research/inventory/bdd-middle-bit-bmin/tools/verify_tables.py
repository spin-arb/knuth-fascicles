#!/usr/bin/env python3
"""Check the orderings printed in pf1b Tables 1-2 (p.46) by a second, independent method.

For one given ordering, B is computed directly from truth tables: at level i, take every
output's table with the first i variables of the ordering fixed (rows of a reshaped array),
keep the distinct rows over all outputs, and count those whose two halves (next variable 0/1)
differ. Sinks add 2. No dynamic programme and no code shared with bmin.c.

Reading of the tables (our interpretation, tested both ways below): each operand is printed
most significant bit first; the subscript of x_k in the display is the rank k of that bit in
the ordering (x_1 tested first, at the root).
"""
import sys
import numpy as np


def product_bits(m, n, bits):
    N = m + n
    i = np.arange(1 << N, dtype=np.uint64)
    x = i & np.uint64((1 << m) - 1)
    y = i >> np.uint64(m)
    prod = x * y
    return [((prod >> np.uint64(p - 1)) & np.uint64(1)).astype(np.uint8) for p in bits]


def bdd_size(tables, order, N):
    """order: list of variable indices (0..N-1, index = bit of truth-table position), root first."""
    # truth-table array axis for variable v: index bit v -> axis N-1-v in C order of shape (2,)*N
    axes = [N - 1 - v for v in order]
    rows = [t.reshape((2,) * N).transpose(axes) for t in tables]
    total = 2
    for i in range(N):
        cur = np.concatenate([r.reshape(1 << i, 1 << (N - i)) for r in rows])
        packed = np.ascontiguousarray(np.packbits(cur, axis=1))
        u = np.unique(packed.view(np.dtype((np.void, packed.shape[1]))).ravel())
        uu = np.frombuffer(u.tobytes(), dtype=np.uint8).reshape(len(u), packed.shape[1])
        bits = np.unpackbits(uu, axis=1)[:, : 1 << (N - i)]
        h = 1 << (N - i - 1)
        total += int(np.any(bits[:, :h] != bits[:, h:], axis=1).sum())
    return total


def order_from_display(top, bottom, m, n, msb_first=True):
    """top: ranks printed for the m-bit operand x, bottom: for the n-bit operand y."""
    xs = top[::-1] if msb_first else top          # now least significant first
    ys = bottom[::-1] if msb_first else bottom
    rank = {}
    for k, r in enumerate(xs):
        rank[r] = k              # variable k = x_{k+1}
    for k, r in enumerate(ys):
        rank[r] = m + k
    return [rank[r] for r in sorted(rank)]


# Table 1 and Table 2 as read on the 170 dpi render of PDF page 54 (= printed p.46).
TABLES = [
    ("Table 1 Bmin(Z8)", "mid", 8, 8, [11, 10, 9, 7, 8, 6, 13, 15], [16, 14, 12, 5, 4, 3, 2, 1], 756),
    ("Table 1 Bmax(Z8)", "mid", 8, 8, [10, 11, 9, 8, 7, 16, 6, 15], [5, 4, 3, 12, 13, 2, 1, 14], 6791),
    ("Table 2 Bmin(Z8,8 base)", "all", 8, 8, [11, 16, 15, 14, 13, 12, 10, 9], [8, 7, 6, 5, 4, 3, 2, 1], 9700),
    ("Table 2 Bmax(Z8,8 base)", "all", 8, 8, [10, 8, 9, 13, 2, 1, 11, 7], [16, 5, 15, 6, 4, 14, 3, 12], 28678),
    ("Table 1 Bmin(Z12)", "mid", 12, 12, [24, 20, 18, 16, 9, 8, 10, 11, 7, 12, 14, 21], [22, 19, 17, 15, 6, 5, 4, 3, 2, 1, 13, 23], 21931),
    ("Table 1 Bmax(Z12)", "mid", 12, 12, [16, 17, 15, 14, 24, 13, 12, 11, 20, 10, 9, 23], [8, 7, 6, 5, 18, 4, 22, 3, 2, 19, 1, 21], 866283),
    ("Table 2 Bmin(Z12,12 base)", "all", 12, 12, [15, 17, 24, 23, 22, 21, 20, 19, 18, 16, 14, 13], list(range(1, 13)), 648957),
    ("Table 2 Bmax(Z12,12 base)", "all", 12, 12, [17, 22, 14, 13, 16, 10, 20, 3, 2, 1, 19, 12], [24, 15, 9, 8, 21, 7, 6, 11, 23, 5, 4, 18], 4224195),
    ("Table 2 Bmin(Z16,8 base)", "all", 16, 8, [17, 16, 10, 9, 11, 12, 13, 14, 15, 18, 19, 24, 23, 22, 21, 20], [1, 2, 3, 4, 5, 6, 7, 8], 157061),
    ("Table 2 Bmax(Z16,8 base)", "all", 16, 8, [13, 14, 12, 15, 16, 17, 22, 10, 8, 7, 18, 9, 2, 1, 19, 6], [24, 11, 21, 5, 4, 23, 3, 20], 1236251),
]


def main():
    only = sys.argv[1:]
    bad = 0
    for name, mode, m, n, top, bottom, want in TABLES:
        if only and not any(o in name for o in only):
            continue
        assert sorted(top + bottom) == list(range(1, m + n + 1)), name
        N = m + n
        bits = [n] if mode == "mid" else list(range(1, m + n + 1))
        tables = product_bits(m, n, bits)
        got = bdd_size(tables, order_from_display(top, bottom, m, n), N)
        alt = bdd_size(tables, order_from_display(top, bottom, m, n, msb_first=False), N)
        ok = got == want
        bad += not ok
        print(f"{'ok ' if ok else 'BAD'} {name}: printed {want}, MSB-first reading {got}, LSB-first reading {alt}", flush=True)
    print(f"{bad} disagreement(s)")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
