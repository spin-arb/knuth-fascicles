#!/usr/bin/env python3
"""Part C: 4B page minus printed-fascicle page, per section and region.

Usage: python3 -I compose.py REPO_ROOT OUT_TSV
(1) From #84's items.tsv joined to the integrated v4f5/v4f6 sidecars (inventory/units/v4f5,
    v4f6: a separate investigation's printed pages), not to items.tsv's own fascicle_page column.
(2) A draft-free route: err4b and err4f5/err4f6 entries naming the same exercise or answer whose
    normalised replacement text agrees (difflib ratio >= 0.8).
"""
import csv, difflib, re, sys
from collections import Counter, defaultdict
from pathlib import Path

CLAIM = {('mpr', 'text'): 0, ('7.2.2', 'text'): 2, ('7.2.2.1', 'text'): 2, ('7.2.2.2', 'text'): 184,
         ('mpr', 'answers'): 188, ('7.2.2', 'answers'): 192, ('7.2.2.1', 'answers'): 192,
         ('7.2.2.2', 'answers'): 364}

def first(p):
    p = p.split('-')[0]
    return int(p) if p.isdigit() else None

def sidecars(root):
    pages = {}
    for work in ('v4f5', 'v4f6'):
        for fn in (root / 'inventory/units' / work).glob('*.exercises.tsv'):
            sec = fn.name.split('.exercises')[0]
            for r in csv.DictReader(open(fn), delimiter='\t'):
                n = r['n']
                pages[(sec, 'ex', n)] = (work, r['page'])
                pages[(sec, 'ans', n)] = (work, r['answer_page'])
    return pages

HEAD = re.compile(r'^\\(bugonpage|amendpage|improvepage|planforpage)\s+(\S+)\s*(.*)$')

def entries(path, prefix):
    out, cur = [], None
    for line in Path(path).read_text(encoding='latin-1').splitlines():
        m = HEAD.match(line)
        if m:
            k = re.match(rf'a?{prefix}\.(\d+)', m.group(2))
            cur = dict(page=int(k.group(1)) if k else None, rest=m.group(3), body=[])
            out.append(cur)
        elif cur is not None:
            cur['body'].append(line)
    for e in out:
        r = re.sub(r'[{}$]', '', e['rest'])
        m = re.search(r'\banswers? (\d+)', r) or re.search(r'\bexercises? (\d+)', r)
        e['item'] = (('ans' if 'answer' in m.group(0) else 'ex'), m.group(1)) if m else None
        e['norm'] = re.sub(r'\s+', ' ', re.sub(r'\\[a-zA-Z]+|[{}$~\\]', ' ', ' '.join(e['body']))).strip()
    return [e for e in out if e['page'] and e['item'] and len(e['norm']) > 40]

def main(root, out):
    root = Path(root)
    side = sidecars(root)
    diffs, rows = defaultdict(Counter), []
    for r in csv.DictReader(open(root / 'research/inventory/v4b-printed-units/data/items.tsv'), delimiter='\t'):
        if r['kind'] not in ('exercise', 'answer'):
            continue
        sec = r['v4b_item'].split(':')[1]
        kind, n = r['draft_item'].rsplit(':', 1)[1].split('-', 1)
        hit = side.get((sec, kind, n))
        p4b, pf = first(r['printed_page']), first(hit[1]) if hit else None
        if p4b is None or pf is None:
            continue
        d = p4b - pf
        unk = 'exact page unknown' in r['basis']
        diffs[(sec, r['region'], unk)][d] += 1
        if d != CLAIM[(sec, r['region'])]:
            rows.append([r['v4b_item'], r['region'], r['printed_page'], hit[0], hit[1], d, r['standing'], r['basis']])
    print('(1) items.tsv vs integrated v4f5/v4f6 sidecars: diff counts per section, region, basis-unknown')
    for k in sorted(diffs):
        print('  ', k, dict(diffs[k]), 'claimed', CLAIM[(k[0], k[1])])
    # (2) draft-free route
    e4b = entries(root / 'sources/knuth/errata/err4b.textxt', '4b')
    pairs = []
    for fx, pre in (('err4f5.textxt', '4f5'), ('err4f6.textxt', '4f6')):
        for ef in entries(root / 'sources/knuth/errata' / fx, pre):
            for eb in e4b:
                if eb['item'] == ef['item']:
                    ratio = difflib.SequenceMatcher(None, eb['norm'][:600], ef['norm'][:600]).ratio()
                    if ratio >= 0.8:
                        pairs.append((fx, eb['item'], eb['page'], ef['page'], eb['page'] - ef['page'], round(ratio, 2)))
    print('(2) err4b x err4f5/err4f6 same-item, same-text pairs:', len(pairs))
    for p in pairs:
        print('  ', p)
    with open(out, 'w', newline='') as f:
        w = csv.writer(f, delimiter='\t', lineterminator='\n')
        w.writerow(['v4b_item', 'region', 'printed_page', 'fascicle', 'fascicle_page', 'diff', 'standing', 'basis'])
        w.writerows(rows)
        w.writerow([])
        w.writerow(['pair_file', 'item', 'page_4b', 'page_fascicle', 'diff', 'ratio'])
        for p in pairs:
            w.writerow([p[0], '-'.join(p[1]), *p[2:]])

if __name__ == '__main__':
    main(*sys.argv[1:])
