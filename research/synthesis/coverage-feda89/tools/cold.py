"""Cold re-derivation of errata-layer counts from the vendored TeX heads (read-only).

Usage: python3 -I cold.py REPO_ROOT. Independent of the inventory TSVs except for the comparison
columns, which are read last. For each vendored errata file: heads; heads whose location names an
exercise or answer; rows; rows whose item is an exercise or answer locator.
"""
import csv, glob, os, re, sys
root = sys.argv[1]
H = re.compile(r'\\(bugonpage|amendpage|improvepage|planforpage)\s+(\S+)\s([^\n]*)')
print('source\theads\theads_naming_ex_or_ans\trows\trows_item_ex_or_ans')
for f in sorted(glob.glob(root + '/sources/knuth/errata/*.textxt')):
    hs = H.findall(open(f, encoding='latin-1').read())
    named = sum(bool(re.search(r'\b(exercise|answer)s?\b', rest)) for _, _, rest in hs)
    src = os.path.basename(f); rows = ex = 0
    for t in glob.glob(f'{root}/inventory/errata/{src}/*.tsv'):
        for r in csv.DictReader(open(t, newline=''), delimiter='\t'):
            rows += 1; ex += bool(re.search(r':(ex|ans)-', r['item']))
    print(f'{src}\t{len(hs)}\t{named}\t{rows}\t{ex}')
