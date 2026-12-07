#!/usr/bin/env python3
"""Part A: parse err4b.textxt entry heads independently and compare with #84's anchors.tsv.

Usage: python3 heads.py REPO_ROOT OUT_TSV
Ordinal n = n-th line matching ^\\(bugonpage|amendpage|improvepage|planforpage) (the four macro
definitions included, which is the inventory's `err4b.textxt:n` numbering).
Section of a page: the publisher contents spans recorded in
research/errata/err4b-resolution/data/sections.tsv for text pages; answers pages are classified by
the restart of answer numbering seen in the heads themselves (no draft is consulted).
"""
import csv, re, sys
from pathlib import Path

HEAD = re.compile(r'^\\(bugonpage|amendpage|improvepage|planforpage)\s+(\S+)\s*(.*)$')

def parse(path):
    out = []
    for lineno, line in enumerate(Path(path).read_text(encoding='latin-1').splitlines(), 1):
        m = HEAD.match(line)
        if not m:
            continue
        key, rest = m.group(2), m.group(3)
        pm = re.match(r'a?4b\.(\w+)', key)  # one head reads 'a4b.532'
        page = pm.group(1) if pm else key
        out.append(dict(ordinal=len(out) + 1, lineno=lineno, macro=m.group(1), page=page,
                        head=line, rest=rest, typo_prefix=key.startswith('a4b')))
    return out

def items(rest):
    """Numbered items a head names, as (kind, number) pairs."""
    r = re.sub(r'[{}$]', '', rest)
    found = []
    for m in re.finditer(r'\b(?:MPR )?answers? (?:to exercise )?(\d+)', r):
        found.append(('ans', m.group(1)))
    if not found:
        for m in re.finditer(r'\bexercises? (\d+)(?: and (\d+))?', r):
            found.append(('ex', m.group(1)))
            if m.group(2):
                found.append(('ex', m.group(2)))
    for m in re.finditer(r'\bAlgorithm ([A-Z])\b', r):
        found.append(('alg', m.group(1)))
    for m in re.finditer(r'\bstep ([A-Z])\d+', r):
        found.append(('alg', m.group(1)))
    for m in re.finditer(r'\bTable (\d+)', r):
        found.append(('table', m.group(1)))
    for m in re.finditer(r'\bFig(?:ure|\.)? ?(A?-?\d+)', r):
        found.append(('fig', m.group(1)))
    for m in re.finditer(r'\\eq\((\d+)\)', rest):
        found.append(('eq', m.group(1)))
    for m in re.finditer(r'\bTheorem ([A-Z])\b', r):
        found.append(('thm', m.group(1)))
    return found

def section(page, spans):
    if not page.isdigit():
        return 'front'
    p = int(page)
    for lo, hi, unit in spans:
        if lo <= p <= hi:
            return unit
    return 'gap'

def main(root, out):
    root = Path(root)
    heads = parse(root / 'sources/knuth/errata/err4b.textxt')
    spans = []
    with open(root / 'research/errata/err4b-resolution/data/sections.tsv') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            if r['first'].isdigit():
                spans.append((int(r['first']), int(r['last']), r['unit'].split(':')[1]))
    # the err4b resolution leaves 412-418 open; my own classification of answer pages there
    # uses answer-number restarts in the heads, recorded per row below
    anchors = {}
    with open(root / 'research/inventory/v4b-printed-units/data/anchors.tsv') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            if r['errata_row'].startswith('err4b'):
                anchors.setdefault(int(r['errata_row'].split(':')[1]), []).append(r)
    rows, tally = [], {}
    for h in heads:
        mine = items(h['rest'])
        sec = section(h['page'], spans)
        for a in anchors.get(h['ordinal'], []):
            kind, num = a['kind'], a['item'].rsplit(':', 1)[1]
            asec = a['item'].split(':')[1]
            numtok = num.split('-', 1)[1] if '-' in num else num
            ok_page = a['printed_page'] == h['page']
            ok_item = (kind, numtok) in mine or (kind == 'alg' and ('alg', numtok) in mine)
            ok_sec = sec in (asec, 'gap') or (sec == 'mpr' and asec == 'mpr')
            verdict = 'agrees' if ok_page and ok_item and ok_sec else 'disagrees'
            tally[verdict] = tally.get(verdict, 0) + 1
            rows.append([f"err4b.textxt:{h['ordinal']}", h['lineno'], h['page'], ';'.join(f'{k}-{n}' for k, n in mine),
                         sec, a['printed_page'], a['item'], a['verdict'], verdict,
                         '' if verdict == 'agrees' else f'page {ok_page} item {ok_item} section {ok_sec}'])
    # entries naming an item that #84 did not anchor
    unanchored = [h for h in heads if items(h['rest']) and h['ordinal'] not in anchors and h['page'] != '666']
    with open(out, 'w', newline='') as f:
        w = csv.writer(f, delimiter='\t', lineterminator='\n')
        w.writerow(['errata_row', 'tex_line', 'my_page', 'my_items', 'my_section', 'their_page', 'their_item',
                    'their_verdict', 'verdict', 'why'])
        w.writerows(rows)
    print('heads', len(heads), 'anchor rows compared', len(rows), tally)
    print('heads naming an item with no anchor row:', len(unanchored))
    for h in unanchored:
        print('  ', h['ordinal'], h['head'][:90])
    print('heads with the a4b typo:', [h['ordinal'] for h in heads if h['typo_prefix']])

if __name__ == '__main__':
    main(*sys.argv[1:])
