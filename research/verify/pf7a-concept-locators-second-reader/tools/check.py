"""Second reading of the 20 sampled pf7a -> v4f7 concept locators (rule frozen in ../README.md).

Usage: python3 -I check.py REPO FASC7A_TXT OUTDIR
FASC7A_TXT is `pdftotext -layout` of fasc7a.ps.gz (sha256 24ab2d89...) rendered by ghostscript.
Writes OUTDIR/results.tsv (one row per test assertion) and OUTDIR/verdicts.tsv (one row per sample row).
"""
import csv
import re
import sys
import tomllib
from pathlib import Path

repo, txt, out = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])

LIG = {"ﬁ": "fi", "ﬂ": "fl", "ﬀ": "ff", "ﬃ": "ffi", "ﬄ": "ffl"}


def norm(s):
    """Letters-only skeleton. The rendering turns lowercase c and the ligatures fi, fl, ff, ffi, ffl
    into spaces or stray glyphs (amendment 1 in ../README.md), so both sides drop them."""
    for k, v in LIG.items():
        s = s.replace(k, v)
    s = re.sub(r"ff|fi|fl", "", s)
    s = s.replace("c", "")
    s = re.sub(r"[^A-Za-z]", "", s)
    return s.lower()


def has(page, term):
    return norm(term) in page


# --- locate each rendered page's printed folio from its running head / folio line
pages = {}
for chunk in txt.read_text().split("\f"):
    lines = [l for l in chunk.splitlines() if l.strip()]
    if not lines:
        continue
    head = lines[0]
    m = re.match(r"\s*(\d+)\s+COMBINATORIAL SEARCHING", head) or re.search(r"7\.2\.2\.3\s+.*?(\d+)\s*$", head)
    if m:
        pages.setdefault(int(m.group(1)), norm(chunk))
# amendment 1: a rendered page whose head line lacks its folio (wrapped head) takes the folio
# between its two located neighbours, when they differ by exactly 2
chunks = txt.read_text().split("\f")
idx = {}
for i, chunk in enumerate(chunks):
    lines = [l for l in chunk.splitlines() if l.strip()]
    if lines:
        m = re.match(r"\s*(\d+)\s+COMBINATORIAL SEARCHING", lines[0]) or re.search(r"7\.2\.2\.3\s+.*?(\d+)\s*$", lines[0])
        if m:
            idx[i] = int(m.group(1))
for i, chunk in enumerate(chunks):
    if i not in idx and idx.get(i - 1) is not None and idx.get(i + 1) == idx[i - 1] + 2:
        pages.setdefault(idx[i - 1] + 1, norm(chunk))
pages_raw_ok = sorted(pages)

sample = list(csv.DictReader(open(repo / "research/inventory/printed-pf7a-concept-locators/data/second-reader-sample.tsv"), delimiter="\t"))
terms = {r["concept"]: (r["kind"], r["terms"].split("|")) for r in csv.DictReader(open(Path(__file__).parent.parent / "data/terms.tsv"), delimiter="\t")}
unit = tomllib.load(open(repo / "inventory/units/v4f7/7.2.2.3.toml", "rb"))
items = {}
for key in ("algorithms", "theorems", "lemmas", "definitions", "items"):
    for it in unit.get(key, []) or []:
        if isinstance(it, dict) and "id" in it:
            items[it["id"]] = it

# --- err4f7 keys with an explicit old text
err = (repo / "sources/knuth/errata/err4f7.textxt").read_text()
keys = []
for m in re.finditer(r"\\(bugonpage|improvepage|amendpage) 4f7\.(\d+)([^\n]*)\n(.*?)\\endchange", err, re.S):
    body = m.group(4)
    line_no = err[: m.start()].count("\n") + 1
    for part in body.split("\\nl"):
        if "\\becomes" not in part:
            continue
        old = part.split("\\becomes")[0]
        old = re.sub(r"^\s*lines? [^:]*:", "", old.strip())
        plain = re.sub(r"\$[^$]*\$|\\[a-zA-Z@]+|[{}~`'\"]", " ", old)
        runs = re.findall(r"[A-Za-z][A-Za-z ,.;()-]*[A-Za-z]", plain)
        best = max(runs, key=len).strip() if runs else ""
        keys.append((int(m.group(2)), line_no, m.group(3).strip(), best))

