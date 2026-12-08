#!/usr/bin/env python3
"""Find or count commafree codes of length n on m letters with >= K codewords.

usage: solve.py m n K [--count] [--encoding presuf|direct] [--out FILE] [--timeout SEC]
Every code found is re-checked by cf.is_commafree before it is reported.
"""
import argparse, sys, time, threading
from pysat.card import CardEnc, EncType
from pysat.solvers import Solver
sys.path.insert(0, __import__("os").path.dirname(__file__))
import cf


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("m", type=int); ap.add_argument("n", type=int); ap.add_argument("K", type=int)
    ap.add_argument("--count", action="store_true")
    ap.add_argument("--encoding", default="presuf")
    ap.add_argument("--out")
    ap.add_argument("--timeout", type=float, default=0)
    ap.add_argument("--solver", default="cadical195")
    ap.add_argument("--require", action="append", default=[], help="a word whose cycle class must be represented")
    a = ap.parse_args()
    t0 = time.time()
    clauses, var, cvar, words, top = cf.build(a.m, a.n, a.encoding)
    nclass = len(cvar)
    # at most (nclass-K) classes missing
    card = CardEnc.atmost(lits=[-c for c in cvar], bound=nclass - a.K, top_id=top, encoding=EncType.seqcounter)
    cls = clauses + card.clauses
    reps = sorted({cf.cycle_class(w) for w in words})
    for r in a.require:
        cls.append([cvar[reps.index(cf.cycle_class(cf.parse(r)))]])
    print(f"m={a.m} n={a.n} K={a.K} words={len(words)} classes={nclass} vars={max(card.nv, top)} clauses={len(cls)} enc={a.encoding}", flush=True)
    s = Solver(name=a.solver, bootstrap_with=cls)
    timer = None
    if a.timeout:
        timer = threading.Timer(a.timeout, s.interrupt); timer.start()
    count = 0
    found = []
    while True:
        r = s.solve_limited(expect_interrupt=bool(a.timeout)) if a.timeout else s.solve()
        if r is None:
            print(f"INTERRUPTED after {time.time()-t0:.1f}s, count so far {count}"); break
        if not r:
            print(f"{'UNSAT' if count == 0 else 'EXHAUSTED'} after {time.time()-t0:.1f}s; count={count}"); break
        model = set(l for l in s.get_model() if l > 0)
        code = [w for w in words if var[w] in model]
        ok, why = cf.is_commafree(code)
        assert ok, why
        assert len(code) >= a.K
        count += 1
        found.append(code)
        if not a.count:
            print(f"SAT after {time.time()-t0:.1f}s; size={len(code)}; commafree verified")
            break
        s.add_clause([-var[w] for w in code])  # block this exact code
    if timer: timer.cancel()
    if a.out and found:
        with open(a.out, "w") as f:
            for code in found:
                f.write(" ".join(cf.fmt(w) for w in sorted(code)) + "\n")


if __name__ == "__main__":
    main()
