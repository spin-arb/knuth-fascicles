"""I3 candidates: text-page heads of the 3rd-edition errata lists (all2-prepre, all2-pre, all2) that
name exercise N, located by the 3rd-edition contents spans, matched to err2-2e rows that introduced
or replaced exercise N of the same section. Prints candidates with both texts for reading."""
import csv, glob, re, sys
CACHE = 'sources/cache'
C2 = [r for r in csv.DictReader(open('research/errata/v1-v3-contents-units/data/contents-v2.tsv'), delimiter='\t') if r['unit'][0].isdigit()]
def spans(page):
    """sections whose span holds the page (deepest; shared start pages give two)"""
    out = []
    for i, r in enumerate(C2):
        s = int(r['start']); e = int(C2[i + 1]['start']) if i + 1 < len(C2) else 537
        if s <= page <= e: out.append(r['unit'])
    deep = [u for u in out if not any(v != u and v.startswith(u + '.') for v in out)]
    return deep
HEAD = re.compile(r'^\s?x?Page (\d+)\b(.*?)\s{2,}(\d\d [A-Za-z ]{1,5} ?\d{4})\s*$')
# the rendering drops the 'c' glyph in some fonts: 'exer ise', 'O t'
def norm(t): return t.replace('exer ise', 'exercise').replace('repla ement', 'replacement')
def heads(name):
    lines = open(f'{CACHE}/{name}.txt').read().split('\n')
    hs = [(i, m) for i, l in enumerate(lines) for m in [HEAD.match(l)] if m]
    for k, (i, m) in enumerate(hs):
        j = hs[k + 1][0] if k + 1 < len(hs) else i + 8
        yield int(m.group(1)), m.group(2).strip(), m.group(3), ' '.join(x.strip() for x in lines[i + 1:min(j, i + 6)])
def err2e_exercises():
    rows = []
    for f in sorted(glob.glob('inventory/errata/err2-2e.ps.gz/*.tsv')):
        rows += [r for r in csv.DictReader(open(f), delimiter='\t') if ':ex-' in r['item'] and r['nature'] in ('new-exercise', 'exercise')]
    out = {}
    for r in rows:
        sec = r['unit'].split(':')[1]; n = int(r['item'].split('ex-')[1])
        ns = {n}
        m = re.search(r'exercises (\d+) and (\d+)', r['summary'], re.I)
        if m: ns |= {int(m.group(1)), int(m.group(2))}
        for k in ns: out.setdefault((sec, k), []).append(r)
    return out
if __name__ == '__main__':
    ex = err2e_exercises()
    w = csv.writer(sys.stdout, delimiter='\t', lineterminator='\n')
    for name in ('all2-prepre', 'all2-pre', 'all2'):
        for page, loc, date, body in heads(name):
            if page >= 538: continue
            loc = norm(loc); m = re.search(r'exercises? (\d+)', loc)
            if not m: continue
            n = int(m.group(1))
            for sec in spans(page):
                for r in ex.get((sec, n), []):
                    w.writerow([name, page, loc, date, sec, n, r['id'], r['nature'], r['summary'][:150], body[:200]])
