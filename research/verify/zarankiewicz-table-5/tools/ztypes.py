"""Quad-free m x n with exactly r ones, split by column sizes AND row types (M2b).

Usage: python3 ztypes.py M N R [TIMEOUT] [PROCS]
For each admissible column-size multiset (zcols.multisets), a row's type is the
vector (t_s) counting how many columns of each size s contain that row. Since
any two rows share at most one column, a row of type t has
sum_s t_s (s - 1) <= m - 1 (the other rows it meets are distinct). The m row
types must sum, size by size, to s * k_s (k_s columns of size s). Every such
multiset of row types is a separate SAT case: columns are placed in size
blocks, rows in type blocks; inside each block rows (resp. columns) are
lexicographically non-increasing. Sorting rows inside row blocks and columns
inside column blocks each weakly increase the column-major reading of the
matrix and strictly increase it on any change, so a fixed point exists and the
symmetry breaking loses no matrix. Per row and size block, an exact
cardinality constraint fixes the type; column sizes are fixed likewise.
Output lines as in zcols.py: 'case ...' per SAT case and a final 'total'.
"""
import itertools
import multiprocessing as mp
import sys
import time

from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
from pysat.solvers import Cadical153

from zsat import comb2, lex_geq
from zcols import multisets


def row_type_multisets(m, sizes):
    blocks = sorted(set(sizes), reverse=True)
    k = {s: sizes.count(s) for s in blocks}
    target = tuple(s * k[s] for s in blocks)
    types = [t for t in itertools.product(*[range(k[s] + 1) for s in blocks])
             if sum(ti * (s - 1) for ti, s in zip(t, blocks)) <= m - 1]
    types.sort(reverse=True)
    # suffix maxima per block, and suffix minimal weighted load, for pruning
    nb = len(blocks)
    sufmax = [[0] * nb for _ in range(len(types) + 1)]
    for i in range(len(types) - 1, -1, -1):
        sufmax[i] = [max(a, b) for a, b in zip(sufmax[i + 1], types[i])]
    out = []

    def rec(i, left_rows, rem, acc):
        if left_rows == 0:
            if not any(rem):
                out.append(tuple(acc))
            return
        if i == len(types):
            return
        if any(ri > left_rows * mx for ri, mx in zip(rem, sufmax[i])):
            return
        t = types[i]
        maxc = left_rows
        for ti, ri in zip(t, rem):
            if ti:
                maxc = min(maxc, ri // ti)
        for c in range(maxc, -1, -1):
            nrem = tuple(ri - c * ti for ti, ri in zip(t, rem))
            acc.extend([t] * c)
            rec(i + 1, left_rows - c, nrem, acc)
            del acc[len(acc) - c:]

    rec(0, m, target, [])
    return blocks, out


def build(m, n, sizes, blocks, rtypes):
    pool = IDPool()
    x = [[pool.id(('x', i, j)) for j in range(n)] for i in range(m)]
    cls = []
    for i, i2 in itertools.combinations(range(m), 2):
        for j, j2 in itertools.combinations(range(n), 2):
            cls.append([-x[i][j], -x[i][j2], -x[i2][j], -x[i2][j2]])
    for i in range(m - 1):
        if rtypes[i] == rtypes[i + 1]:
            cls += lex_geq(pool, x[i], x[i + 1])
    cols = [[x[i][j] for i in range(m)] for j in range(n)]
    for j in range(n - 1):
        if sizes[j] == sizes[j + 1]:
            cls += lex_geq(pool, cols[j], cols[j + 1])

    def exact(lits, c):
        if c == 0:
            return [[-v] for v in lits]
        if c == len(lits):
            return [[v] for v in lits]
        return CardEnc.equals(lits, bound=c, vpool=pool,
                              encoding=EncType.totalizer).clauses

    for j in range(n):
        cls += exact(cols[j], sizes[j])
    for i in range(m):
        for bi, s in enumerate(blocks):
            js = [j for j in range(n) if sizes[j] == s]
            cls += exact([x[i][j] for j in js], rtypes[i][bi])
    return x, cls


def solve_case(args):
    m, n, sizes, blocks, rtypes = args
    t0 = time.time()
    x, cls = build(m, n, sizes, blocks, rtypes)
    with Cadical153(bootstrap_with=cls) as s:
        ok = s.solve()
        w = None
        if ok:
            model = set(v for v in s.get_model() if v > 0)
            w = '/'.join(''.join('1' if x[i][j] in model else '0'
                                 for j in range(n)) for i in range(m))
    return ('SAT' if ok else 'UNSAT'), time.time() - t0, w


def main():
    m, n, r = map(int, sys.argv[1:4])
    timeout = float(sys.argv[4]) if len(sys.argv) > 4 else 3600
    procs = int(sys.argv[5]) if len(sys.argv) > 5 else 4
    t0 = time.time()
    jobs = []
    for sizes in multisets(m, n, r):
        blocks, rts = row_type_multisets(m, list(sizes))
        for rt in rts:
            jobs.append((m, n, sizes, blocks, rt))
    verdicts, witness, maxsec = [], None, 0.0
    with mp.Pool(procs) as pool:
        it = pool.imap_unordered(solve_case, jobs)
        try:
            while True:
                left = max(1.0, timeout - (time.time() - t0))
                v, sec, w = it.next(left)
                verdicts.append(v)
                maxsec = max(maxsec, sec)
                if v == 'SAT':
                    witness = w
                    pool.terminate()
                    break
        except StopIteration:
            pass
        except mp.TimeoutError:
            pool.terminate()
    if 'SAT' in verdicts:
        tot = 'SAT'
    elif len(verdicts) == len(jobs) and all(v == 'UNSAT' for v in verdicts):
        tot = 'UNSAT'
    else:
        tot = 'OPEN'
    print('\t'.join(['total', str(m), str(n), str(r), tot,
                     f'{len(verdicts)}/{len(jobs)}', f'{time.time() - t0:.1f}',
                     witness or '-', f'max_case_s={maxsec:.1f}']), flush=True)


if __name__ == '__main__':
    main()
