#!/usr/bin/env python3
"""Place Volume 1-3 answer-page errata rows by pooled anchors (rule O) and answer numbering (rule N).

Frozen rule and amendments: ../LOG.md (13:58Z; amendments 14:25Z, 14:40Z, 14:55Z).
Run from the repository root: place.py [--apply]. Writes data/decisions.tsv (one line per target
row, final verdict, pass in which it was decided) and data/precheck.tsv; --apply rewrites the
inventory rows decided.
"""
import csv, glob, re, sys, pathlib, collections

HERE = pathlib.Path(__file__).resolve().parent.parent
LISTS = {
    'v1': ['err1.textxt', 'all1-pre.ps.gz', 'all1-prepre.ps.gz'],
    'v2': ['err2.textxt', 'all2-pre.ps.gz', 'all2-prepre.ps.gz'],
    'v3': ['err3.textxt', 'all3-pre.ps.gz', 'all3-prepre.ps.gz'],
}
ANCHORS = {v: f'research/errata/all{v[1]}-prepre-resolution/data/answer-anchors.tsv' for v in LISTS}
EXCLUDE = {'err3.textxt:40'}  # amendment 1: leaves the pool, decided as a target
NUM_LOC = re.compile(r'\banswers? (?:to exercise |for exercise )?(\d+)\b')


def contents(v):
    rows = list(csv.DictReader(open(f'research/errata/v1-v3-contents-units/data/contents-{v}.tsv'), delimiter='\t'))
    start = {r['unit']: int(r['start']) for r in rows if r['start'].isdigit()}
    units = [r['unit'] for r in rows if start.get(r['unit'], 10**6) < start['answers']]
    return units, start


def number(r, loose):
    m = re.search(r':ans-(\d+)$', r['item'])
    if m:
        return int(m.group(1))
    if not loose:
        return None
    found = set(NUM_LOC.findall(r['location']))
    if len(found) == 1 and not re.search(r'answers? \d+[^0-9]+\d+', r['location']):
        return int(found.pop())
    return None


def candidates(units, pos, pool, p, n):
    cands, why = [], []
    for T in units:
        if any((pos[e[1]] > pos[T] and e[0] < p) or (pos[e[1]] < pos[T] and e[0] > p) for e in pool):
            continue  # rule O
        nn = [e for e in pool if n is not None and e[1] == T and e[2] is not None
              and ((e[0] < p and e[2] > n) or (e[0] > p and e[2] < n))]
        if nn:  # rule N
            why.append(f'{T} out by N ({nn[0][3]} p.{nn[0][0]} ans {nn[0][2]})')
            continue
        cands.append(T)
    return cands, why


def sec_of(r):
    return r['unit'].split(':', 1)[1] if ':' in r['unit'] else ''


