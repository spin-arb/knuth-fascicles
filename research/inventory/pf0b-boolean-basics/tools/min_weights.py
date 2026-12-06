#!/usr/bin/env python3
"""Independent extension (not in pf0b): for every threshold function of n <= 5 variables, the
least B such that some integer weights with all |wj| <= B (and an integer threshold) realise it.

The threshold set itself is decided by LP (tools/threshold5.py); a function first reached by the
weight enumeration at bound B has minimal max-weight exactly B. Prints, per n, how many functions
need each B and one positive (monotone) function needing the largest B, with weights.
"""
import itertools, sys
sys.path.insert(0, __import__("os").path.dirname(__file__))
from threshold5 import monotone, is_threshold, flip

for n in range(1, 6):
    allt = {flip(t, n, c) for t in monotone(n) if is_threshold(t, n) for c in range(1 << n)}
    first, wit = {}, {}
    for B in range(0, 6):
        for w in itertools.product(range(-B, B + 1), repeat=n):
            if max(map(abs, w), default=0) != B:
                continue
            sums = [sum(w[j] for j in range(n) if (i >> j) & 1) for i in range(1 << n)]
            for th in sorted(set(sums)) + [max(sums) + 1]:
                t = sum(1 << i for i in range(1 << n) if sums[i] >= th)
                if t not in first:
                    first[t] = B; wit[t] = (w, th)
        if len(first) == len(allt):
            break
    assert set(first) == allt
    dist = {B: sum(1 for t in first if first[t] == B) for B in sorted(set(first.values()))}
    top = max(dist)
    ex = min((t for t in first if first[t] == top and all(x >= 0 for x in wit[t][0])), default=None)
    print(f"n={n}: {len(allt)} threshold functions; count needing max|w| = B: {dist}; "
          f"positive example needing {top}: weights {wit[ex][0]}, threshold {wit[ex][1]}, truth table {ex:#x}")
