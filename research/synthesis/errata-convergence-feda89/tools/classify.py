"""Item-level test of the errata-convergence relation (R1 of inventory-relations-723c43). Read-only.

Usage: python3 -I research/synthesis/errata-convergence-feda89/tools/classify.py REPO_ROOT OUT_DIR

For each of the 16 fascicle-to-hardcover pairs in the synthesis's convergence.tsv it takes every
hardcover erratum inside the pair's equal window (same rule as synth.py: dated rows of the
hardcover unit up to hardcover_window_end) and classes the material it falls on:

  carried-touched    counterpart in the fascicle exists and a fascicle erratum fell on it
  carried-amended    as carried-touched, and one of those fascicle errata was an amendment or
                     new-text/new-exercise (the material was rewritten for the hardcover)
  carried-untouched  counterpart exists; no fascicle erratum fell on it
  new                no counterpart in the fascicle (reason given)
  unknown            the counterpart cannot be established from integrated alignments (reason)

Counterparts come only from integrated alignments: the hardcover exercise tables' fascicle_item
column (exercises and answers), same-letter algorithms/theorems present in the fascicle unit
record, and otherwise page mapping hardcover page -> draft folio (hardcover segments.tsv) ->
fascicle page (the fascicle's page-zones.tsv offsets; v4f6 prints at pf6a's folios). Page-level
touches compare fascicle errata on the mapped fascicle page. Standing: every class is provisional
(the alignments it rests on are provisional); 'unknown' is never guessed.
Writes items.tsv, pairs.tsv and confounds.tsv. Standard library only.
"""
import collections, csv, datetime as dt, glob, os, re, sys, tomllib

root, out = sys.argv[1], sys.argv[2]
R = os.path.join(root, 'inventory')
SYN = os.path.join(root, 'research/synthesis/inventory-relations-723c43/data/convergence.tsv')
RI = os.path.join(root, 'research/inventory')

def tsv(path):
    return list(csv.DictReader(open(path), delimiter='\t'))

def day(s):
    try: return dt.date.fromisoformat(s)
    except ValueError:
        y, m, _ = s.split('-'); return dt.date(int(y), int(m), 28)

errata = [r for f in sorted(glob.glob(R + '/errata/*/*.tsv')) for r in tsv(f)]
units = {}
for f in glob.glob(R + '/units/*/*.toml'):
    d = tomllib.load(open(f, 'rb')); units[d.get('id', f)] = d
conv = tsv(SYN)

# ---- exercise tables: hardcover n -> fascicle item
extab = {}
for f in glob.glob(R + '/units/v4[ab]/*.exercises.tsv'):
    u = 'v4' + f.split('/v4')[1].split('/')[0] + ':' + os.path.basename(f)[:-len('.exercises.tsv')]
    extab[u] = {r['n']: r for r in tsv(f)}

# ---- hardcover page -> (draft, folio, standing)
hseg = collections.defaultdict(list)
for p in (RI + '/v4a-printed-units/data/segments.tsv', RI + '/v4b-printed-units/data/segments.tsv'):
    for r in tsv(p):
        hseg[r['section']].append((r['draft'], int(r['plo']), int(r['phi']), int(r['olo']), r['standing']))

# Section 7 of 4A is aligned page for page to pf0a (pp.2-16, observed rows of section7-pages.tsv)
for r in tsv(RI + '/v4a-printed-units/data/section7-pages.tsv'):
    if r['standing'] == 'observed' and r['first_line_draft_folio'] == r['printed_page'] == r['last_line_draft_folio']:
        hseg['7'].append(('pf0a', int(r['printed_page']), int(r['printed_page']), 0, 'observed'))

def hard_to_draft(section, page):
    for dr, lo, hi, off, st in hseg.get(section, []):
        if lo <= page <= hi: return dr, page - off, st
    return None

# ---- fascicle zones: (draft, dlo, dhi, offset)
fz = collections.defaultdict(list)
def first_int(s):
    m = re.match(r'\s*(-?\d+)', s or ''); return int(m.group(1)) if m else None
def add_zones(work, path, dcol, rcol, ocol):
    for r in tsv(path):
        dr = (r[dcol] or '').split()[0] if r[dcol] else ''
        rng = r[rcol]; off = first_int(r[ocol])
        if not dr.startswith('pf') or off is None or '-' not in rng: continue
        a, b = rng.split('-')[:2]
        if not a.strip().lstrip('-').isdigit() or not b.strip().isdigit(): continue
        fz[work].append((dr, int(a), int(b), off))
