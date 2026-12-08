"""Check witnesses independently and compare computed Z with the draft and OEIS.

Usage: python3 compare.py RESULTS_TSV PRINTED_TSV OEIS_PIN OUT_TSV
OEIS_PIN is data/oeis-pin.tsv: A376167 (Z = z + 1, square array by antidiagonals,
n,k >= 2) and A001197 (diagonal Z(n,n), n >= 2), data fields as fetched.
"""
import csv
import sys
from itertools import combinations


def quad_free_ones(w):
    rows = w.split('/')
    sets = [frozenset(j for j, ch in enumerate(r) if ch == '1') for r in rows]
    for a, b in combinations(sets, 2):
        if len(a & b) >= 2:
            return None
    return sum(len(s) for s in sets), len(rows), len(rows[0])


def oeis_square(data):
    vals = list(map(int, data.split(',')))
    out, i, s = {}, 0, 4
    while i < len(vals):
        for n in range(2, s - 1):  # antidiagonal n + k = s, n = 2..s-2
            if i >= len(vals):
                break
            out[(n, s - n)] = vals[i]
            i += 1
        s += 1
    return out


def oeis_diag(data):
    vals = list(map(int, data.split(',')))
    return {(n, n): v for n, v in zip(range(2, 2 + len(vals)), vals)}


def main():
    res, printed, pin, out = sys.argv[1:5]
    pins = {r['id']: r['data'] for r in csv.DictReader(open(pin), delimiter='\t')}
    P = {(int(r['m']), int(r['n'])): int(r['printed'])
         for r in csv.DictReader(open(printed), delimiter='\t')}
    sq = oeis_square(pins['A376167'])
    dg = oeis_diag(pins['A001197'])
    rows = list(csv.DictReader(open(res), delimiter='\t'))
    with open(out, 'w') as f:
        f.write('m\tn\tprinted\tcomputed_Z\tstatus\twitness_check\tA376167\t'
                'A001197\tverdict\n')
        for r in sorted(rows, key=lambda r: (int(r['m']), int(r['n']))):
            m, n = int(r['m']), int(r['n'])
            wc = '-'
            if r['witness'] != '-':
                q = quad_free_ones(r['witness'])
                wc = ('fail' if q is None or q[1:] != (m, n)
                      or q[0] != int(r['sat_at']) else f'ok:{q[0]}')
            cz = r['computed_Z']
            a = sq.get((m, n), '-')
            b = dg.get((m, n), '-')
            if r['status'] != 'exact' or wc.startswith('fail'):
                v = 'infeasible within budget' if r['status'] != 'exact' else 'witness check failed'
            elif int(cz) == P[(m, n)]:
                v = 'agrees'
            else:
                v = 'disagrees'
            for ext in (a, b):
                if ext != '-' and cz != '-' and int(cz) != ext:
                    v += ';oeis-differs'
            f.write('\t'.join(map(str, [m, n, P[(m, n)], cz, r['status'], wc,
                                        a, b, v])) + '\n')


if __name__ == '__main__':
    main()
