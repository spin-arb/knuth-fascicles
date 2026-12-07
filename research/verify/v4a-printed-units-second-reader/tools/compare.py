"""Test OEIS citations of Volume 4A pages against inventory/units/v4a/ (frozen rule in README.md).
Usage (repository root): python3 -I research/verify/v4a-printed-units-second-reader/tools/compare.py \
    research/verify/v4a-printed-units-second-reader/data/citations.tsv inventory/units/v4a > .../data/results.tsv"""
import csv, glob, os, re, sys, tomllib
cit_path, unit_dir = sys.argv[1], sys.argv[2]

def rng(s):
    m = re.match(r'\s*(\d+)(?:\s*-\s*(\d+))?', str(s))
    return (int(m.group(1)), int(m.group(2) or m.group(1))) if m else None

spans = []   # (lo, hi, section, region)
units = {}
for f in glob.glob(os.path.join(unit_dir, '*.toml')):
    u = tomllib.load(open(f, 'rb'))
    sec = u.get('section')
    if not sec:
        continue
    units[sec] = u
    for key, region in (('pages', 'text'), ('answer_pages', 'answers')):
        r = rng(u.get(key, ''))
        if r:
            spans.append((r[0], r[1], sec, region))
side = {}
for f in glob.glob(os.path.join(unit_dir, '*.exercises.tsv')):
    sec = os.path.basename(f)[:-len('.exercises.tsv')]
    for row in csv.DictReader(open(f), delimiter='\t'):
        side[(sec, row['n'])] = row

def where(p):
    return sorted({(s, r) for lo, hi, s, r in spans if lo <= p <= hi and s not in ('7.2', '7.2.1')})

def contains(rec, p):
    r = rng(rec)
    return r is not None and r[0] <= p <= r[1]

out = csv.writer(sys.stdout, delimiter='\t', lineterminator='\n')
out.writerow(['anum', 'idx', 'section', 'item', 'cited_page', 'record_sections_at_page', 'span_test', 'item_test', 'record_value'])
for c in csv.DictReader(open(cit_path), delimiter='\t'):
    pages = [int(x) for part in c['pages'].split(',') for x in [rng(part)[0]] + ([rng(part)[1]] if rng(part)[1] != rng(part)[0] else [])]
    sec, kind, n = c['section'], c['item_kind'], c['item_n']
    for p in pages:
        at = where(p)
        at_s = ';'.join(f'{s}:{r}' for s, r in at) or 'none'
        if not at:
            span = 'no-record'
        elif sec:
            span = 'agree' if any(s == sec for s, _ in at) else 'disagree'
        else:
            span = 'agree'
        item, val = 'n/a', ''
        if kind in ('problem', 'exercise', 'answer-problem', 'answer-exercise', 'answer') and sec and (sec, n) in side:
            row = side[(sec, n)]
            in_answers = any(s == sec and r == 'answers' for s, r in at) or kind.startswith('answer')
            field = 'answer_page' if in_answers else 'page'
            val = f'{field}={row[field]}'
            item = 'agree' if contains(row[field], p) else ('unknown-in-record' if row[field] == 'unknown' else 'disagree')
        elif kind in ('algorithm', 'theorem') and sec in units:
            key = 'algorithms' if kind == 'algorithm' else 'theorems'
            hits = [a for a in units[sec].get(key, []) if re.search(rf'\b{kind.capitalize()} {n}\b', a.get('label', ''))]
            if hits:
                val = 'page=' + '|'.join(a['page'] for a in hits)
                item = 'agree' if any(contains(a['page'], p) for a in hits) else 'disagree'
            else:
                item = 'not-in-record'
        out.writerow([c['anum'], c['idx'], sec, f'{kind} {n}'.strip(), p, at_s, span, item, val])