add_zones('v4f0', RI + '/v4f0-published-unit-records/data/page-zones.tsv', 'draft', 'draft_pages', 'offset_print_minus_draft')
add_zones('v4f1', RI + '/v4f1-printed-units/data/page-zones.tsv', 'draft', 'draft_pages', 'offset_print_minus_draft')
for w in ('v4f2', 'v4f3', 'v4f4', 'v4f5'):
    add_zones(w, RI + f'/{w}-printed-units/data/page-zones.tsv', 'draft', 'draft_pages', 'offset')
fz['v4f6'].append(('pf6a', 0, 400, 0))  # v4f6 7.2.2.2 toml: printed pages = pf6a draft pages

def draft_to_fasc(work, dr, folio):
    for d, a, b, off in fz.get(work, []):
        if d == dr and a <= folio <= b: return folio + off
    return None

def fasc_page_of_hard(fwork, section, page):
    m = hard_to_draft(section, page)
    if not m: return None, 'hardcover page outside every integrated segment of the section'
    dr, folio, st = m
    fp = draft_to_fasc(fwork, dr, folio)
    if fp is None: return None, f'{dr} folio {folio} outside every integrated {fwork} page zone'
    return fp, f'{dr} folio {folio} (segment {st})'

AMEND = lambda r: r['kind'] == 'amendment' or r['nature'] in ('new-text', 'new-exercise')

def ex_key(item):
    m = re.search(r':(ex|ans)-(\d+[a-z]?)$', item)
    return m.group(2) if m else None

rows_out, pair_out = [], []
for c in conv:
    fu, hu = c['fascicle_unit'], c['hardcover_unit']
    fw, sec = fu.split(':')[0], hu.split(':')[1]
    hend = dt.date.fromisoformat(c['hardcover_window_end'])
    fer = [r for r in errata if r['unit'] == fu]
    f_by_ex = collections.defaultdict(list); f_by_item = collections.defaultdict(list); f_by_page = collections.defaultdict(list)
    for r in fer:
        k = ex_key(r['item'])
        if k: f_by_ex[k].append(r)
        f_by_item[r['item'].split(':')[-1]].append(r)
        f_by_page[r['page']].append(r)
    fun = units.get(fu, {})
    fnamed = {x['id'].split(':')[-1] for key in ('algorithms', 'theorems') for x in fun.get(key, []) if isinstance(x, dict) and 'id' in x}
    hrows = [r for r in errata if r['unit'] == hu and r['date'][:1].isdigit() and day(r['date']) <= hend]
    cnt = collections.Counter()
    for r in hrows:
        it = r['item']; last = it.split(':')[-1]; touch = []; basis = ''
        cls = None; reason = ''
        k = ex_key(it)
        if k:
            t = extab.get(hu, {}).get(k)
            if hu not in extab:
                cls, reason = 'unknown', f'no integrated exercise table for {hu}'
            elif t is None:
                cls, reason = 'new', f'exercise {k} absent from the aligned {hu} exercise table (no draft/fascicle counterpart integrated)'
            elif not t.get('fascicle_item') or t['fascicle_item'] == 'unknown':
                cls, reason = 'unknown', f'exercise {k} has no fascicle_item in the {hu} table'
            else:
                fk = ex_key(t['fascicle_item']) or k
                touch = f_by_ex.get(fk, []); basis = f'exercise table: {t["fascicle_item"]}'
        elif re.match(r'(alg|thm)-', last):
            if last in fnamed or last in f_by_item:
                touch = f_by_item.get(last, []); basis = f'same item {fu}:{last} in the fascicle unit record'
            else:
                cls, reason = 'new', f'{last} not among {fu} algorithms/theorems or errata items'
        if cls is None and not basis:
            # equations, figures, tables, page/line locators: map the page
            if not r['page'].isdigit():
                cls, reason = 'unknown', f'roman or unparsed page {r["page"]}'
            else:
                fp, why = fasc_page_of_hard(fw, sec, int(r['page']))
                if fp is None:
                    cls, reason = 'unknown', why
                else:
                    touch = f_by_page.get(str(fp), []); basis = f'page map {r["page"]} -> {fw} p.{fp} via {why}'
        if cls is None:
            if touch:
                cls = 'carried-amended' if any(AMEND(x) for x in touch) else 'carried-touched'
            else:
                cls = 'carried-untouched'
        cnt[(cls, r['kind'] == 'bug')] += 1
        # a 'new' call rests on absence from item lists carried from the drafts: weaker than a located counterpart
        st = 'conjecture' if cls == 'new' else 'provisional'
        rows_out.append([fu, hu, r['id'], r['kind'], r['nature'], it, r['page'], cls,
                         basis or reason, ','.join(x['id'] for x in touch[:6]) or 'none', st])
    ex_rows = [o for o in rows_out if o[1] == hu and o[8].startswith('exercise table')]
    ex_t = sum(o[7] in ('carried-touched', 'carried-amended') for o in ex_rows)
    tab = extab.get(hu, {})
    base_n = sum(1 for t in tab.values() if t.get('fascicle_item') not in (None, '', 'unknown'))
    base_t = sum(1 for t in tab.values() if t.get('fascicle_item') not in (None, '', 'unknown') and f_by_ex.get(ex_key(t['fascicle_item']) or t['n']))
    fb = int(c['fascicle_bugs'])
    def n(cl, bug=None):
        cls = [cl] if isinstance(cl, str) else cl
        return sum(v for (k, b), v in cnt.items() if k in cls and (bug is None or b == bug))
    carried = ['carried-touched', 'carried-amended', 'carried-untouched']
    pair_out.append([fu, hu, c['window_years'], c['fascicle_bugs'], c['hardcover_bugs_same_window'], c['bug_ratio'],
                     n(carried, True), n('carried-touched', True) + n('carried-amended', True), n('carried-amended', True),
                     n('carried-untouched', True), n('new', True), n('unknown', True),
                     round(n(carried, True) / max(fb, 1), 2), len(hrows), n(carried), n('new'), n('unknown'),
                     len(ex_rows), ex_t, base_n, base_t])

