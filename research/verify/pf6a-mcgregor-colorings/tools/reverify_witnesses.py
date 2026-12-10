#!/usr/bin/env python3
"""
Standalone, solver-free witness re-verifier for research/verify/pf6a-mcgregor-colorings/data/witnesses.tsv.
Uses ONLY mcgregor.py (direct Answer 15 graph construction) with zero SAT/solver code.
"""
from __future__ import annotations
import csv
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mcgregor import (
    mcgregor_graph,
    verify_double_coloring,
    verify_independent_set,
    verify_proper_4_coloring,
)


def main() -> None:
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    wpath = os.path.join(base, "data", "witnesses.tsv")
    checked = 0
    with open(wpath, newline="") as f:
        reader = csv.DictReader(f, delimiter="\t")
        for row in reader:
            kind = row["kind"]
            n = int(row["n"])
            val = int(row["value"])
            enc = row["witness"]
            verts, _, _ = mcgregor_graph(n)
            if len(enc) != len(verts):
                raise AssertionError(f"{kind}({n}): witness len {len(enc)} != {len(verts)}")
            if kind == "h":
                masks = {v: int(ch, 16) for v, ch in zip(verts, enc)}
                ok, msg, ge2, maxc = verify_double_coloring(n, masks)
                if not ok or ge2 != val:
                    raise AssertionError(f"h({n}) witness failed: ok={ok} msg={msg} ge2={ge2} expected={val}")
            elif kind == "f":
                col = {v: int(ch) for v, ch in zip(verts, enc)}
                ok, msg, cnts = verify_proper_4_coloring(n, col)
                if not ok or min(cnts) != val:
                    raise AssertionError(f"f({n}) witness failed: ok={ok} msg={msg} cnts={cnts} expected_min={val}")
            elif kind == "g_alpha":
                ind = {v for v, ch in zip(verts, enc) if ch == "1"}
                ok, msg, sz = verify_independent_set(n, ind)
                if not ok or sz != val:
                    raise AssertionError(f"g_alpha({n}) witness failed: ok={ok} msg={msg} sz={sz} expected={val}")
            else:
                raise AssertionError(f"Unknown witness kind {kind}")
            checked += 1
    print(f"VERIFIED ALL {checked} WITNESSES SOLVER-FREE")


if __name__ == "__main__":
    main()
