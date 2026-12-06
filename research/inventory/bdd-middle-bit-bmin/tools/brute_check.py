#!/usr/bin/env python3
"""Exhaustive cross-check of bmin.c on small cases: B over every ordering by direct truth-table
bead counting (verify_tables.bdd_size), compared with bmin's Bmin, Bmax and optimum count.
Usage: brute_check.py BMIN_BINARY"""
import itertools
import subprocess
import sys
import numpy as np
sys.path.insert(0, __import__("os").path.dirname(__file__))
from verify_tables import bdd_size, product_bits


def hwb(n):
    i = np.arange(1 << n, dtype=np.uint64)
    k = np.array([bin(v).count("1") for v in range(1 << n)], dtype=np.uint64)
    out = np.where(k > 0, (i >> np.maximum(k, 1) - np.uint64(1)) & np.uint64(1), 0)
    return [out.astype(np.uint8)]


CASES = [("mid", 2, product_bits(2, 2, [2]), 4), ("mid", 3, product_bits(3, 3, [3]), 6),
         ("mid", 4, product_bits(4, 4, [4]), 8), ("all", 3, product_bits(3, 3, range(1, 7)), 6),
         ("all", 4, product_bits(4, 4, range(1, 9)), 8)] + [("hwb", n, hwb(n), n) for n in range(2, 8)]
bad = 0
for mode, n, tables, N in CASES:
    sizes = [bdd_size(tables, list(p), N) for p in itertools.permutations(range(N))]
    want = (min(sizes), max(sizes), sizes.count(min(sizes)))
    out = dict(l.split(None, 1) for l in subprocess.run([sys.argv[1], mode, str(n)], capture_output=True, text=True).stdout.splitlines())
    got = (int(out["Bmin"]), int(out["Bmax"]), int(out["optimal_orderings"]))
    bad += want != got
    print(f"{'ok ' if want == got else 'BAD'} {mode} n={n}: exhaustive (Bmin, Bmax, #opt) = {want}; bmin.c = {got}", flush=True)
print(f"{bad} disagreement(s)")
sys.exit(1 if bad else 0)
