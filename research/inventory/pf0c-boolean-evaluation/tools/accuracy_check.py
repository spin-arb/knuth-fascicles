#!/usr/bin/env python3
"""Re-check the unit record's locators against the text layer: each subsection title, algorithm,
theorem, figure and table must appear on the page the record gives (pre-integration sample rule of
the fascicle-inventory stop test). Usage: accuracy_check.py TEXT.txt UNIT.toml
"""
import sys, tomllib, re


def main():
    pages = open(sys.argv[1]).read().split('\f')
    u = tomllib.load(open(sys.argv[2], 'rb'))
    text = lambda p: re.sub(r'\s+', ' ', pages[int(p) + 5])
    probes = []
    for s in u['subsections']:
        key = s['title'].lstrip('*').split(',')[0].split(' and ')[0]
        if key.startswith('Section heading'):
            key = 'Boolean Evaluation'
        probes.append((s['title'], s['page'], key))
    for a in u['algorithms']:
        p = a['page'].split('-')[0]
        probes.append((a['label'], p, a['steps'].split(',')[0] + '. ['))
    for t in u['theorems']:
        probes.append((t['label'], t['page'], t['label'] + '.'))
    for f in u['figures']:
        probes.append((f['id'], f['page'], 'Fig. ' + f['id'].split('-')[-1] + '.'))
    for t in u['tables']:
        probes.append((t['id'], t['page'], 'Table ' + t['id'].split('-')[-1]))
    bad = 0
    for label, page, key in probes:
        ok = key.replace(' ', '').lower() in text(page).replace(' ', '').lower()
        bad += not ok
        print('ok  ' if ok else 'MISS', label, 'p.%s' % page, repr(key))
    print(len(probes), 'probes,', bad, 'misses')


if __name__ == '__main__':
    main()
