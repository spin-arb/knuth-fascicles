"""Coverage gaps of the inventory, measured from its own records (read-only).

Usage: python3 -I research/synthesis/coverage-feda89/tools/coverage.py REPO_ROOT OUT_DIR
Writes sections.tsv, concepts-by-scheme.tsv, concepts-by-work.tsv, errata-sources.tsv,
errata-rows.tsv, dangling.tsv, missing-terms.tsv and summary.txt to OUT_DIR. The gap rules are
frozen in ../LOG.md. Standard library only.
"""
import collections, csv, glob, os, re, sys, tomllib

root, out = sys.argv[1], sys.argv[2]
R = os.path.join(root, 'inventory')
PRINTED = {'v1', 'v2', 'v3', 'v4a', 'v4b', 'v1f1'} | {f'v4f{i}' for i in range(8)}
SCHEMES = ['msc2020', 'acm-ccs-2012', 'wikidata', 'oeis', 'wikipedia']
C = collections.Counter


def load(f):
    with open(f, 'rb') as fh:
        return tomllib.load(fh)


def rows(pattern):
    for f in sorted(glob.glob(pattern)):
        with open(f, newline='') as fh:
            for r in csv.DictReader(fh, delimiter='\t'):
                r['_file'] = f
                yield r


def unknown(v):
    return v is None or str(v).strip() == '' or 'unknown' in str(v)


def write(name, header, data):
    with open(os.path.join(out, name), 'w', newline='') as fh:
        w = csv.writer(fh, delimiter='\t', lineterminator='\n')
        w.writerow(header)
        w.writerows(data)


concepts = {}
for f in glob.glob(R + '/concepts/*.toml'):
    d = load(f)
    concepts[d['id']] = d
units, works = {}, {}
for f in glob.glob(R + '/units/*/*.toml'):
    d = load(f)
    (works if f.endswith('/_work.toml') else units)[d['id']] = d
exs = list(rows(R + '/units/*/*.exercises.tsv'))
sem = list(rows(R + '/units/*/*.exercise-semantics.tsv'))
errata = list(rows(R + '/errata/*/*.tsv'))
work_of = lambda loc: loc.split(':')[0]
unit_of = lambda loc: ':'.join(loc.split(':')[:2])

# 1. sections: per work, what is unlocated
S = collections.defaultdict(C)
for u, d in units.items():
    w = d.get('work', work_of(u)); s = S[w]
    s['units'] += 1
    s['units_pages_unknown'] += unknown(d.get('pages'))
    s['units_no_concepts'] += not d.get('defines') and not d.get('uses')
    for key in ('algorithms', 'programs', 'theorems', 'figures', 'tables'):
        for it in d.get(key, []) or []:
            if not isinstance(it, dict):
                continue
            s['named_items'] += 1
            s['named_items_page_unknown'] += unknown(it.get('page'))
    ex = d.get('exercises') or {}
    if isinstance(ex, dict) and str(ex.get('count', '')) not in ('0', ''):
        if not os.path.exists(os.path.join(R, 'units', w, f"{d.get('section', '')}.exercises.tsv")):
            s['units_exercises_without_sidecar'] += 1
for r in exs:
    s = S[r['_file'].split('/')[-2]]
    s['exercises'] += 1
    s['exercises_page_unknown'] += unknown(r.get('page'))
    s['answers_page_unknown'] += unknown(r.get('answer_page'))
    s['exercises_not_observed'] += r.get('standing') != 'observed'
for r in sem:
    S[r['_file'].split('/')[-2]]['exercise_semantics'] += 1
listed_missing = collections.defaultdict(list)
for wid, d in works.items():
    for sec in d.get('sections', []):
        if sec not in units:
            listed_missing[d.get('work', wid)].append(sec)
scols = ['units', 'units_pages_unknown', 'units_no_concepts', 'named_items', 'named_items_page_unknown',
         'exercises', 'exercises_page_unknown', 'answers_page_unknown', 'exercises_not_observed',
         'units_exercises_without_sidecar', 'exercise_semantics']
write('sections.tsv', ['work', 'printed'] + scols + ['work_sections_without_unit_record'],
      [[w, w in PRINTED] + [S[w][c] for c in scols] + [' '.join(listed_missing.get(w, [])) or '-']
       for w in sorted(S)])

# 2. concepts: placement per authority
placed = {}
for k, c in concepts.items():
    st = {}
    for fa in c.get('facets', []) or []:
        sch, sd = fa.get('scheme'), fa.get('standing')
        if sd in ('observed', 'provisional'):
            st[sch] = 'observed' if sd == 'observed' or st.get(sch) == 'observed' else 'provisional'
    placed[k] = st
live = [k for k, c in concepts.items() if not c.get('merged_into')]
groups = {'all': live,
          'sequence-or-mathematical-object': [k for k in live if concepts[k].get('type') in ('sequence', 'mathematical-object')]}
