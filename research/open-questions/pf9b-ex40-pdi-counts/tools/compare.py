"""Compare pdi.c output files with Knuth's perfect_digital_invariants.txt.
usage: python3 -I compare.py KNUTH_TABLE OUT_FILE...  (prints one TSV row per m)"""
import sys, re
table = {}
for line in open(sys.argv[1]):
    s = line.strip()
    if s.isdigit():
        table.setdefault(len(s) - 1, []).append(s)
print("m\tours\tknuth\tagree")
rows = []
for f in sys.argv[2:]:
    sols, m = [], None
    for line in open(f):
        g = re.match(r"# m=(\d+)", line)
        if g: m = int(g.group(1)); continue
        if line.strip(): sols.append(line.strip())
    if m is not None: rows.append((m, sorted(sols)))
for m, ours in sorted(rows):
    k = sorted(table.get(m, [])) if m <= 172 else None
    print(f"{m}\t{len(ours)}\t{'' if k is None else len(k)}\t{'' if k is None else ('yes' if k == ours else 'NO')}")
