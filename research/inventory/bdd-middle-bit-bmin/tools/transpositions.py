#!/usr/bin/env python3
"""For a printed ordering whose size disagrees with the printed number, evaluate every
transposition of two ranks (a single misprinted pair) and report those reaching the printed size.
Usage: transpositions.py BMIN_BINARY 'TABLE NAME' [jobs]"""
import itertools
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from verify_tables import TABLES, order_from_display

binary, want_name = sys.argv[1], sys.argv[2]
jobs = int(sys.argv[3]) if len(sys.argv) > 3 else 2
name, mode, m, n, top, bot, want = next(t for t in TABLES if t[0] == want_name)
base = order_from_display(top, bot, m, n)
args = [binary, mode, str(n)] + ([str(m)] if mode == "all" else [])


def size(order):
    r = subprocess.run(args, input=" ".join(map(str, order)) + "\n", capture_output=True, text=True, env={"EVAL": "1"})
    return int(r.stdout.split()[0])


def label(v):
    return f"x{v + 1}" if v < m else f"y{v - m + 1}"


cands = []
for i, j in itertools.combinations(range(m + n), 2):
    o = list(base)
    o[i], o[j] = o[j], o[i]
    cands.append(((i + 1, j + 1, label(base[i]), label(base[j])), o))
with ThreadPoolExecutor(jobs) as ex:
    sizes = list(ex.map(lambda c: size(c[1]), cands))
print(f"{name}: printed {want}; printed ordering gives {size(base)}; {len(cands)} transpositions tried")
hits = [(c[0], s) for c, s in zip(cands, sizes) if s == want]
print("transpositions reaching the printed size:", hits if hits else "none")
print("closest:", sorted(((abs(s - want), s, c[0]) for c, s in zip(cands, sizes)))[:5])
