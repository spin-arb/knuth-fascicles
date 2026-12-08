"""Independent check of the answer placement and incorporation (frozen checks 1-2).

Written separately from place.py: reads the rows as they stand on a base commit (git show) and in
the working tree, the decision tables, and the 2nd-edition contents; re-derives anchors, T1 and the
strict sandwich with its own code."""
import csv, io, re, subprocess, sys, random, os
BASE = sys.argv[1] if len(sys.argv) > 1 else 'origin/master'
D = 'research/errata/err2-2e-answer-pairing/data/'
FILES = ['pv-xii', 'p1-177', 'p178-515', 'p516-658', 'p659-693']
def read(text): return list(csv.DictReader(io.StringIO(text), delimiter='\t'))
def base_rows():
    out = {}
    for f in FILES:
        t = subprocess.run(['git', 'show', f'{BASE}:inventory/errata/err2-2e.ps.gz/{f}.tsv'], capture_output=True, text=True, check=True).stdout
        out.update({r['id']: r for r in read(t)})
    return out
def now_rows():
    out = {}
    for f in FILES: out.update({r['id']: r for r in read(open(f'inventory/errata/err2-2e.ps.gz/{f}.tsv').read())})
    return out
def table(n): return read(open(D + n).read())
probs = []
B, N = base_rows(), now_rows()
if set(B) != set(N): probs.append('row id sets differ')
contents = [r['unit'] for r in read(open('research/errata/archival-edition-changes/data/contents-v2e2.tsv').read()) if r['unit'][0].isdigit()]
rank = {u: i for i, u in enumerate(contents)}
# anchors, own derivation
anc = []  # (page, section, id)
for p in table('pairs.tsv'):
    a, t = B[p['answer_row']], B[p['text_row']]
    if not (a['page'].isdigit() and 516 <= int(a['page']) <= 658): probs.append(f'{a["id"]} anchor not on an answer page')
    if int(t['page']) >= 516: probs.append(f'{t["id"]} text row not on a text page')
    if t['unit'] != 'v2e2:' + p['section']: probs.append(f'{t["id"]} section mismatch')
    na = re.search(r'ans-(\d+)', a['item']); nt = re.search(r'ex-(\d+)', t['item'])
    if not na or not nt: probs.append(f'{a["id"]} pair lacks numbered items')
    anc.append((int(a['page']), p['section'], a['id']))
for r in B.values():
    if r['page'].isdigit() and 516 <= int(r['page']) <= 658 and r['unit'] != 'v2e2:answers':
        anc.append((int(r['page']), r['unit'][5:], r['id']))
viol = [(x, y) for x in anc for y in anc if y[0] > x[0] and rank[y[1]] < rank[x[1]]]
if viol: probs.append(f'T1 violations {viol[:3]}')
def sandwich(p):
    found = set()
    for s in {x[1] for x in anc}:
        lo = [q for q, t, _ in anc if t == s and q < p]; hi = [q for q, t, _ in anc if t == s and q > p]
        if lo and hi and not any(max(lo) <= q <= min(hi) and t != s for q, t, _ in anc): found.add(s)
    return found
expected = {}
anchor_of = {i: s for _, s, i in anc}
for r in B.values():
    if not (r['page'].isdigit() and 516 <= int(r['page']) <= 658 and r['unit'] == 'v2e2:answers'): continue
    if r['id'] in anchor_of: expected[r['id']] = (anchor_of[r['id']], 'observed')
    else:
        s = sandwich(int(r['page']))
        if len(s) == 1: expected[r['id']] = (s.pop(), 'observed')
prov = {p['row']: p['section'] for p in table('provisional.tsv')}
for k, s in prov.items():
    if k in expected: probs.append(f'{k} provisional but decided by S')
    else: expected[k] = (s, 'provisional')
    pg = int(B[k]['page'])
    before = [rank[t] for q, t, _ in anc if q < pg]; after = [rank[t] for q, t, _ in anc if q > pg]
    if not (max(before or [0]) <= rank[s] <= min(after or [len(rank)])): probs.append(f'{k} {s} outside candidates')
inc = {r['row']: r['incorporated'] for r in table('incorporation.tsv')}
changes = {r['id']: r for r in table('changes.tsv')}
if set(changes) != set(expected): probs.append(f'changes.tsv differs from re-derivation: {sorted(set(changes) ^ set(expected))[:5]}')
for k in B:
    b, n = B[k], N[k]
    for f in b:
        if f in ('unit', 'item', 'standing', 'incorporated'): continue
        if b[f] != n[f]: probs.append(f'{k} field {f} changed')
    if k in expected:
        s, st = expected[k]
        m = re.search(r':ans-(\d+)$', b['item'])
        item = f'v2e2:{s}:ans-{m.group(1)}' if m else b['item']
        if (n['unit'], n['item'], n['standing']) != ('v2e2:' + s, item, st): probs.append(f'{k} placement {n["unit"]} {n["item"]} {n["standing"]} != {s} {item} {st}')
    elif (n['unit'], n['item'], n['standing']) != (b['unit'], b['item'], b['standing']): probs.append(f'{k} changed without a decision')
    if k in inc:
        if n['incorporated'] != inc[k] or b['incorporated'] != 'unknown': probs.append(f'{k} incorporated mismatch')
    elif n['incorporated'] != b['incorporated']: probs.append(f'{k} incorporated changed without a decision')
# numbering consistency inside each placed section (diagnostic, not a falsifier)
seq = {}
for k in sorted(N, key=lambda k: (int(N[k]['page']) if N[k]['page'].isdigit() else 0, int(k.split(':')[1]))):
    r = N[k]; m = re.search(r'v2e2:([\d.]+):ans-(\d+)$', r['item'])
    if m and int(r['page'] or 0) >= 516: seq.setdefault(m.group(1), []).append((int(r['page']), int(m.group(2)), k))
inv = []
for s, xs in seq.items():
    xs.sort()
    for (p1, a1, k1), (p2, a2, k2) in zip(xs, xs[1:]):
        if p2 > p1 and a2 < a1: inv.append((s, k1, a1, k2, a2))
from collections import Counter
print('placed', len(expected), Counter(v[1] for v in expected.values()), 'incorporation', len(inc))
print('numbering inversions across pages within a section:', len(inv), inv)
rnd = random.Random(20261208)
print('re-read sample of pairs:', [p['answer_row'].split(':')[1] + '/' + p['text_row'].split(':')[1] for p in rnd.sample(table('pairs.tsv'), 10)])
for p in probs: print('PROBLEM', p)
print(f'{len(N)} rows, {len(probs)} problems')