rows, verdicts = [], []
for s in sample:
    c, loc = s["concept"], s["printed_locator"]
    pp = [int(p) for p in s["printed_pages"].split(",")]
    kind, ts = terms[c]
    # C: record integrity
    rec = tomllib.load(open(repo / f"inventory/concepts/{c}.toml", "rb"))
    lists = [n for n in ("defined_in", "occurs_in") if loc in rec.get(n, [])]
    pf = [n for n in ("defined_in", "occurs_in") if any(x.startswith("pf7a:") for x in rec.get(n, []))]
    c_ok = bool(lists) and lists == pf
    rows.append((c, "C", loc, f"{lists} vs pf7a in {pf}", "agree" if c_ok else "disagree"))
    # A: draft reading
    if kind == "item":
        it = items.get(loc)
        ip = int(str(it["page"]).split("-")[0]) if it else None
        found = ip in pages and any(has(pages[ip], t) for t in ts)
        a_ok = found and ip in pp
        rows.append((c, "A", f"p.{ip}", f"heading {ts} on draft p.{ip}; item page in listed pages: {ip in pp}", "agree" if a_ok else "disagree"))
        misses = []
    else:
        carried = [p for p in pp if p in pages and any(has(pages[p], t) for t in ts)]
        misses = [p for p in pp if p not in carried]
        a_ok = bool(carried)
        for p in pp:
            rows.append((c, "A", f"p.{p}", f"terms {ts}", "carries" if p in carried else "miss"))
    # B: local page identity from err4f7 old texts
    lo, hi = min(pp) - 1, max(pp) + 1
    b_agree = b_contra = b_uninf = 0
    for (P, ln, where, old) in keys:
        if not (lo <= P <= hi):
            continue
        if len(old) < 8 and len(old.split()) < 2:
            b_uninf += 1
            rows.append((c, "B", f"err4f7.textxt:{ln} 4f7.{P}", f"no usable old text ({where})", "uninformative"))
            continue
        on = [q for q in (P - 1, P, P + 1) if q in pages and has(pages[q], old)]
        if P in on:
            v = "agree"; b_agree += 1
        elif on:
            v = "contradict"; b_contra += 1
        else:
            v = "uninformative"; b_uninf += 1
        rows.append((c, "B", f"err4f7.textxt:{ln} 4f7.{P}", f"old text '{old[:60]}' found on draft {on}", v))
    ok = a_ok and c_ok and b_contra == 0
    note = "" if b_agree else "identity not locally tested"
    verdicts.append((c, loc, s["printed_pages"], "agrees" if ok else "disagrees",
                     "pass" if a_ok else "fail", f"{b_agree}/{b_contra}/{b_uninf}", "pass" if c_ok else "fail",
                     ",".join(map(str, misses)), note))

out.mkdir(parents=True, exist_ok=True)
with open(out / "results.tsv", "w", newline="") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow(["concept", "test", "where", "detail", "result"])
    w.writerows(rows)
with open(out / "verdicts.tsv", "w", newline="") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow(["concept", "printed_locator", "printed_pages", "verdict", "A_draft_reading", "B_agree/contradict/uninformative", "C_record", "page_level_misses", "note"])
    w.writerows(verdicts)
print(f"folios located: {len(pages_raw_ok)} ({pages_raw_ok[0]}..{pages_raw_ok[-1]}); keys with old text: {len(keys)}")
print(f"agree {sum(v[3] == 'agrees' for v in verdicts)}/{len(verdicts)}")
