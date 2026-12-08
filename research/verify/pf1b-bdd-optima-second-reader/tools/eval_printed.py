#!/usr/bin/env python3
"""Evaluate every ordering printed on pf1b p.38 (h25) and p.46 (Tables 1-2) under each reading.

The orderings below were typed by the second reader from a 220 dpi render of the pinned
fasc1b.ps.gz (PDF page 54 = printed p.46; PDF page 46 = printed p.38), cross-checked against the
pdftotext layer. Each table entry is printed as (first operand row) x (second operand row).

Readings:
  rank  -- the subscript printed at an operand bit is that bit's rank in the ordering
  list  -- the printed sequence (first row then second row) lists variables x1..x(m+n) in order
  root/sinks -- rank 1 (or the first listed) is the root, or is next to the sinks
  msb/lsb -- (rank reading only) rows run from most (or least) significant bit

Usage: eval_printed.py ROBDD [--only LABEL] [--skip-big] [--main]
"""
import subprocess
import sys
import time

T1 = [
    ("T1 Z8 best", 8, 8, "mid", [11, 10, 9, 7, 8, 6, 13, 15], [16, 14, 12, 5, 4, 3, 2, 1], 756),
    ("T1 Z8 worst", 8, 8, "mid", [10, 11, 9, 8, 7, 16, 6, 15], [5, 4, 3, 12, 13, 2, 1, 14], 6791),
    ("T1 Z12 best", 12, 12, "mid", [24, 20, 18, 16, 9, 8, 10, 11, 7, 12, 14, 21],
     [22, 19, 17, 15, 6, 5, 4, 3, 2, 1, 13, 23], 21931),
    ("T1 Z12 worst", 12, 12, "mid", [16, 17, 15, 14, 24, 13, 12, 11, 20, 10, 9, 23],
     [8, 7, 6, 5, 18, 4, 22, 3, 2, 19, 1, 21], 866283),
]
T2 = [
    ("T2 8x8 best", 8, 8, "all", [11, 16, 15, 14, 13, 12, 10, 9], [8, 7, 6, 5, 4, 3, 2, 1], 9700),
    ("T2 8x8 worst", 8, 8, "all", [10, 8, 9, 13, 2, 1, 11, 7], [16, 5, 15, 6, 4, 14, 3, 12], 28678),
    ("T2 12x12 best", 12, 12, "all", [15, 17, 24, 23, 22, 21, 20, 19, 18, 16, 14, 13],
     list(range(1, 13)), 648957),
    ("T2 12x12 worst", 12, 12, "all", [17, 22, 14, 13, 16, 10, 20, 3, 2, 1, 19, 12],
     [24, 15, 9, 8, 21, 7, 6, 11, 23, 5, 4, 18], 4224195),
    ("T2 16x8 best", 16, 8, "all", [17, 16, 10, 9, 11, 12, 13, 14, 15, 18, 19, 24, 23, 22, 21, 20],
     list(range(1, 9)), 157061),
    ("T2 16x8 worst", 16, 8, "all", [13, 14, 12, 15, 16, 17, 22, 10, 8, 7, 18, 9, 2, 1, 19, 6],
     [24, 11, 21, 5, 4, 23, 3, 20], 1236251),
]
H25 = [
    ("p38 h25 min", [3, 5, 7, 9, 11, 13, 15, 17, 25, 24, 23, 22, 21, 20, 19, 18, 16, 14, 12, 10,
                     8, 6, 4, 2, 1], 2090),
    ("p38 h25 max", [22, 19, 17, 25, 15, 13, 11, 10, 9, 8, 7, 24, 6, 5, 4, 3, 2, 12, 1, 14, 23,
                     16, 18, 20, 21], 35441),
]


def levels_mult(m, n, top, bot, reading, end, orient):
    """Return LEVEL[v] (0 = root) for variables x1..xm, y1..yn."""
    N = m + n
    if reading == "rank":
        rank = [0] * N
        tr = top if orient == "lsb" else top[::-1]  # tr[i] = rank of x_(i+1)
        br = bot if orient == "lsb" else bot[::-1]
        for i in range(m):
            rank[i] = tr[i]
        for j in range(n):
            rank[m + j] = br[j]
    else:
        seq = top + bot  # seq[k] = variable listed k-th
        rank = [0] * N
        for k, v in enumerate(seq):
            rank[v - 1] = k + 1
    assert sorted(rank) == list(range(1, N + 1))
    return [r - 1 if end == "root" else N - r for r in rank]


def levels_perm(pi, reading, end):
    N = len(pi)
    if reading == "rank":
        rank = list(pi)
    else:
        rank = [0] * N
        for k, v in enumerate(pi):
            rank[v - 1] = k + 1
    return [r - 1 if end == "root" else N - r for r in rank]


def main():
    exe = sys.argv[1]
    only = sys.argv[sys.argv.index("--only") + 1] if "--only" in sys.argv else None
    skip_big = "--skip-big" in sys.argv
    p = subprocess.Popen([exe], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
    print("entry\treading\tend\torient\tcomputed\tprinted\tmatch\tseconds")
    readings = [("rank", e, o) for e in ("root", "sinks") for o in ("msb", "lsb")] + \
               [("list", e, "-") for e in ("root", "sinks")]
    if "--main" in sys.argv:  # the reading every small entry selects
        readings = [("rank", "root", "msb")]
    for label, m, n, mode, top, bot, printed in T1 + T2:
        if only and only not in label:
            continue
        if skip_big and printed > 200000:
            continue
        for reading, end, orient in readings:
            L = levels_mult(m, n, top, bot, reading, end, orient)
            t = time.time()
            p.stdin.write("mult %d %d %s %s\n" % (m, n, mode, " ".join(map(str, L))))
            p.stdin.flush()
            b = int(p.stdout.readline())
            print("%s\t%s\t%s\t%s\t%d\t%d\t%s\t%.1f" % (label, reading, end, orient, b, printed,
                  "yes" if b == printed else "no", time.time() - t), flush=True)
    for label, pi, printed in H25:
        if only and only not in label:
            continue
        for reading, end in (("rank", "root"), ("rank", "sinks"), ("list", "root"), ("list", "sinks")):
            L = levels_perm(pi, reading, end)
            t = time.time()
            p.stdin.write("hwb 25 %s\n" % " ".join(map(str, L)))
            p.stdin.flush()
            b = int(p.stdout.readline())
            print("%s\t%s\t%s\t-\t%d\t%d\t%s\t%.1f" % (label, reading, end, b, printed,
                  "yes" if b == printed else "no", time.time() - t), flush=True)
    p.stdin.close()
    p.wait()


if __name__ == "__main__":
    main()