def main(apply):
    files = {}
    for v, srcs in LISTS.items():
        for s in srcs:
            for f in sorted(glob.glob(f'inventory/errata/{s}/*.tsv')):
                with open(f, newline='') as fh:
                    rd = csv.DictReader(fh, delimiter='\t', quoting=csv.QUOTE_NONE)
                    files[f] = (rd.fieldnames, list(rd), v)
    decided, pre = {}, []
    for v in LISTS:
        units, start = contents(v)
        pos = {u: i for i, u in enumerate(units)}
        lo, hi = start['answers'], start['app-a']
        rows = [r for (fields, rs, vv) in files.values() if vv == v for r in rs
                if r['page'].isdigit() and lo <= int(r['page']) < hi]
        anchors = [(int(a['page']), a['section'], None, 'anchor:' + a['evidence'])
                   for a in csv.DictReader(open(ANCHORS[v]), delimiter='\t') if a['section'] in pos]
        exevid = {sec_of(r) for (fields, rs, vv) in files.values() if vv == v for r in rs
                  if r['standing'] == 'observed' and re.search(r':(ex|ans)-\d', r['item'])}
        zero_hdr = {u for i, u in enumerate(units) if i + 1 < len(units) and start[u] == start[units[i + 1]]
                    and units[i + 1].startswith(u + '.') and u not in exevid}
        targets = [r for r in rows if r['standing'] != 'observed' or sec_of(r) == 'answers' or r['id'] in EXCLUDE]
        tid = {r['id'] for r in targets}
        passno = 0
        while True:
            passno += 1
            pool = [(int(r['page']), sec_of(r), number(r, False), r['id']) for r in rows
                    if r['standing'] == 'observed' and sec_of(r) in pos and r['id'] not in EXCLUDE
                    and (r['id'] not in tid or r['id'] in decided)] + anchors
            for a in pool:
                for b in pool:
                    if a[0] < b[0] and pos[a[1]] > pos[b[1]]:
                        pre.append((v, passno, 'T1', a, b))
                    if a[1] == b[1] and a[2] and b[2] and a[0] < b[0] and a[2] > b[2]:
                        pre.append((v, passno, 'N1', a, b))
            nopro = [e for e in pool if 'appc program' not in e[3]]
            changed = 0
            for r in targets:
                if r['id'] in decided and decided[r['id']][7].startswith('A '):
                    continue
                p, n, sec = int(r['page']), number(r, True), sec_of(r)
                old = (r['unit'], r['standing'])
                cands, why = candidates(units, pos, pool, p, n)
                cnp, _ = candidates(units, pos, nopro, p, n)
                ns = n if n is not None else ''
                if len(cands) == 1 and cnp != cands:  # amendment 4
                    d = ('A-program-dependent', cands[0], 'without Appendix C program anchors: ' + ','.join(cnp))
                elif not cands:
                    d = ('contradiction', '', '; '.join(why) + (' | without program anchors: ' + ','.join(cnp) if cnp else ''))
                elif len(cands) == 1:
                    T = cands[0]
                    d = ('A ' + ('agree' if T == sec else 'place' if sec in ('answers', '') else 'correct'), T, '; '.join(why))
                    r['unit'] = f'{v}:{T}'
                    if n is not None:
                        r['item'] = f'{v}:{T}:ans-{n}'
                    r['standing'] = 'observed'
                    changed += 1
                else:
                    b = [c for c in cands if c not in zero_hdr]
                    if len(b) == 1:
                        T = b[0]
                        d = ('B ' + ('agree' if T == sec else 'place' if sec == 'answers' else 'differs'), T, 'candidates ' + ','.join(cands))
                        if sec == 'answers' and r['standing'] != 'observed':  # amendment 3
                            r['unit'] = f'{v}:{T}'
                            if n is not None:
                                r['item'] = f'{v}:{T}:ans-{n}'
                    else:
                        d = ('open', '', 'candidates ' + ','.join(cands))
                decided[r['id']] = (v, r['id'], p, ns, old[0], old[1], d[1], d[0], d[2], passno)
            if not changed:
                break
    (HERE / 'data').mkdir(exist_ok=True)
    with open(HERE / 'data/decisions.tsv', 'w', newline='') as fh:
        w = csv.writer(fh, delimiter='\t', lineterminator='\n')
        w.writerow(['volume', 'id', 'page', 'answer', 'old_unit', 'old_standing', 'unit', 'verdict', 'basis', 'pass'])
        w.writerows(decided.values())
    with open(HERE / 'data/precheck.tsv', 'w', newline='') as fh:
        w = csv.writer(fh, delimiter='\t', lineterminator='\n')
        w.writerow(['volume', 'pass', 'test', 'earlier', 'later'])
        for v, k, t, a, b in pre:
            w.writerow([v, k, t, f'p.{a[0]} {a[1]} ans {a[2]} {a[3]}', f'p.{b[0]} {b[1]} ans {b[2]} {b[3]}'])
    c = collections.Counter((d[0], d[7]) for d in decided.values())
    for k in sorted(c):
        print(*k, c[k], sep='\t')
    print('prechecks', len(pre))
    if apply:
        for f, (fields, rows, v) in files.items():
            with open(f, 'w', newline='') as fh:
                fh.write('\t'.join(fields) + '\n')
                for r in rows:
                    fh.write('\t'.join(r[k] for k in fields) + '\n')


if __name__ == '__main__':
    main('--apply' in sys.argv)
