"""Print each sampled row beside its TeX head and body (reading aid; heads as in the err4f2 reader)."""
import re, sys
sys.path.insert(0, "research/verify/err1-second-reader/tools")
from sample import rows
HEAD = re.compile(r"^\\(bugonpage|amendpage|improvepage|planforpage)[^#]")
lines = open("sources/knuth/errata/err1.textxt", encoding="latin-1").read().split("\n")
starts = [i for i, l in enumerate(lines) if HEAD.match(l)]
want = set(sys.argv[1:])
R = {r["id"].split(":")[1]: r for r in rows()}
for n, s in enumerate(starts, 1):
    if str(n) not in want:
        continue
    e = starts[n] if n < len(starts) else len(lines)
    body = [l for l in lines[s:e] if l.strip()][:14]
    r = R[str(n)]
    print(f"### {n} | {r['kind']} p{r['page']} | unit={r['unit']} item={r['item']} nature={r['nature']} st={r['standing']}")
    print("SUM:", r["summary"])
    print("\n".join(body)[:1400])
    print()
