#!/usr/bin/env python3
"""Count (and optionally list) the k-ary polymorphisms of a set of relations: the solutions of
Knuth's indicator problem I_k(Gamma) (pf7a pp.87-88). Our own implementation for checking the
numbers printed on pf7a pp.86-98; not a transcription.

Variables are the d^k argument tuples x; each is assigned f(x) in D. A k x m matrix whose rows are
tuples of R gives the constraint (f(col_1), ..., f(col_m)) in R. Backtracking with forward
checking: when a constraint has exactly one unassigned variable left, that variable's current
domain is cut to the values completing an allowed tuple; the most constrained (smallest domain)
variable is chosen next.
"""
import itertools


def polymorphisms(rels, d, k, want=None):
    vars_ = list(itertools.product(range(d), repeat=k))
    index = {v: i for i, v in enumerate(vars_)}
    n = len(vars_)
    cons = []
    seen = set()
    for ri, R in enumerate(rels):
        R = frozenset(R)
        m = len(next(iter(R))) if R else 0
        for rows in itertools.product(sorted(R), repeat=k):
            cols = tuple(index[tuple(rows[i][j] for i in range(k))] for j in range(m))
            if (ri, cols) in seen:
                continue
            seen.add((ri, cols))
            cons.append((cols, R))
    on = [[] for _ in range(n)]
    for ci, (cols, R) in enumerate(cons):
        for c in set(cols):
            on[c].append(ci)
    val = [None] * n
    dom = [set(range(d)) for _ in range(n)]
    out = []
    count = 0

    def consistent_and_prune(v, trail):
        for ci in on[v]:
            cols, R = cons[ci]
            free = {c for c in cols if val[c] is None}
            if not free:
                if tuple(val[c] for c in cols) not in R:
                    return False
            elif len(free) == 1:
                (w,) = free
                ok = set()
                for a in dom[w]:
                    if tuple(a if c == w else val[c] for c in cols) in R:
                        ok.add(a)
                if ok != dom[w]:
                    trail.append((w, dom[w]))
                    dom[w] = ok
                    if not ok:
                        return False
        return True

    def rec(nassigned):
        nonlocal count
        if nassigned == n:
            count += 1
            if want == "list":
                out.append(tuple(val))
            return
        v = min((i for i in range(n) if val[i] is None), key=lambda i: len(dom[i]))
        for a in sorted(dom[v]):
            val[v] = a
            trail = []
            if consistent_and_prune(v, trail):
                rec(nassigned + 1)
            for w, old in reversed(trail):
                dom[w] = old
            val[v] = None

    rec(0)
    return (out, vars_) if want == "list" else count


def rel(*strs):
    return {tuple(int(c) for c in s) for s in strs}
