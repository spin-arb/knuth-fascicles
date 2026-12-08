#!/usr/bin/env python3
"""Write the presuf CNF for 'a commafree code of length n on m letters with >= K words' as DIMACS.

usage: dimacs.py m n K OUT.cnf   (same encoding and cardinality as solve.py)
"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from pysat.card import CardEnc, EncType
import cf

m, n, K, out = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
clauses, var, cvar, words, top = cf.build(m, n, "presuf")
card = CardEnc.atmost(lits=[-c for c in cvar], bound=len(cvar) - K, top_id=top, encoding=EncType.seqcounter)
cls = clauses + card.clauses
nv = max(card.nv, top)
with open(out, "w") as f:
    f.write(f"p cnf {nv} {len(cls)}\n")
    for c in cls:
        f.write(" ".join(map(str, c)) + " 0\n")
print(out, nv, len(cls))
