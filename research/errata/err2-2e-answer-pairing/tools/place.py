"""Anchors, T1 and rule S/P placement for err2-2e answer-page rows (frozen rule, LOG.md 08:15Z).

Reads the committed rows, data/pairs.tsv (A1) and data/provisional.tsv (rule P decisions, made by
reading), writes data/anchors.tsv and data/changes.tsv, and with --apply rewrites the rows."""
import csv, glob, re, sys, os
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROWS = 'inventory/errata/err2-2e.ps.gz'
CONTENTS = 'research/errata/archival-edition-changes/data/contents-v2e2.tsv'
FIELDS = ['id', 'printed_key', 'kind', 'date', 'work', 'page', 'location', 'unit', 'item', 'nature',
          'concepts', 'incorporated', 'standing', 'summary']

def tsv(p): return list(csv.DictReader(open(p), delimiter='\t'))
def load_rows():
    files = {}
    for f in sorted(glob.glob(ROWS + '/*.tsv')):
        files[f] = tsv(f)
    return files
def section_order():
    secs = [r['unit'] for r in tsv(CONTENTS) if r['unit'][0].isdigit()]
    return {s: i for i, s in enumerate(secs)}

def anchors(rows):
    a = []
    for p in tsv(os.path.join(HERE, 'data/pairs.tsv')):
        a.append((int(p['answer_page']), p['section'], p['answer_row'], 'A1 pair with ' + p['text_row']))
    for r in rows:
        if r['page'].isdigit() and 516 <= int(r['page']) <= 658 and r['unit'] not in ('v2e2:answers',):
            a.append((int(r['page']), r['unit'].split(':')[1], r['id'], 'A2 names its section'))
    return sorted(a, key=lambda x: (x[0], x[2]))

def t1(anch, order):
    bad = set()
    for i, x in enumerate(anch):
        for y in anch[i + 1:]:
            if y[0] > x[0] and order[y[1]] < order[x[1]]:
                bad |= {x[2], y[2]}
    return bad

def rule_s(page, anch, order):
    """Section S if anchors of S lie at pages a < page < b and no other section's anchor is on [a, b]
    (strict interior: an end page may also carry a neighbouring section's answers; LOG 09:20Z)."""
    hits = []
    for s in {t for _, t, _, _ in anch}:
        ps = [p for p, t, _, _ in anch if t == s]
        lo = [p for p in ps if p < page]; hi = [p for p in ps if p > page]
        if not lo or not hi: continue
        a, b = max(lo), min(hi)
        if any(a <= p <= b and t != s for p, t, _, _ in anch): continue
        hits.append(s)
    return hits[0] if len(hits) == 1 else None

def candidates(page, anch, order):
    """Sections from the latest anchored before the page to the earliest anchored after it."""
    inv = sorted(order, key=order.get)
    before = [order[t] for p, t, _, _ in anch if p < page]
    after = [order[t] for p, t, _, _ in anch if p > page]
    lo = max(before) if before else 0; hi = min(after) if after else len(inv) - 1
    return inv[lo:hi + 1]

def main(apply=False):
    files = load_rows(); rows = [r for f in files.values() for r in f]
    order = section_order()
    anch = anchors(rows); bad = t1(anch, order)
    use = [x for x in anch if x[2] not in bad]
    prov = {p['row']: p for p in tsv(os.path.join(HERE, 'data/provisional.tsv'))}
    with open(os.path.join(HERE, 'data/anchors.tsv'), 'w') as fh:
        w = csv.writer(fh, delimiter='\t', lineterminator='\n')
        w.writerow(['page', 'section', 'row', 'evidence', 'used'])
        for x in anch: w.writerow([x[0], x[1], x[2], x[3], 'no (T1 violation)' if x[2] in bad else 'yes'])
    anchor_sec = {x[2]: x[1] for x in use}
    changes = []
    for r in rows:
        if not (r['page'].isdigit() and 516 <= int(r['page']) <= 658): continue
        if r['unit'] != 'v2e2:answers': continue
        p = int(r['page']); s = anchor_sec.get(r['id']); how = 'anchor' if s else None
        if not s:
            s = rule_s(p, use, order); how = 'rule S' if s else None
        standing = 'observed'
        if not s and r['id'] in prov:
            d = prov[r['id']]; s = d['section']; how = 'rule P'; standing = 'provisional'
            assert s in candidates(p, use, order), (r['id'], s, candidates(p, use, order))
        if not s: continue
        m = re.search(r':ans-(\d+)$', r['item'])
        item = f'v2e2:{s}:ans-{m.group(1)}' if m else r['item']
        changes.append((r['id'], r['unit'], f'v2e2:{s}', r['item'], item, r['standing'], standing, how))
    with open(os.path.join(HERE, 'data/changes.tsv'), 'w') as fh:
        w = csv.writer(fh, delimiter='\t', lineterminator='\n')
        w.writerow(['id', 'unit_before', 'unit_after', 'item_before', 'item_after', 'standing_before', 'standing_after', 'basis'])
        for c in changes: w.writerow(c)
    print(f'anchors {len(anch)} (T1 violations {len(bad)}: {sorted(bad)}), sections anchored {len({x[1] for x in use})}')
    from collections import Counter
    print('placed', len(changes), Counter(c[7] for c in changes))
    inc = {r['row']: r['incorporated'] for r in tsv(os.path.join(HERE, 'data/incorporation.tsv'))}
    byid = {r['id']: r for r in rows}
    for k in inc: assert byid[k]['incorporated'] == 'unknown', k
    print('incorporation decided', len(inc))
    if apply:
        ch = {c[0]: c for c in changes}
        for f, rs in files.items():
            for r in rs:
                if r['id'] in ch:
                    c = ch[r['id']]; r['unit'], r['item'], r['standing'] = c[2], c[4], c[6]
                if r['id'] in inc: r['incorporated'] = inc[r['id']]
            with open(f, 'w') as fh:
                w = csv.DictWriter(fh, FIELDS, delimiter='\t', lineterminator='\n'); w.writeheader(); w.writerows(rs)
    return changes, use, order

if __name__ == '__main__':
    main('--apply' in sys.argv)
