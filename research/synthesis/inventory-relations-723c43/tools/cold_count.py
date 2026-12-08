"""Cold recount of errata heads by printed page range, straight from the vendored TeX files.

Usage: python3 -I cold_count.py REPO_ROOT. Independent of the inventory TSVs; ranges are the unit
records' printed pages and answer_pages; a date bound applies Knuth's (yy.mm.dd) date.
"""
import re, sys
root = sys.argv[1]
def count(f, w, ranges, end=None):
    t = open(f'{root}/sources/knuth/errata/{f}').read()
    hs = re.findall(r'\\(bugonpage|amendpage|improvepage|planforpage)\s+' + w + r'\.(\d+)\s[^\n]*?\((\d\d)\.(\d\d)\.(\d\d)\)', t)
    n = b = 0
    for m, p, y, mo, d in hs:
        if any(a <= int(p) <= z for a, z in ranges) and not (end and (2000 + int(y), int(mo), int(d)) > end):
            n += 1; b += m == 'bugonpage'
    return n, b
for label, args in [
    ('v4f3:7.2.1.4 (36-61, 110-124)', ('err4f3.textxt', '4f3', [(36, 61), (110, 124)])),
    ('v4f5:7.2.2.1 (63-181, 224-359)', ('err4f5.textxt', '4f5', [(63, 181), (224, 359)])),
    ('v4b:7.2.2.1 (65-184, 416-548) to 2025-04-13', ('err4b.textxt', '4b', [(65, 184), (416, 548)], (2025, 4, 13))),
    ('v4b:7.2.2.1 (65-184, 416-548) all', ('err4b.textxt', '4b', [(65, 184), (416, 548)])),
]:
    print(label, 'rows=%d bugs=%d' % count(*args))
