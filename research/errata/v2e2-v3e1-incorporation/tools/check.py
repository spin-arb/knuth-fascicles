#!/usr/bin/env python3
"""Independent check of the incorporation change (written separately from apply.py).
Compares every err2-2e and err3-1e row file with BASE (git show), cell by cell.
Usage (repo root): check.py BASE   (e.g. origin/master)"""
import csv, io, subprocess, sys, os
base = sys.argv[1]
D = 'research/errata/v2e2-v3e1-incorporation/'
NOTE = "Knuth's catalogue note: taocp.html lists this file as the main changes between the 2nd and 3rd editions"
t1 = {r['row']: r for r in csv.DictReader(open(D + 'data/t1.tsv'), delimiter='\t')}
ch = {r['id']: r for r in csv.DictReader(open(D + 'data/changes.tsv'), delimiter='\t')}
probs, n = [], 0
def table(text):
    return list(csv.reader(io.StringIO(text), delimiter='\t'))
for src in ('err2-2e.ps.gz', 'err3-1e.ps.gz'):
    d = 'inventory/errata/' + src
    names = subprocess.run(['git', 'ls-tree', '--name-only', base + ':' + d], capture_output=True,
                           text=True, check=True).stdout.split()
    if sorted(names) != sorted(os.listdir(d)):
        probs.append('file set differs in ' + d)
    for nm in names:
        old = table(subprocess.run(['git', 'show', '%s:%s/%s' % (base, d, nm)], capture_output=True,
                                   text=True, check=True).stdout)
        new = table(open('%s/%s' % (d, nm)).read())
        if len(old) != len(new) or old[0] != new[0]:
            probs.append('shape %s/%s' % (d, nm)); continue
        inc = old[0].index('incorporated'); kind = old[0].index('kind')
        for o, w in zip(old[1:], new[1:]):
            for i, (a, b) in enumerate(zip(o, w)):
                if a == b:
                    continue
                if i != inc:
                    probs.append('%s field %s changed' % (o[0], old[0][i])); continue
                n += 1
                if src != 'err2-2e.ps.gz': probs.append('%s: err3-1e must not change' % o[0])
                if a != 'unknown' or o[kind] not in ('bug', 'amendment'):
                    probs.append('%s: changed a %s row whose value was %r' % (o[0], o[kind], a))
                if o[0] in t1 and t1[o[0]]['outcome'] == 'listed':
                    if 'Appendix C' not in b:
                        probs.append('%s: T1 value' % o[0])
                elif not (b.startswith('v2 3rd ed. (') and NOTE in b and 'not checked row by row' in b):
                    probs.append('%s: R1 value %r' % (o[0], b))
                if ch.get(o[0], {}).get('incorporated') != b:
                    probs.append('%s: not as in changes.tsv' % o[0])
            if o[0] in ch and o[inc] == w[inc]:
                probs.append('%s listed in changes.tsv but unchanged' % o[0])
            if w[kind] in ('bug', 'amendment') and src == 'err2-2e.ps.gz' and w[inc] == 'unknown':
                probs.append('%s: bug/amendment left unknown' % o[0])
if n != len(ch): probs.append('changed %d, changes.tsv %d' % (n, len(ch)))
print('changed cells:', n)
for p in probs: print('PROBLEM', p)
print(len(probs), 'problems')