def write(name, header, data):
    with open(os.path.join(out, name), 'w', newline='') as fh:
        w = csv.writer(fh, delimiter='\t', lineterminator='\n'); w.writerow(header); w.writerows(data)
write('items.tsv', ['fascicle_unit', 'hardcover_unit', 'erratum', 'kind', 'nature', 'item', 'page', 'class',
                    'basis_or_reason', 'fascicle_errata_on_counterpart', 'standing'], rows_out)
write('pairs.tsv', ['fascicle_unit', 'hardcover_unit', 'window_years', 'fascicle_bugs', 'hardcover_bugs', 'bug_ratio',
                    'hc_bugs_carried', 'hc_bugs_carried_touched', 'hc_bugs_carried_amended', 'hc_bugs_carried_untouched',
                    'hc_bugs_new', 'hc_bugs_unknown', 'carried_bug_ratio', 'hc_rows', 'hc_rows_carried', 'hc_rows_new',
                    'hc_rows_unknown', 'hc_exercise_rows', 'hc_exercise_rows_on_touched', 'aligned_exercises',
                    'aligned_exercises_touched_in_fascicle'], pair_out)

# ---- confounds per pair
def pages(u):
    p = str(units.get(u, {}).get('pages', ''))
    m = re.match(r'(\d+)-(\d+)', p); return int(m.group(2)) - int(m.group(1)) + 1 if m else None
conf = []
for c in conv:
    fu, hu = c['fascicle_unit'], c['hardcover_unit']
    f0 = dt.date.fromisoformat(c['fascicle_first']); h0 = dt.date.fromisoformat(c['hardcover_first'])
    fer = [r for r in errata if r['unit'] == fu and r['date'][:1].isdigit()]
    her = [r for r in errata if r['unit'] == hu and r['date'][:1].isdigit()]
    # fixed window: the shortest pair window (1.7 y = 640 days) from each era's own first dated erratum
    FW = dt.timedelta(days=640)
    fbf = sum(r['kind'] == 'bug' and day(r['date']) <= f0 + FW for r in fer)
    hbf = sum(r['kind'] == 'bug' and day(r['date']) <= h0 + FW for r in her)
    hend = dt.date.fromisoformat(c['hardcover_window_end'])
    hw = [r for r in her if day(r['date']) <= hend]
    ans = sum(':ans-' in r['item'] or r['nature'] == 'answer' for r in hw)
    fam = sum(AMEND(r) for r in fer)
    pg = pages(fu)
    trunc = 'yes' if hend > dt.date(2026, 12, 8) else 'no'
    conf.append([fu, hu, c['window_years'], c['bug_ratio'], fbf, hbf, round(hbf / max(fbf, 1), 2), pg,
                 round(int(c['fascicle_bugs']) / pg, 2) if pg else 'unknown',
                 round(int(c['hardcover_bugs_same_window']) / pg, 2) if pg else 'unknown',
                 len(fer), fam, round(fam / max(len(fer), 1), 2), len(hw), ans, round(ans / max(len(hw), 1), 2),
                 f0.year, h0.year, trunc])
write('confounds.tsv', ['fascicle_unit', 'hardcover_unit', 'window_years', 'bug_ratio', 'fascicle_bugs_first_640d',
                        'hardcover_bugs_first_640d', 'fixed_window_bug_ratio', 'fascicle_text_pages',
                        'fascicle_bugs_per_page', 'hardcover_bugs_per_page', 'fascicle_rows', 'fascicle_amendments',
                        'amendment_share', 'hardcover_rows_window', 'hardcover_answer_rows', 'answer_share',
                        'fascicle_first_year', 'hardcover_first_year', 'window_truncated_by_today'], conf)
