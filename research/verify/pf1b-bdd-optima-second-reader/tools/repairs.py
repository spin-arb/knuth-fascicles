#!/usr/bin/env python3
"""Test the first reading's proposed repairs of Table 2's two non-attaining rows, and search every
transposition of two printed entries (equivalently, an exchange of two ranks) for each row.

Usage: repairs.py ROBDD
"""
import itertools
import subprocess
import sys

sys.path.insert(0, __import__("os").path.dirname(__file__))
from eval_printed import T2, levels_mult  # noqa: E402


def run(exe, jobs):
    p = subprocess.Popen([exe], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
    out, _ = p.communicate("".join(jobs))
    return [int(v) for v in out.split()]


def job(m, n, top, bot):
    L = levels_mult(m, n, top, bot, "rank", "root", "msb")
    return "mult %d %d all %s\n" % (m, n, " ".join(map(str, L)))


def main():
    exe = sys.argv[1]
    rows = {label: (m, n, top, bot, printed) for label, m, n, mode, top, bot, printed in T2}
    for label in ("T2 8x8 best", "T2 12x12 worst"):
        m, n, top, bot, printed = rows[label]
        seq = top + bot
        pairs = list(itertools.combinations(range(len(seq)), 2))
        jobs = []
        for i, j in pairs:
            s = list(seq)
            s[i], s[j] = s[j], s[i]
            jobs.append(job(m, n, s[:m], s[m:]))
        vals = run(exe, jobs)
        hits = [(pairs[k], vals[k]) for k in range(len(pairs)) if vals[k] == printed]
        print("%s: printed %d; %d transpositions tried; attaining the printed size: %s"
              % (label, printed, len(pairs),
                 ", ".join("swap printed entries x%d,x%d" % (seq[i], seq[j]) for (i, j), _ in hits)
                 or "none"))
        print("  range over transpositions: min %d, max %d" % (min(vals), max(vals)))
    m, n, top, bot, printed = rows["T2 8x8 best"]
    v = run(exe, [job(m, n, top, bot[::-1]), job(m, n, top[::-1], bot)])
    print("T2 8x8 best with second operand row reversed: %d; with first operand row reversed: %d"
          % tuple(v))


if __name__ == "__main__":
    main()
