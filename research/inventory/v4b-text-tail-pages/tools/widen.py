#!/usr/bin/env python3
"""Widen v4b text-tail pages to p..p+1 (frozen rule in ../README.md). Usage: python3 -I widen.py REPO_ROOT"""
import re, sys
from pathlib import Path

LAST = {'7.2.2': 64, '7.2.2.1': 184, '7.2.2.2': 369}
WHY = ('ex page widened to p..p+1: the printed text region is one page longer than the draft after '
       'its last err4b anchor (research/verify/v4b-printed-units-second-reader)')

def widen(page, sec):
    a, _, b = page.partition('-')
    hi = min(int(b or a) + 1, LAST[sec])
    return f'{a}-{hi}' if hi != int(a) else a

def main(root):
    root = Path(root)
    n = {}
    for sec in LAST:
        f = root / f'inventory/units/v4b/{sec}.exercises.tsv'
        lines = f.read_text().split('\n')
        for i, line in enumerate(lines[1:], 1):
            c = line.split('\t')
            if len(c) > 8 and re.search(rf'ex folio \d+, between {re.escape(sec)}:text:1 and section end', c[8]):
                c[2] = widen(c[2], sec)
                c[8] += '; ' + WHY
                lines[i] = '\t'.join(c)
                n[f.name] = n.get(f.name, 0) + 1
        f.write_text('\n'.join(lines))
        t = root / f'inventory/units/v4b/{sec}.toml'
        out = []
        for line in t.read_text().split('\n'):
            if f'between {sec}:text:1 and section end' in line:
                line = re.sub(r'page = "([\d-]+)"', lambda m: f'page = "{widen(m.group(1), sec)}"', line, count=1)
                line = line.replace('exact page unknown;', 'exact page unknown; page widened to p..p+1 (research/verify/v4b-printed-units-second-reader);')
                n[t.name] = n.get(t.name, 0) + 1
            out.append(line)
        t.write_text('\n'.join(out))
    print(n)

if __name__ == '__main__':
    main(*sys.argv[1:])
