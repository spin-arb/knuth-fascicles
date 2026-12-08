#!/usr/bin/env python3
"""Re-check every verdict of data/verdicts.tsv, independently of workbench.py.

1. The vendored err4b.textxt matches its registry digest, and each verdict's page and location
   equal the head of the entry with that ordinal (a fresh regex over the TeX, not entries.py).
2. Each confirmed/page verdict's cue is found on its draft folio (rendered text in DRAFT_DIR,
   folio = PDF page - FRONT); a confirmed verdict's cue lies within 3 text lines of the stated line
   (lines whose first 86 columns are blank are margin notes and do not count).
3. Each changed item is an answer or exercise whose v4b sidecar row puts it on the erratum's page
   (answer_page / page extent, allowing one page of carry-over); the inventory carries item_after
   and standing_after.
Usage (repository root): check.py   (DRAFT_DIR defaults to /tmp/drafts)
"""
import csv
import glob
import hashlib
import os
import re

HERE = "research/errata/err4b-draft-lines"
SRC = "sources/knuth/errata/err4b.textxt"
FRONT = {"pf5a": 6, "pf5b": 5, "pf5c": 6, "pf6a": 8}
DIR = os.environ.get("DRAFT_DIR", "/tmp/drafts")
fails = []


def digest_ok():
    want = [r["sha256"] for r in csv.DictReader(open("sources/registry.tsv"), delimiter="\t")
            if r["id"] == "err4b.textxt"][0]
    return hashlib.sha256(open(SRC, "rb").read()).hexdigest() == want


def heads():
    out = []
    rx = re.compile(r"^\\(bugonpage|bugoverall|amendpage|improvepage|planforpage)\s+4b\.(\S+?),?\s+(.*?)\s*\(\d+\.\d+\.\d+\)\s*$")
    for line in open(SRC, encoding="latin-1"):
        m = rx.match(line.rstrip("\n"))
        if m:
            out.append((m.group(2), m.group(3)))
        elif re.match(r"^\\(bugonpage|amendpage|improvepage|planforpage)\s", line):
            out.append((None, None))
    return out


_pages = {}


def text_lines(d, folio):
    if d not in _pages:
        _pages[d] = open(os.path.join(DIR, "fasc%s.txt" % d[2:]), encoding="utf-8",
                         errors="replace").read().split("\f")
    raw = [l for l in _pages[d][folio + FRONT[d] - 1].split("\n") if l[:86].strip()]
    return raw[1:-1]  # running head, footer date


def near(stated, k, n):
    """stated like '11', '-6', '18-19', '-19..-17'; k is 0-based index of n lines."""
    if stated.startswith("image"):
        return True  # read on the page image, not the text layer
    nums = [int(x) for x in re.findall(r"-?\d+", stated.replace("..", " ").replace("-", " -")
                                       .replace("  -", " -"))] if stated else []
    if not nums:
        return True
    pos = []
    for x in nums:
        pos.append(x - 1 if x > 0 else n + x)
    return min(abs(k - p) for p in pos) <= 3


def sidecar():
    s = {}
    for f in glob.glob("inventory/units/v4b/*.exercises.tsv"):
        for r in csv.DictReader(open(f), delimiter="\t"):
            s[r["item"]] = r
    return s


def extent(e):
    a = [int(x) for x in re.findall(r"\d+", e or "")]
    return (min(a), max(a)) if a else None


def main():
    if not digest_ok():
        fails.append("vendored err4b.textxt digest differs from the registry")
    H = heads()
    inv = {}
    for f in glob.glob("inventory/errata/err4b.textxt/*.tsv"):
        for r in csv.DictReader(open(f), delimiter="\t"):
            inv[r["id"]] = r
    sc = sidecar()
    V = list(csv.DictReader(open(HERE + "/data/verdicts.tsv"), delimiter="\t"))
    for v in V:
        o = int(v["id"].split(":")[1])
        page, loc = H[o - 1]
        if (page, loc) != (v["page"], v["location"]):
            fails.append("%s: head %r %r differs from verdict" % (v["id"], page, loc))
        if v["verdict"] in ("confirmed", "page") and v["folio"].isdigit():
            ls = text_lines(v["draft"], int(v["folio"]))
            hits = [k for k, l in enumerate(ls) if re.search(v["cue"], l)]
            if not hits:
                fails.append("%s: cue %r not on %s folio %s" % (v["id"], v["cue"], v["draft"], v["folio"]))
            elif v["verdict"] == "confirmed" and not any(near(v["draft_line"], k, len(ls)) for k in hits):
                fails.append("%s: cue found on lines %s, not near %s" % (v["id"], [h + 1 for h in hits], v["draft_line"]))
        elif v["verdict"] in ("confirmed", "page"):
            # roman front-matter folio: search the draft's front pages for the cue
            fr = _pages.get(v["draft"]) or text_lines(v["draft"], 1) and _pages[v["draft"]]
            if not any(re.search(v["cue"], p) for p in fr[:FRONT[v["draft"]]]):
                fails.append("%s: cue not in %s front matter" % (v["id"], v["draft"]))
        r = inv[v["id"]]
        if (r["item"], r["standing"]) != (v["item_after"], v["standing_after"]):
            fails.append("%s: inventory has %s/%s" % (v["id"], r["item"], r["standing"]))
        if v["item_after"] != v["item_before"]:
            kind = v["item_after"].rsplit(":", 1)[1]
            s = sc.get(v["item_after"].replace(":ans-", ":ex-"))
            if not s:
                fails.append("%s: no sidecar row for %s" % (v["id"], v["item_after"]))
                continue
            ext = extent(s["answer_page"] if kind.startswith("ans") else s["page"])
            p = int(v["page"])
            if not ext or not (ext[0] <= p <= ext[1] + 1):
                fails.append("%s: page %d outside sidecar extent %s" % (v["id"], p, ext))
    n = {}
    for v in V:
        n[v["verdict"]] = n.get(v["verdict"], 0) + 1
    print("verdicts: %d %s; items changed %d; standing raised %d" % (
        len(V), dict(sorted(n.items())), sum(v["item_after"] != v["item_before"] for v in V),
        sum(v["standing_after"] != v["standing_before"] for v in V)))
    for f in fails:
        print("FAIL", f)
    print("check: %s" % ("ok" if not fails else "%d failure(s)" % len(fails)))
    raise SystemExit(1 if fails else 0)


if __name__ == "__main__":
    main()
