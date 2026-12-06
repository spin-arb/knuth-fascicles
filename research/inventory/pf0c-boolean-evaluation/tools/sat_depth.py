#!/usr/bin/env python3
"""Least depth among minimum-cost chains, for the 4-variable classes the enumeration of chains4.c
does not reach (C = 7), by SAT: is there a normal Boolean chain of r steps and depth <= d that
computes f? Encoding (ours): each step i selects an ordered pair j < k of earlier lines and a normal
binary operator (its truth values on 01, 10, 11), line values are tied to the 16 input rows, the last
step equals the normalized target, and depth(i) <= l is propagated to the selected operands.
Every satisfying assignment is decoded and executed; unsatisfiable answers rest on the solver.
Validated on classes the enumeration settles. Usage: sat_depth.py WORKDIR
"""
import sys, json, itertools
from pysat.solvers import Cadical153
from pysat.card import CardEnc

X = [0x00FF, 0x0F0F, 0x3333, 0x5555]


def chain_exists(f, r, dmax, n=4):
    top = [0]
    def new():
        top[0] += 1
        return top[0]
    rows = 1 << n
    bitx = [[(X[v] >> (rows - 1 - t)) & 1 for t in range(rows)] for v in range(n)]
    cl = []
    val = {}   # val[i][t] for steps i = n .. n+r-1
    sel = {}
    op = {}
    dep = {}
    for i in range(n, n + r):
        val[i] = [new() for _ in range(rows)]
        op[i] = {(p, q): new() for p, q in ((0, 1), (1, 0), (1, 1))}
        sel[i] = {(j, k): new() for j in range(i) for k in range(j + 1, i)}
        enc = CardEnc.equals(lits=list(sel[i].values()), bound=1, top_id=top[0])
        top[0] = max(top[0], enc.nv); cl += enc.clauses
        dep[i] = {l: new() for l in range(1, dmax + 1)}
    def lit(line, t, b):
        """clause literal saying line has value != b at row t (for implications), or None if fixed."""
        if line < n:
            return None if bitx[line][t] != b else False
        v = val[line][t]
        return -v if b else v
    for i in range(n, n + r):
        for (j, k), s in sel[i].items():
            for t in range(rows):
                for a, b in itertools.product((0, 1), repeat=2):
                    # s & line j = a & line k = b  ->  val_i[t] == op_i(a,b)
                    lj, lk = lit(j, t, a), lit(k, t, b)
                    if lj is None or lk is None:
                        continue  # premise false
                    pre = [-s] + [x for x in (lj, lk) if x is not False]
                    if (a, b) == (0, 0):
                        cl.append(pre + [-val[i][t]])
                    else:
                        o = op[i][(a, b)]
                        cl.append(pre + [-o, val[i][t]])
                        cl.append(pre + [o, -val[i][t]])
            # depth: s & dep_i<=l -> operands' depth <= l-1
            for l in range(1, dmax + 1):
                for m in (j, k):
                    if m >= n:
                        cl.append([-s, -dep[i][l]] + ([dep[m][l - 1]] if l - 1 >= 1 else []))
    last = n + r - 1
    for t in range(rows):
        cl.append([val[last][t]] if (f >> (rows - 1 - t)) & 1 else [-val[last][t]])
    cl.append([dep[last][dmax]])
    with Cadical153(bootstrap_with=cl) as s:
        if not s.solve():
            return None
        m = set(x for x in s.get_model() if x > 0)
    # decode and execute
    lines = list(X)
    steps = []
    for i in range(n, n + r):
        (j, k), = [jk for jk, v in sel[i].items() if v in m]
        tab = {(0, 0): 0, **{pq: int(v in m) for pq, v in op[i].items()}}
        a, b = lines[j], lines[k]
        res = 0
        for t in range(rows):
            if tab[((a >> t) & 1, (b >> t) & 1)]:
                res |= 1 << t
        lines.append(res); steps.append((j, k, tab))
    d = [0] * n
    for (j, k, _) in steps:
        d.append(1 + max(d[j], d[k]))
    assert lines[-1] == f and d[-1] <= dmax, 'decoded chain fails'
    return steps, d[-1]


def least_depth(f, r, lo, hi):
    for dd in range(lo, hi + 1):
        res = chain_exists(f, r, dd)
        if res:
            return dd, res[0]
    return None, None


def main():
    d = json.load(open(sys.argv[1] + '/n4.json'))
    C, D, rep, dac = d['C'], d['D'], d['rep'], d['depth_at_cost']
    reps = sorted(set(rep))
    # validation against the enumeration: some classes with C <= 6
    for r_ in [0x1798, 0x03dc, 0x017e, 0x0116 ^ 0, 0x1669 if C[0x1669] <= 6 else 0x0007]:
        if C[r_] > 6:
            continue
        got, _ = least_depth(r_, C[r_], D[r_], C[r_])
        no_shorter = chain_exists(r_, C[r_] - 1, C[r_] - 1) is None if C[r_] > 1 else True
        print('validate %04x: C=%d enumeration depth %d, SAT depth %d, no %d-step chain: %s' %
              (r_, C[r_], dac[r_][C[r_]], got, C[r_] - 1, no_shorter))
        assert got == dac[r_][C[r_]] and no_shorter
    out = []
    for r_ in reps:
        if C[r_] != 7:
            continue
        assert chain_exists(r_, 6, 6) is None  # cost really exceeds 6
        dd, steps = least_depth(r_, 7, D[r_], 7)
        out.append((r_, D[r_], dd))
        print('class %04x: C=7, D=%d, least depth of a 7-step chain %d' % (r_, D[r_], dd))
    worse = [o for o in out if o[2] > o[1]]
    print('C = 7 classes whose minimum-cost chains exceed minimum depth:', len(worse))
    json.dump(out, open(sys.argv[1] + '/sat_depth.json', 'w'))


if __name__ == '__main__':
    main()
