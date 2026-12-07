"""Independent re-derivation of err4b head fields and units (second reader).

Run from the repository root:  python3 research/verify/err4b-second-reader/tools/reparse.py
Writes research/verify/err4b-second-reader/data/parta.tsv and prints a summary.
Does not import or read the first reader's tools.
"""
import csv, glob, hashlib, os, re, sys

SRC = "sources/knuth/errata/err4b.textxt"
PIN = "bb2ae47e307982105b3a3745e99953cff9568a13f0dd2270ae4b92cac0318994"
OUT = "research/verify/err4b-second-reader/data"

raw = open(SRC, "rb").read()
assert hashlib.sha256(raw).hexdigest() == PIN, "source does not match registry pin"
lines = raw.decode("latin-1").split("\n")

HEAD = re.compile(r"^\\(bugonpage|amendpage|improvepage|planforpage) (\S+?)\.(\S+) (.*) \((\d+)\.(\d+)\.(\d+)\)\s*$")
KIND = {"bugonpage": "bug", "amendpage": "amendment", "improvepage": "improvement", "planforpage": "plan"}
heads = []
for i, l in enumerate(lines, 1):
    if re.match(r"^\\(bugonpage|amendpage|improvepage|planforpage)[^#]", l):
        m = HEAD.match(l)
        assert m, (i, l)
        heads.append((i, m))
print("heads", len(heads))

ROMAN = {"ix": 9, "x": 10, "xi": 11, "xiv": 14, "xv": 15, "v": 5, "vi": 6, "vii": 7, "viii": 8}

def first_page(p):
    return p.split()[0]

# text/appendix spans from the re-retrieved contents (see README, Part A)
TEXT = [(1, 29, "v4b:mpr"), (30, 64, "v4b:7.2.2"), (65, 184, "v4b:7.2.2.1"), (185, 369, "v4b:7.2.2.2"),
        (656, 659, "v4b:appendix-a"), (660, 665, "v4b:appendix-b"), (666, 666, "v4b:appendix-c"),
        (667, 670, "v4b:appendix-d"), (671, 673, "v4b:appendix-e"), (674, 9999, "v4b:index")]

rows = {}
for f in sorted(glob.glob("inventory/errata/err4b.textxt/*.tsv")):
    for r in csv.DictReader(open(f), delimiter="\t"):
        rows[r["id"]] = r
print("rows", len(rows))

# answer numbers named in heads on answer pages, in file order
ans = []
for n, (i, m) in enumerate(heads, 1):
    pg = first_page(m.group(3))
    if pg.isdigit() and 370 <= int(pg) <= 655:
        for a in re.findall(r"answer[s]? \{?(\d+)", m.group(4)):
            ans.append((int(pg), int(a), n))
# section changes are where the answer number drops (numbering restarts per section)
order = ["v4b:mpr", "v4b:7.2.2", "v4b:7.2.2.1", "v4b:7.2.2.2"]
sec_of_page = {}
k = 0; prev = -1; bounds = []
for pg, a, n in ans:
    if a < prev:
        k += 1; bounds.append((pg, a, n))
    prev = a
    sec_of_page.setdefault(pg, set()).add(order[k])
print("answer restarts at (page, answer, ordinal):", bounds)
first = {}; last = {}
for pg, s in sec_of_page.items():
    for x in s:
        first[x] = min(first.get(x, 9999), pg); last[x] = max(last.get(x, 0), pg)
for x in order:
    print("answer pages named for", x, first.get(x), "-", last.get(x))

def unit_for(pg, loc):
    if not pg.isdigit():
        return None
    p = int(pg)
    if 370 <= p <= 655:
        cands = [x for x in order if first[x] <= p <= last[x]]
        return cands[0] if len(cands) == 1 else "|".join(cands) or "gap"
    for a, b, u in TEXT:
        if a <= p <= b:
            return u
    return None

os.makedirs(OUT, exist_ok=True)
w = csv.writer(open(OUT + "/parta.tsv", "w"), delimiter="\t", lineterminator="\n")
w.writerow(["id", "line", "key_ok", "kind_ok", "date_ok", "page_ok", "unit_mine", "unit_row", "unit_ok", "num_ok", "note"])
bad = {"key": 0, "kind": 0, "date": 0, "page": 0, "unit": 0, "num": 0}
unitnone = 0
for n, (i, m) in enumerate(heads, 1):
    if n <= 4:
        continue
    rid = "err4b.textxt:%d" % n
    r = rows.pop(rid)
    key = lines[i - 1][len(m.group(1)) + 2:].strip()
    key_ok = r["printed_key"] == key
    kind_ok = r["kind"] == KIND[m.group(1)]
    y, mo, d = m.group(5), m.group(6), m.group(7)
    date = "20%s-%02d-%02d" % (y, int(mo), int(d))
    date_ok = r["date"] == date
    pg = first_page(m.group(3))
    page_ok = r["page"] == pg or r["page"].split()[0] == pg or r["page"].startswith(pg)
    um = unit_for(pg, m.group(4))
    unit_ok = um is None or um == r["unit"]
    if um is None:
        unitnone += 1
    nums = re.findall(r"(?:exercise|answer)[s]? \{?(\d+)", m.group(4))
    num_ok = all(re.search(r"(ex|ans)-%s\b" % x, r["item"]) for x in nums)
    note = []
    for k2, v in (("key", key_ok), ("kind", kind_ok), ("date", date_ok), ("page", page_ok), ("unit", unit_ok), ("num", num_ok)):
        if not v:
            bad[k2] += 1; note.append(k2)
    if not page_ok:
        note.append("row page %r vs head %r" % (r["page"], m.group(3)))
    w.writerow([rid, i, key_ok, kind_ok, date_ok, page_ok, um or "", r["unit"], unit_ok, num_ok, "; ".join(note)])
print("unmatched rows", list(rows))
print("disagreements", bad, "rows with no derivable unit (roman pages):", unitnone)
