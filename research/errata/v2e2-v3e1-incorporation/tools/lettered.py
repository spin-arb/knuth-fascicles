#!/usr/bin/env python3
"""List lettered named items (Algorithm/Program/Theorem/Lemma/Corollary X) in bug/amendment entry
bodies, with each row's unit, and whether next-edition Appendix C lists that letter in that unit.
Usage: lettered.py FILE(err2-2e|err3-1e) BODIES.tsv APPC.txt -> TSV (candidates for T1 reading)"""
import csv, glob, re, sys
f, bodies, appc = sys.argv[1:4]
B = dict(l.rstrip('\n').split('\t', 1) for l in open(bodies))
A = set()
for m in re.finditer(r'(Algorithm|Program|Theorem|Lemma|Corollary|De\s*nition|Subroutine)\s+([0-9.]+[0-9])([A-Z])', open(appc).read()):
    A.add((m.group(1).replace(' ', ''), m.group(2), m.group(3)))
KIND = r'(Algorithms?|Programs?|Theorems?|Lemmas?|Corollary)'
IT = re.compile(KIND + r'\s+(?:([0-9]+(?:\.[0-9]+)*)\s*)?([A-Z])\b')
rows = [r for p in sorted(glob.glob('inventory/errata/%s.ps.gz/*.tsv' % f))
        for r in csv.DictReader(open(p), delimiter='\t')]
print('id\tkind\tunit\titem\tin_appc\tbody')
for r in rows:
    if r['kind'] == 'plan':
        continue
    o = r['id'].split(':')[1]
    sec = r['unit'].split(':')[1] if ':' in r['unit'] else ''
    for m in IT.finditer(B[o]):
        k = m.group(1).rstrip('s')
        s = m.group(2) or sec
        if not re.match(r'^[0-9]', s or ''):
            s = '?'
        hit = any(a[1] == s and a[2] == m.group(3) for a in A) if s != '?' else None
        print('\t'.join([r['id'], r['kind'], r['unit'], '%s %s%s' % (k, s, m.group(3)),
                         {True: 'listed', False: 'absent', None: 'no-section'}[hit], B[o][:200]]))
