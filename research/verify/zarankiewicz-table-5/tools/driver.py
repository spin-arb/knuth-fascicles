"""Settle every Table 5 entry: SAT at r = claimed maximum, UNSAT at r + 1.

Usage: python3 driver.py PRINTED_TSV OUT_TSV TIMEOUT_PER_CALL
Appends to OUT_TSV (resumable: pairs already present are skipped).
Columns: m n printed counting_upper sat_at sat_verdict unsat_at unsat_verdict
         computed_max computed_Z status seconds witness
"""
import csv
import os
import subprocess
import sys
import time

from zsat import counting_upper

HERE = os.path.dirname(os.path.abspath(__file__))


def call(m, n, r, timeout):
    if r <= 0:
        return 'SAT', '-'
    out = subprocess.run([sys.executable, os.path.join(HERE, 'zcols.py'),
                          str(m), str(n), str(r), str(timeout)],
                         capture_output=True, text=True).stdout
    tot = [l for l in out.splitlines() if l.startswith('total')][-1].split('\t')
    return tot[4], tot[7]


def main():
    src, dst, timeout = sys.argv[1], sys.argv[2], float(sys.argv[3])
    rows = list(csv.DictReader(open(src), delimiter='\t'))
    done = set()
    if os.path.exists(dst):
        for r in csv.DictReader(open(dst), delimiter='\t'):
            done.add((int(r['m']), int(r['n'])))
    else:
        with open(dst, 'w') as f:
            f.write('m\tn\tprinted\tcounting_upper\tsat_at\tsat_verdict\t'
                    'unsat_at\tunsat_verdict\tcomputed_max\tcomputed_Z\tstatus\t'
                    'seconds\twitness\n')
    rows.sort(key=lambda r: (int(r['m']) + int(r['n']), int(r['m'])))
    for row in rows:
        m, n, p = int(row['m']), int(row['n']), int(row['printed'])
        if (m, n) in done:
            continue
        t0 = time.time()
        up = counting_upper(m, n)
        r = min(p - 1, up)
        witness = '-'
        # descend until SAT (only needed if the claimed maximum fails)
        while True:
            v, w = call(m, n, r, timeout)
            if v != 'UNSAT':
                break
            r -= 1
        sat_at, sat_v = r, v
        if v == 'SAT':
            witness = w
        if r + 1 > up:
            unsat_at, unsat_v = r + 1, 'UNSAT(counting)'
        else:
            unsat_at = r + 1
            unsat_v, _ = call(m, n, r + 1, timeout)
        if sat_v == 'SAT' and unsat_v.startswith('UNSAT'):
            status, cmax = 'exact', r
        else:
            status, cmax = 'open', '-'
        cz = cmax + 1 if status == 'exact' else '-'
        with open(dst, 'a') as f:
            f.write('\t'.join(map(str, [m, n, p, up, sat_at, sat_v, unsat_at,
                                        unsat_v, cmax, cz, status,
                                        f'{time.time() - t0:.1f}', witness]))
                    + '\n')
        print(m, n, p, cz, status, f'{time.time() - t0:.1f}', flush=True)


if __name__ == '__main__':
    main()
