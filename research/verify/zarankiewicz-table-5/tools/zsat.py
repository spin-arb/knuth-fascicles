"""Exact maximum of quad-free m x n 0-1 matrices by bounds + SAT (M1/M2).

Usage: python3 -I zsat.py M N [TIMEOUT_SECONDS]
Prints one TSV line: m n counting_upper best_lower proven_max status seconds witness
  status: exact (lower == proven upper), open (bounds differ after timeout)
  witness: the best matrix found, rows as 0/1 strings joined by '/'.

Independent of Knuth's programs: PySAT (CaDiCaL 1.5.3), totaliser cardinality
encoding, doubly-lexical symmetry breaking (rows and columns both
lexicographically non-increasing, which every 0-1 matrix admits after a row
and column permutation: Lubiw 1987).
"""
import itertools
import sys
import time

from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
from pysat.solvers import Cadical153


def comb2(k):
    return k * (k - 1) // 2


def balanced_pairs(total, parts):
    q, r = divmod(total, parts)
    return r * comb2(q + 1) + (parts - r) * comb2(q)


def counting_upper(m, n):
    """Largest r allowed by double counting pairs in both directions."""
    r = 0
    while (balanced_pairs(r + 1, n) <= comb2(m)
           and balanced_pairs(r + 1, m) <= comb2(n)):
        r += 1
    return r


def lex_geq(pool, a, b):
    """Clauses for the bit vector a >=lex b (index 0 most significant)."""
    cls = []
    # e[k]: a[0..k-1] == b[0..k-1]; e[0] is true.
    prev = None
    for k in range(len(a)):
        # if prefix equal then a[k] >= b[k], i.e. not(b[k] and not a[k])
        if prev is None:
            cls.append([a[k], -b[k]])
        else:
            cls.append([-prev, a[k], -b[k]])
        if k == len(a) - 1:
            break
        e = pool.id(('eq', id(a), id(b), k))
        # e -> prefix equal through k:  e -> prev, e -> (a[k] == b[k])
        if prev is not None:
            cls.append([-e, prev])
        cls.append([-e, a[k], -b[k]])
        cls.append([-e, -a[k], b[k]])
        # prefix equal through k -> e (needed so the constraint bites)
        base = [] if prev is None else [-prev]
        cls.append(base + [-a[k], -b[k], e])
        cls.append(base + [a[k], b[k], e])
        prev = e
    return cls


def build(m, n, r, symmetry=True):
    pool = IDPool()
    x = [[pool.id(('x', i, j)) for j in range(n)] for i in range(m)]
    cls = []
    for i, i2 in itertools.combinations(range(m), 2):
        for j, j2 in itertools.combinations(range(n), 2):
            cls.append([-x[i][j], -x[i][j2], -x[i2][j], -x[i2][j2]])
    if symmetry:
        for i in range(m - 1):
            cls += lex_geq(pool, x[i], x[i + 1])
        cols = [[x[i][j] for i in range(m)] for j in range(n)]
        for j in range(n - 1):
            cls += lex_geq(pool, cols[j], cols[j + 1])
    lits = [v for row in x for v in row]
    card = CardEnc.atleast(lits, bound=r, vpool=pool, encoding=EncType.totalizer)
    cls += card.clauses
    return x, cls


def solve(m, n, r, timeout):
    x, cls = build(m, n, r)
    with Cadical153(bootstrap_with=cls) as s:
        # CaDiCaL in PySAT has no native time limit; run in a worker process
        ok = s.solve()
        if ok:
            model = set(v for v in s.get_model() if v > 0)
            return True, ['' .join('1' if x[i][j] in model else '0'
                                   for j in range(n)) for i in range(m)]
        return False, None


def run_with_timeout(m, n, r, timeout):
    import multiprocessing as mp
    q = mp.Queue()

    def work():
        q.put(solve(m, n, r, timeout))

    p = mp.Process(target=work)
    p.start()
    p.join(timeout)
    if p.is_alive():
        p.terminate()
        p.join()
        return None, None
    return q.get()


def main():
    m, n = int(sys.argv[1]), int(sys.argv[2])
    timeout = float(sys.argv[3]) if len(sys.argv) > 3 else 600
    t0 = time.time()
    up = counting_upper(m, n)
    lower, witness, proven_up = 0, None, up
    r = up
    # Descend from the counting bound: first SAT is the maximum once every
    # value above it is UNSAT.
    status = 'exact'
    while r > 0:
        left = timeout - (time.time() - t0)
        if left <= 0:
            status = 'open'
            break
        ok, w = run_with_timeout(m, n, r, left)
        if ok is None:
            status = 'open'
            break
        if ok:
            lower, witness = r, w
            break
        proven_up = r - 1
        r -= 1
    if status == 'open':
        # try to find a construction cheaply for the record
        pass
    print('\t'.join(map(str, [m, n, up, lower, proven_up,
                              'exact' if lower == proven_up else 'open',
                              f'{time.time() - t0:.1f}',
                              '/'.join(witness) if witness else '-'])),
          flush=True)


if __name__ == '__main__':
    main()
