"""Is there a quad-free m x n 0-1 matrix with exactly r ones?  (M2, split by column sizes)

Usage: python3 -I zcols.py M N R [TIMEOUT_PER_CASE]
Output (TSV, one line per column-size multiset, then a summary line):
  case  m n r sizes verdict seconds [witness]
  total m n r verdict cases seconds [witness]
verdict per case: SAT / UNSAT / TIMEOUT. The total is SAT if any case is SAT,
UNSAT if every case is UNSAT, otherwise OPEN.

Reasoning (recorded in README): r ones in some column-size multiset
c_1 >= ... >= c_n with sum r; every pair of rows lies in at most one column, so
sum C(c_j, 2) <= C(m, 2); only multisets meeting that are searched. Columns are
placed in non-increasing size order; rows are constrained lexicographically
non-increasing and the columns inside each equal-size block lexicographically
non-increasing. Alternately sorting rows and within-block columns weakly
increases the column-major reading of the matrix and strictly increases it on
any change, so a fixed point exists: the symmetry breaking loses no case.
Exact column sizes use PySAT's totaliser encoding; solver CaDiCaL 1.5.3.
"""
import itertools
import multiprocessing as mp
import sys
import time

from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
from pysat.solvers import Cadical153

from zsat import comb2, lex_geq


def multisets(m, n, r):
    """Non-increasing column sizes (each 0..m) of length n summing to r with
    sum C(c,2) <= C(m,2)."""
    cap = comb2(m)
    out = []

    def rec(prefix, left_sum, left_cols, maxc, pairs):
        if left_cols == 0:
            if left_sum == 0:
                out.append(tuple(prefix))
            return
        # minimal additional pairs if the rest is balanced
        for c in range(min(maxc, left_sum), -1, -1):
            if c * left_cols < left_sum:
                break
            rest_sum, rest_cols = left_sum - c, left_cols - 1
            if rest_cols:
                q, rr = divmod(rest_sum, rest_cols)
                if q > c or (q == c and rr):
                    continue
                minp = rr * comb2(q + 1) + (rest_cols - rr) * comb2(q)
            else:
                if rest_sum:
                    continue
                minp = 0
            if pairs + comb2(c) + minp > cap:
                continue
            prefix.append(c)
            rec(prefix, rest_sum, rest_cols, c, pairs + comb2(c))
            prefix.pop()

    rec([], r, n, m, 0)
    return out


def build(m, n, sizes):
    pool = IDPool()
    x = [[pool.id(('x', i, j)) for j in range(n)] for i in range(m)]
    cls = []
    for i, i2 in itertools.combinations(range(m), 2):
        for j, j2 in itertools.combinations(range(n), 2):
            cls.append([-x[i][j], -x[i][j2], -x[i2][j], -x[i2][j2]])
    for i in range(m - 1):
        cls += lex_geq(pool, x[i], x[i + 1])
    cols = [[x[i][j] for i in range(m)] for j in range(n)]
    for j in range(n - 1):
        if sizes[j] == sizes[j + 1]:
            cls += lex_geq(pool, cols[j], cols[j + 1])
    for j in range(n):
        c = sizes[j]
        if c == 0:
            cls += [[-v] for v in cols[j]]
        elif c == m:
            cls += [[v] for v in cols[j]]
        else:
            enc = CardEnc.equals(cols[j], bound=c, vpool=pool,
                                 encoding=EncType.totalizer)
            cls += enc.clauses
    return x, cls


def solve_case(args):
    m, n, sizes, timeout = args
    t0 = time.time()
    x, cls = build(m, n, sizes)
    with Cadical153(bootstrap_with=cls) as s:
        ok = s.solve()
        w = None
        if ok:
            model = set(v for v in s.get_model() if v > 0)
            w = '/'.join(''.join('1' if x[i][j] in model else '0'
                                 for j in range(n)) for i in range(m))
    return sizes, ('SAT' if ok else 'UNSAT'), time.time() - t0, w


def main():
    m, n, r = map(int, sys.argv[1:4])
    timeout = float(sys.argv[4]) if len(sys.argv) > 4 else 900
    procs = int(sys.argv[5]) if len(sys.argv) > 5 else 4
    t0 = time.time()
    cases = multisets(m, n, r)
    # most balanced (fewest pairs) first: likeliest to be satisfiable
    cases.sort(key=lambda s: sum(comb2(c) for c in s))
    verdicts = []
    witness = None
    with mp.Pool(procs) as pool:
        pend = [(s, pool.apply_async(solve_case, ((m, n, s, timeout),)))
                for s in cases]
        for s, res in pend:
            left = max(1.0, timeout - (time.time() - t0)) if timeout else None
            try:
                sizes, v, sec, w = res.get(left)
            except mp.TimeoutError:
                sizes, v, sec, w = s, 'TIMEOUT', float('nan'), None
            verdicts.append(v)
            print('\t'.join(['case', str(m), str(n), str(r),
                             ','.join(map(str, sizes)), v, f'{sec:.1f}']),
                  flush=True)
            if v == 'SAT':
                witness = w
                pool.terminate()
                break
    if 'SAT' in verdicts:
        tot = 'SAT'
    elif verdicts and all(v == 'UNSAT' for v in verdicts):
        tot = 'UNSAT'
    elif not cases:
        tot = 'UNSAT'  # no admissible multiset: the counting bound excludes r
    else:
        tot = 'OPEN'
    print('\t'.join(['total', str(m), str(n), str(r), tot, str(len(cases)),
                     f'{time.time() - t0:.1f}', witness or '-']), flush=True)


if __name__ == '__main__':
    main()