for t in sorted({concepts[k].get('type') for k in live}):
    groups['type=' + str(t)] = [k for k in live if concepts[k].get('type') == t]
cs = []
for g, ks in groups.items():
    row = [g, len(ks)]
    for sch in SCHEMES:
        row += [sum(placed[k].get(sch) == 'observed' for k in ks), sum(placed[k].get(sch) == 'provisional' for k in ks),
                sum(sch not in placed[k] for k in ks)]
    row.append(sum(not any(s in placed[k] for s in ('msc2020', 'acm-ccs-2012', 'wikidata')) for k in ks))
    cs.append(row)
hdr = ['group', 'concepts']
for sch in SCHEMES:
    hdr += [f'{sch}_observed', f'{sch}_provisional', f'{sch}_none']
write('concepts-by-scheme.tsv', hdr + ['none_of_msc_ccs_wikidata'], cs)

# concepts by defining work: which works' concepts are least placed, and unlocated in print
CW = collections.defaultdict(C)
draft_only = []
for k in live:
    c = concepts[k]
    locs = list(c.get('defined_in', []) or []) + list(c.get('occurs_in', []) or [])
    ws = {work_of(x) for x in c.get('defined_in', []) or []} or {'(none)'}
    in_print = any(work_of(x) in PRINTED for x in locs)
    if not in_print:
        draft_only.append(k)
    for w in ws:
        cw = CW[w]; cw['concepts'] += 1
        cw['unlocated_in_print'] += not in_print
        for sch in ('msc2020', 'acm-ccs-2012', 'wikidata'):
            cw[f'no_{sch}'] += sch not in placed[k]
        cw['no_content'] += not c.get('content')
        cw['no_relations'] += not c.get('relations')
# draft-located concepts whose draft unit has a printed counterpart (aligned_from / draft_predecessor)
printed_of = collections.defaultdict(set)
for u, d in units.items():
    for k in ('aligned_from', 'draft_predecessor'):
        v = d.get(k)
        if v and not unknown(v):
            printed_of[v.split()[0]].add(u)
unprinted = [['concept', 'draft_units', 'printed_counterparts']]
for k in draft_only:
    us = sorted({unit_of(x) for x in (concepts[k].get('defined_in', []) or []) + (concepts[k].get('occurs_in', []) or [])})
    tg = sorted(set().union(*[printed_of.get(x, set()) for x in us])) if us else []
    unprinted.append([k, ' '.join(us) or '-', ' '.join(tg) or '-'])
write('concepts-unlocated-in-print.tsv', unprinted[0], unprinted[1:])
backfill = collections.defaultdict(set)
for k in live:
    for x in (concepts[k].get('defined_in', []) or []) + (concepts[k].get('occurs_in', []) or []):
        if unit_of(x) in units:
            backfill[unit_of(x)].add(k)
bf = [[u, len(cs_), ' '.join(sorted(cs_))] for u, cs_ in sorted(backfill.items())
      if not units[u].get('defines') and not units[u].get('uses')]
write('units-empty-but-named.tsv', ['unit', 'concepts_naming_it', 'concepts'], bf)
cwcols = ['concepts', 'unlocated_in_print', 'no_msc2020', 'no_acm-ccs-2012', 'no_wikidata', 'no_content', 'no_relations']
write('concepts-by-work.tsv', ['defining_work'] + cwcols, [[w] + [CW[w][c] for c in cwcols] for w in sorted(CW)])

# 3. errata: sources without row sets, and row-level gaps
reg = list(csv.DictReader(open(os.path.join(root, 'sources/registry.tsv'), newline=''), delimiter='\t'))
have = {os.path.basename(p) for p in glob.glob(R + '/errata/*')}
E = collections.defaultdict(C)
for r in errata:
    e = E[r['_file'].split('/')[-2]]
    e['rows'] += 1
    e['unit_unknown'] += unknown(r['unit'])
    e['unit_no_record'] += (not unknown(r['unit'])) and r['unit'] not in units
    e['item_unknown'] += unknown(r['item'])
    e['item_page_only'] += bool(re.fullmatch(r'[^:]+:p[^:]+(:l-?\d+)?', r['item'] or ''))
    e['not_observed'] += r['standing'] != 'observed'
    e['no_concepts'] += r['concepts'].strip() in ('none', 'unknown', '')
    e['incorporated_unknown'] += unknown(r.get('incorporated'))
