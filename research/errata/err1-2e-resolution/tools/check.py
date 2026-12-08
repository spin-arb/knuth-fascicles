#!/usr/bin/env python3
"""Independent checks of inventory/errata/err1-2e.ps.gz (LOG.md checks 1, 2, 5 and the sample for
check 3). Shares no code with build_rows.py.

1. Rows: exactly one per entry; ids err1-2e.ps.gz:4..510; page, location, date, printed_key and
   kind equal the head's; standing observed; work v1e2; incorporated by kind (LOG.md 08:15Z).
2. Units re-derived from data/anchors.tsv, stated differently: list every anchor of the row's zone
   as a point in list order (err1-2e has only entry anchors, so list order is ordinal order;
   its printed pages are not monotone in the answers); the row's section is the longest dotted prefix shared by the closest point on each side;
   in the answers only an identical section on both sides counts. A row that is itself an anchor
   takes its anchor's section.
5. Anchors in each zone, in list order, never go backwards in section order (a later anchor's
   section is never wholly before an earlier one's).
3. Prints 20 rows drawn with random.Random(20261208) for the re-read.
Usage (repository root): check.py
"""
import csv
import glob
import random

ROWS = sorted(glob.glob("inventory/errata/err1-2e.ps.gz/*.tsv"))
HEADS = "research/errata/archival-edition-changes/data/err1-2e.heads.tsv"
ANCH = "research/errata/err1-2e-resolution/data/anchors.tsv"
BOUNDS = {"text": (10, 280), "answers": (281, 497)}
INC = "v1 3rd ed. (implied by the list's introduction; not checked row by row)"

problems = []
rows = [r for p in ROWS for r in csv.DictReader(open(p, encoding="utf-8"), delimiter="\t")]
heads = {int(h["ord"]): h for h in csv.DictReader(open(HEADS), delimiter="\t")}
byid = {int(r["id"].rsplit(":", 1)[1]): r for r in rows}
if sorted(byid) != list(range(4, 511)) or len(rows) != 507:
    problems.append("ids are not exactly 4..510 once each")
for n, r in byid.items():
    h = heads[n]
    for f in ("page", "location", "date", "printed_key", "kind"):
        if r[f] != h[f]:
            problems.append("%d %s %r != %r" % (n, f, r[f], h[f]))
    if r["standing"] != "observed" or r["work"] != "v1e2":
        problems.append("%d standing/work" % n)
    if r["incorporated"] != ("unknown" if h["kind"] == "plan" else INC):
        problems.append("%d incorporated" % n)


def zone(n):
    for z, (a, b) in BOUNDS.items():
        if a <= n <= b:
            return z
    return None


anchors = list(csv.DictReader(open(ANCH), delimiter="\t"))
pts = {"text": [], "answers": []}
own = {}
for a in anchors:
    o = int(a["ord"])
    z = zone(o)
    if a["page"] == "-":
        pts[z].append((int(heads[o]["page"]), o, a["section"], False))
        own[o] = a["section"]
    else:
        pts[z].append((int(a["page"]), None, a["section"], True))


def precedes(s, t):
    """s wholly before t in section order (neither contains the other)."""
    if s == t or t.startswith(s + ".") or s.startswith(t + "."):
        return False
    return [int(x) for x in s.split(".")] > [int(x) for x in t.split(".")]


for z, ps in pts.items():
    assert not any(p[3] for p in ps), "page anchor"
    seq = sorted(ps, key=lambda p: p[1])
    for (p1, _, s1, _), (p2, _, s2, _) in zip(seq, seq[1:]):
        if precedes(s1, s2):
            problems.append("anchor order %s p%d then %s p%d" % (s1, p1, s2, p2))


def shared_prefix(s, t):
    a, b = s.split("."), t.split(".")
    k = 0
    while k < min(len(a), len(b)) and a[k] == b[k]:
        k += 1
    return ".".join(a[:k])


for n, r in byid.items():
    z = zone(n)
    if z is None:
        continue
    if n in own:
        want = "v1e2:" + own[n]
    else:
        q = int(r["page"])
        left = [p for p in pts[z] if (p[3] and p[0] < q) or (not p[3] and p[1] < n)]
        right = [p for p in pts[z] if (p[3] and p[0] > q) or (not p[3] and p[1] > n)]
        sec = ""
        if left and right:
            lsec = max(left, key=lambda p: p[1])[2]
            rsec = min(right, key=lambda p: p[1])[2]
            sec = (lsec if lsec == rsec else "") if z == "answers" else shared_prefix(lsec, rsec)
        want = "v1e2:" + sec if sec else ("v1e2:answers" if z == "answers" else "v1e2")
    if r["unit"] != want:
        problems.append("%d unit %s != %s" % (n, r["unit"], want))
    if not r["item"].startswith(r["unit"] + ":") and not r["item"].startswith("v1e2:p"):
        problems.append("%d item %s outside unit" % (n, r["item"]))

print("rows", len(rows), "problems", len(problems))
for p in problems[:40]:
    print("  ", p)
sample = sorted(random.Random(20261208).sample(sorted(byid), 20))
print("re-read sample:", " ".join(map(str, sample)))
