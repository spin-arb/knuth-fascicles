#!/usr/bin/env python3
"""Part B: a seeded sample of #84's items.tsv, each located in my own rendering of the draft.

Usage: python3 -I sample_items.py REPO_ROOT RENDER_DIR OUT_TSV
RENDER_DIR holds fasc5a/5b/5c/6a.txt (pdftotext -layout of the gs pdfwrite rendering) and
fasc*.raw.txt (pdftotext without -layout), made from the registry-digest-checked .ps.gz.
Draft folio = PDF page - 6/5/6/8 (pf5a/5b/5c/6a); checked below against each page's printed folio.
"""
import csv, random, re, sys
from pathlib import Path

DRAFT = {'pf5a': ('fasc5a', 6), 'pf5b': ('fasc5b', 5), 'pf5c': ('fasc5c', 6), 'pf6a': ('fasc6a', 8)}
SECTION = {'pf5a': 'mpr', 'pf5b': '7.2.2', 'pf5c': '7.2.2.1', 'pf6a': '7.2.2.2'}
KINDS = {'exercise', 'answer', 'algorithm', 'theorem', 'figure', 'table'}

def pages(render, name, raw=False):
    t = (Path(render) / f"{name}{'.raw' if raw else ''}.txt").read_text(errors='replace')
    return t.split('\f')

def folio_ok(page_text, folio):
    lines = [l for l in page_text.splitlines() if l.strip()]
    if not lines:
        return False
    first, last = lines[0], lines[-1]
    return bool(re.match(rf'\s*{folio}\b', first) or re.search(rf'\b{folio}\s*$', first)
                or re.fullmatch(rf'\s*{folio}\s*', last))

def patterns(kind, label):
    if kind in ('exercise', 'answer'):
        n = label.split('-', 1)[1]
        # exercise/answer number at the head of a line, after an optional rating/marker
        return [rf'^\s*(?:[▶x]\s*)?{re.escape(n)}\.\s+(?:\[|\S)']
    if kind == 'algorithm':
        a = label.split('-', 1)[1].rstrip('*')
        return [rf'Algorithm {re.escape(a)}\*?\s*\(', rf'^\s*{re.escape(a)}1\.\s*\[']
    if kind == 'theorem':
        t = label.split('-', 1)[1]
        word = 'Corollary' if label.startswith('cor') else 'Lemma' if label.startswith('lem') else 'Theorem'
        return [rf'\b{word} {re.escape(t)}\.']
    if kind == 'figure':
        f = label.split('-', 1)[1]
        return [rf'\bFig\.\s*{re.escape(f)}\.']
    if kind == 'table':
        t = label.split('-', 1)[1]
        return [rf'^\s*Table {re.escape(t)}\s*$', rf'^\s*Table {re.escape(t)}\s{{2,}}']
    return []

def find(pgs, off, kind, label, lo, hi):
    hits = []
    for folio in range(lo, hi + 1):
        idx = folio + off - 1
        if not (0 <= idx < len(pgs)):
            continue
        for pat in patterns(kind, label):
            if re.search(pat, pgs[idx], re.M):
                hits.append(folio)
                break
    return hits

def main(root, render, out):
    root = Path(root)
    segs = {}
    with open(root / 'research/inventory/v4b-printed-units/data/segments.tsv') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            segs.setdefault((r['draft'], r['region']), []).append(r)
    rows = list(csv.DictReader(open(root / 'research/inventory/v4b-printed-units/data/items.tsv'), delimiter='\t'))
    strata = {}
    for r in rows:
        if r['kind'] in KINDS:
            strata.setdefault((r['draft'], r['region']), []).append(r)
    random.seed(20261207)
    sample = []
    for key in sorted(strata):
        sample += random.sample(strata[key], min(5, len(strata[key])))
    out_rows, tally = [], {}
    cache = {}
    for r in sample:
        name, off = DRAFT[r['draft']]
        if name not in cache:
            cache[name] = (pages(render, name), pages(render, name, raw=True))
        lay, raw = cache[name]
        label = r['draft_item'].rsplit(':', 1)[1]
        dp = r['draft_page']
        dlo, dhi = (int(x) for x in (dp.split('-') + [dp])[:2])
        # where is the item? search the whole region's folios in both extractions
        region_lo = min(int(s['dlo']) for s in segs[(r['draft'], r['region'])]) - 3
        region_hi = max(int(s['dhi']) for s in segs[(r['draft'], r['region'])]) + 8
        hits = sorted(set(find(lay, off, r['kind'], label, max(1, region_lo), region_hi)
                          + find(raw, off, r['kind'], label, max(1, region_lo), region_hi)))
        on_page = any(dlo <= h <= dhi for h in hits)
        folio_check = folio_ok(lay[dlo + off - 1], dlo)
        # printed page from the segment containing the draft page
        pred = None
        for s in segs[(r['draft'], r['region'])]:
            if int(s['dlo']) <= dlo <= int(s['dhi']) and s['olo'] == s['ohi']:
                pred = f"{dlo + int(s['olo'])}" + (f"-{dhi + int(s['olo'])}" if dhi != dlo else '')
        pp = r['printed_page']
        if pred is None:
            page_ok = 'bracketed' if '-' in pp or pp == 'unknown' else 'no-segment'
        else:
            page_ok = 'yes' if pp == pred else 'no'
        verdict = 'agrees' if on_page and page_ok in ('yes', 'bracketed') else 'check'
        tally[verdict] = tally.get(verdict, 0) + 1
        out_rows.append([r['draft_item'], r['kind'], r['region'], dp, ','.join(map(str, hits)) or 'none',
                         'yes' if on_page else 'no', 'yes' if folio_check else 'no', pp, pred or '', page_ok,
                         r['standing'], verdict])
    with open(out, 'w', newline='') as f:
        w = csv.writer(f, delimiter='\t', lineterminator='\n')
        w.writerow(['draft_item', 'kind', 'region', 'their_draft_page', 'my_hits_in_region', 'on_their_page',
                    'folio_printed_on_page', 'their_printed_page', 'my_predicted_page', 'page_formula',
                    'their_standing', 'verdict'])
        w.writerows(out_rows)
    print(len(sample), tally)

if __name__ == '__main__':
    main(*sys.argv[1:])