ecols = ['rows', 'unit_unknown', 'unit_no_record', 'item_unknown', 'item_page_only', 'not_observed', 'no_concepts', 'incorporated_unknown']
write('errata-rows.tsv', ['source'] + ecols, [[s] + [E[s][c] for c in ecols] for s in sorted(E)])
es = []
for r in reg:
    if r['kind'] != 'errata':
        continue
    i = r['id']; base = i.replace('.ps.gz', '')
    if i in have:
        state = 'row set'
    elif base + '.textxt' in have:
        state = 'text twin has row set'
    elif base.startswith('all') and ('err' + base[3:] + '.textxt') in have:
        state = 'long form; short form has row set'
    else:
        state = 'no row set'
    es.append([i, r['work'], r['title'], state, E[i]['rows'] if i in E else E.get(base + '.textxt', C())['rows']])
write('errata-sources.tsv', ['source', 'work', 'title', 'state', 'rows'], es)

# 4. dangling references between record sets
dg = []
for u, d in units.items():
    for k in ('defines', 'uses'):
        for c in d.get(k, []) or []:
            if c not in concepts:
                dg.append([f'unit.{k}', u, c])
    for k in ('incorporated_into', 'aligned_from', 'fascicle_predecessor', 'draft_predecessor', 'parent'):
        v = d.get(k)
        if v and not unknown(v) and v not in units and v not in works and ':' in v:
            # a draft holding one section has no record for its parent: expected, not a defect
            dg.append([f'unit.{k}' + ('(draft-parent)' if k == 'parent' and work_of(u).startswith('pf') else ''), u, v])
for k, c in concepts.items():
    for f in ('defined_in', 'occurs_in'):
        for loc in c.get(f, []) or []:
            if unit_of(loc) not in units and not re.fullmatch(r'[^:]+:p[^:]+(:l-?\d+)?', loc):
                dg.append([f'concept.{f}', k, loc])
    for rel in c.get('relations', []) or []:
        t = rel.get('to', '')
        if t and t not in concepts and not t.startswith(('term:', 'printed:', 'http')) and ':' not in t:
            dg.append(['concept.relation', k, t])
    if c.get('merged_into') and c['merged_into'] not in concepts:
        dg.append(['concept.merged_into', k, c['merged_into']])
for r in errata:
    if not unknown(r['unit']) and r['unit'] not in units:
        dg.append(['erratum.unit', r['id'], r['unit']])
    for c in re.split(r'[;, ]+', r['concepts'].strip()):
        if c and c not in ('none', 'unknown') and c not in concepts:
            dg.append(['erratum.concept', r['id'], c])
write('dangling.tsv', ['reference', 'from', 'to'], sorted(dg))

# 5. terms the exercise semantics name without a concept record
terms = C()
where = collections.defaultdict(set)
for r in sem:
    for l in (r.get('links') or '').split(';'):
        m = re.search(r'term:([a-z0-9-]+)', l)
        if m:
            terms[m.group(1)] += 1; where[m.group(1)].add(r['item'].split(':')[0])
write('missing-terms.tsv', ['term', 'links', 'works', 'has_concept_record'],
      [[t, n, ' '.join(sorted(where[t])), t in concepts] for t, n in terms.most_common()])

tot = lambda col: sum(S[w][col] for w in S)
with open(os.path.join(out, 'summary.txt'), 'w') as fh:
    print(f"units {tot('units')}; pages unknown {tot('units_pages_unknown')}; without concepts {tot('units_no_concepts')}", file=fh)
    print(f"named items {tot('named_items')}; page unknown {tot('named_items_page_unknown')}", file=fh)
    print(f"exercise rows {tot('exercises')}; page unknown {tot('exercises_page_unknown')}; answer page unknown {tot('answers_page_unknown')}; "
          f"semantics {tot('exercise_semantics')}", file=fh)
    a = cs[0]
    print(f"concepts {a[1]}; " + '; '.join(f"{s} placed {a[2 + 3 * i] + a[3 + 3 * i]} (obs {a[2 + 3 * i]})" for i, s in enumerate(SCHEMES))
          + f"; none of msc/ccs/wikidata {a[-1]}; unlocated in print {len(draft_only)}", file=fh)
    print(f"errata rows {len(errata)}; sources without any row set {sum(e[3] == 'no row set' for e in es)} of {len(es)} registered; "
          + '; '.join(f"{c} {sum(E[s][c] for s in E)}" for c in ecols[1:]), file=fh)
    print(f"unlocated in print: {sum(r[2] != '-' for r in unprinted[1:])} with a printed counterpart of their draft unit, "
          f"{sum(r[2] == '-' and r[1] != '-' for r in unprinted[1:])} only in unprinted drafts, {sum(r[1] == '-' for r in unprinted[1:])} with no locator", file=fh)
    print(f"units with empty defines/uses that concept records name: {len(bf)} ({sum(r[1] for r in bf)} concept references)", file=fh)
    print(f"dangling {len(dg)}: " + ', '.join(f'{k} {v}' for k, v in C(x[0] for x in dg).most_common()), file=fh)
    print(f"missing terms {len(terms)} ({sum(t not in concepts for t in terms)} without record)", file=fh)
print(open(os.path.join(out, 'summary.txt')).read(), end='')
