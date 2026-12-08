"""Summarise M2 output and compare with M1 and the claims of answer 37."""
import ast, sys
m2 = [l.rstrip("\n").split("\t") for l in open(sys.argv[1])]
by = {int(r[1]): int(r[4]) for r in m2}
closed = sum(int(r[6]) for r in m2)
hist = {}
best = (0, [])
for r in m2:
    for k, n in ast.literal_eval(r[8]):
        hist[k] = hist.get(k, 0) + n
    b, tours = int(r[10]), ast.literal_eval(r[11])
    if b > best[0]: best = (b, tours)
    elif b == best[0]: best = (b, best[1] + tours)
tot = sum(by.values())
row = lambda i: [by[8 * i + c] for c in range(8)]
checks = [
    ("C1 row-1 cells 1-4", row(0)[:4], [7630, 2740, 2066, 3108]),
    ("C2 row-2 cells 1-4", row(1)[:4], [0, 0, 0, 0]),
    ("C3 total", tot, 62176),
    ("C3 symmetry factor 4: total == 4*sum(C1)", tot, 4 * sum(row(0)[:4])),
    ("C4 closed tours", closed, 0),
    ("C5 single-cycle tours", hist.get(1), 1904),
    ("C6 max cycles", best[0], 12),
    ("C6 tours attaining max", len(best[1]), 2),
]
if len(best[1]) == 2:
    a, b = best[1]
    checks.append(("C6 relation t'_k = 31 - t_(31-k)", b == [31 - a[31 - k] for k in range(32)] or a == [31 - b[31 - k] for k in range(32)], True))
for name, got, want in checks:
    print(f"{name}\tgot={got}\tprinted={want}\t{'agrees' if got == want else 'DISAGREES'}")
print("rows", [row(i) for i in range(4)])
print("hist", sorted(hist.items()))
print("max tours", best[1])
