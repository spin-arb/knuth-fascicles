"""Cross-record synthesis tables for the inventory (read-only).

Usage: python3 -I research/synthesis/inventory-relations-723c43/tools/synth.py REPO_ROOT OUT_DIR
Writes convergence.tsv, shared-external-ids.tsv, disagreements.tsv, coverage.tsv,
errata-concept-links.tsv and anomalies.tsv to OUT_DIR. Standard library only.
"""
import collections, csv, datetime as dt, glob, os, re, sys, tomllib

root, out = sys.argv[1], sys.argv[2]
R = os.path.join(root, 'inventory')
concepts = {os.path.basename(f)[:-5]: tomllib.load(open(f, 'rb')) for f in glob.glob(R + '/concepts/*.toml')}
units = {}
for f in glob.glob(R + '/units/*/*.toml'):
    d = tomllib.load(open(f, 'rb')); units[d.get('id', f)] = d
def rows(pattern):
    for f in sorted(glob.glob(pattern)):
        for r in csv.DictReader(open(f), delimiter='\t'):
            r['_file'] = f; yield r
errata = list(rows(R + '/errata/*/*.tsv'))
sem = list(rows(R + '/units/*/*.exercise-semantics.tsv'))
exs = list(rows(R + '/units/*/*.exercises.tsv'))
C = collections.Counter

def write(name, header, data):
    with open(os.path.join(out, name), 'w', newline='') as fh:
        w = csv.writer(fh, delimiter='\t', lineterminator='\n'); w.writerow(header); w.writerows(data)

def day(s):
    try: return dt.date.fromisoformat(s)
    except ValueError:  # Knuth's own impossible dates (e.g. 10.06.31) clamp to the 28th
        y, m, _ = s.split('-'); return dt.date(int(y), int(m), 28)

# 1. fascicle -> hardcover errata in an equal window
dated = [r for r in errata if r['date'][:1].isdigit()]
by_unit = collections.defaultdict(list)
for r in dated: by_unit[r['unit']].append(r)
def window(work):
    ds = sorted(day(r['date']) for r in dated if r['work'] == work and not r['unit'].endswith(':index'))
    return ds[0], ds[-1]
conv = []
for u, d in sorted(units.items()):
    h = d.get('incorporated_into', '')
    if not h or h == 'unknown' or ':' not in u or u not in by_unit: continue
    f, g = by_unit[u], by_unit.get(h, [])
    f0, f1 = window(u.split(':')[0]); h0, _ = window(h.split(':')[0])
    W = (f1 - f0).days; hend = h0 + dt.timedelta(days=W)
    gw = [r for r in g if day(r['date']) <= hend]
    fb = sum(r['kind'] == 'bug' for r in f); gb = sum(r['kind'] == 'bug' for r in gw)
    conv.append([u, h, len(f), fb, round(W / 365.25, 1), len(gw), gb,
                 round(len(gw) / len(f), 2), round(gb / max(fb, 1), 2), f0, f1, h0, hend])
write('convergence.tsv', ['fascicle_unit', 'hardcover_unit', 'fascicle_rows', 'fascicle_bugs', 'window_years',
      'hardcover_rows_same_window', 'hardcover_bugs_same_window', 'row_ratio', 'bug_ratio',
      'fascicle_first', 'fascicle_last', 'hardcover_first', 'hardcover_window_end'], conv)

# 2. external ids shared by several concept records
by = collections.defaultdict(list)
for k, c in concepts.items():
    for f in c.get('facets', []):
        if f.get('scheme') in ('wikidata', 'wikipedia', 'oeis') and f.get('standing') != 'unknown':
            by[(f['scheme'], f['code'])].append(f"{k}={f.get('match')}")
write('shared-external-ids.tsv', ['scheme', 'code', 'n', 'concepts'],
      [[s, c, len(v), ' '.join(sorted(v))] for (s, c), v in sorted(by.items()) if len(v) > 1])

# 3. second-reader verdicts other than agreement
dis = []
tally = C()
for f in sorted(glob.glob(root + '/research/crosswalk/*/data/*verdict*.tsv') + glob.glob(root + '/research/crosswalk/*/data/judgements.tsv')):
    inv = f.split('/')[-3]
    for r in csv.DictReader(open(f), delimiter='\t'):
        v = r.get('verdict') or r.get('judgement') or ''
        if inv == 'oeis-named-sequences': continue
        tally[v] += 1
        if v not in ('agree', 'agree-with-note', 'agree-note', 'kept-provisional', 'promote', 'keep', 'add', 'locator'):
            dis.append([inv, r.get('concept', ''), r.get('scheme', 'msc2020'), r.get('code', r.get('rel', '')),
                        r.get('match', r.get('to', '')), v, r.get('new_match', ''), r.get('new_code', ''), r.get('page', '')])
write('disagreements.tsv', ['investigation', 'concept', 'scheme', 'code_or_rel', 'match_or_target', 'verdict',
      'new_match', 'new_code', 'page'], dis)
write('verdict-tally.tsv', ['verdict', 'n'], sorted(tally.items(), key=lambda x: -x[1]))

# 4. coverage per work
W = collections.defaultdict(C)
for u, d in units.items(): W[d.get('work')]['units'] += 1
for r in exs:
    w = r['_file'].split('/')[-2]; W[w]['exercises_located'] += 1
    W[w]['exercises_observed'] += r.get('standing') == 'observed'
for c in concepts.values():
    for u in c.get('defined_in', []): W[u.split(':')[0]]['concepts_defined'] += 1
for r in errata:
    W[r['work']]['errata_rows'] += 1
    W[r['work']]['errata_with_concepts'] += r['concepts'].strip() not in ('none', 'unknown', '')
for r in sem: W[r['_file'].split('/')[-2]]['exercise_semantics'] += 1
cols = ['units', 'concepts_defined', 'exercises_located', 'exercises_observed', 'exercise_semantics', 'errata_rows', 'errata_with_concepts']
write('coverage.tsv', ['work'] + cols, [[w] + [W[w][c] for c in cols] for w in sorted(W)])

# 5. anomalies: errata work column versus unit prefix; impossible dates
an = []
for r in errata:
    if r['unit'] != 'unknown' and r['unit'].split(':')[0] != r['work']:
        an.append([r['id'], 'work-column', r['work'], r['unit'], r['printed_key']])
    if r['date'][:1].isdigit():
        try: dt.date.fromisoformat(r['date'])
        except ValueError: an.append([r['id'], 'impossible-date', r['date'], r['unit'], r['printed_key']])
write('anomalies.tsv', ['id', 'kind', 'value', 'unit', 'printed_key'], an)
print(len(conv), 'pairs;', len(dis), 'non-agreements of', sum(tally.values()), ';', len(an), 'anomalies')
