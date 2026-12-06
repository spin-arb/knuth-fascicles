#!/usr/bin/env python3
"""Execute every ordering printed in pf1b p.38 (hidden weighted bit h_25) and p.46 Tables 1-2
with bmin.c's EVAL mode (second evaluator besides verify_tables.py).
Convention established by the data: an ordering printed as (pi_1..pi_n), or as subscripts on the
operand bits, gives for each variable x_j its rank pi_j (rank 1 = root).
Usage: eval_printed.py BMIN_BINARY"""
import os
import subprocess
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from verify_tables import TABLES, order_from_display

HWB = [("p.38 Bmin(h25)", [3, 5, 7, 9, 11, 13, 15, 17, 25, 24, 23, 22, 21, 20, 19, 18, 16, 14, 12, 10, 8, 6, 4, 2, 1], 2090),
       ("p.38 Bmax(h25)", [22, 19, 17, 25, 15, 13, 11, 10, 9, 8, 7, 24, 6, 5, 4, 3, 2, 12, 1, 14, 23, 16, 18, 20, 21], 35441)]


def run(args, order):
    r = subprocess.run([sys.argv[1]] + args, input=" ".join(map(str, order)) + "\n",
                       capture_output=True, text=True, env={"EVAL": "1"})
    return int(r.stdout.split()[0])


bad = 0
for name, pi, want in HWB:
    rank_order = sorted(range(25), key=lambda j: pi[j])          # variable tested at each level
    other = [v - 1 for v in pi]                                    # the list read as a root-first sequence
    got, alt = run(["hwb", "25"], rank_order), run(["hwb", "25"], other)
    bad += got != want
    print(f"{'ok ' if got == want else 'BAD'} {name}: printed {want}; pi_j = rank of x_j gives {got}; list read as root-first sequence gives {alt}")
for name, mode, m, n, top, bot, want in TABLES:
    args = [mode, str(n)] + ([str(m)] if mode == "all" else [])
    got = run(args, order_from_display(top, bot, m, n))
    bad += got != want
    print(f"{'ok ' if got == want else 'BAD'} {name}: printed {want}; printed ordering gives {got}")
print(f"{bad} disagreement(s)")
