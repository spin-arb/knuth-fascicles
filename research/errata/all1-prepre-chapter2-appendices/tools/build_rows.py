#!/usr/bin/env python3
"""Build inventory/errata/all1-prepre.ps.gz/p232-464.tsv and p619-630.tsv (LOG.md 06:46Z).

The all1-prepre-chapter1 builder (research/errata/all1-prepre-chapter1/tools/build_rows.py)
unchanged except for the zones (pp.232-464, Chapter 2; pp.619-630, appendices and index) and one
named-unit exception: ord 611 names the existing index at "page 628 and following", the index's
start before the 27th printing inserted Appendix C there (ord 609); the printed contents spans are
of the later printing, so that row's unit comes from the entry's own words.
Heads come from research/errata/all1-prepre-resolution/data/heads.tsv (extracted mechanically by
that investigation's heads.py from the digest-checked list; re-extracted here, identical).
Annotations: data/annotations.psv, ord|spec|nature|concepts|summary.

spec, resolved against research/errata/v1-v3-contents-units/data/contents-v1.tsv:
  p        unit from the contents spans; item = the page (and line, when the head is just `line N`);
  K-N      an item (ex-5, eq-13, fig-12, prog-A, alg-I, table-1) of the unit given by the spans;
  S:K-N    an item of an explicitly named unit S (a shared start page's earlier or later side);
  S:p      an explicitly named unit with a page locator;
  @p       front matter (roman pages): work-level unit v1, page item.
Suffixes: `!` = the head names an item (an exercise, a named section line, an equation) that
decides the side of a shared start page; `?` = provisional.
Standing: text pages observed, except a shared start page (the previous section ends on it, or
several sections start on it) with a bare page spec and no `!`, which is provisional; front matter
observed.
Usage (repository root): build_rows.py
"""
import csv
import hashlib
import os
import re
import sys

HEADS = "research/errata/all1-prepre-resolution/data/heads.tsv"
ANN = "research/errata/all1-prepre-chapter2-appendices/data/annotations.psv"
CONTENTS = "research/errata/v1-v3-contents-units/data/contents-v1.tsv"
CACHE = "sources/cache/all1-prepre.ps.gz"
SRC = "all1-prepre.ps.gz"
OUT = "inventory/errata/all1-prepre.ps.gz"
HEADER = ["id", "printed_key", "kind", "date", "work", "page", "location", "unit", "item",
          "nature", "concepts", "incorporated", "standing", "summary"]
NATURES = set("typo math algorithm program exercise answer new-exercise history bibliography "
              "index cross-ref notation wording figure table new-text".split())
INCORPORATED = ("later printing (file note: all of these corrections have been made in subsequent "
                "printings; the list runs from the first printing of 1997 to January 2011)")
NEW_PAGE = {"1", "2", "answers", "app-a", "app-b", "app-c", "index"}
ZONES = [("232-464", lambda p: p is not None and 232 <= p <= 464),
         ("619-630", lambda p: p is not None and 619 <= p <= 630)]
PRE27_INDEX = {611}   # the old index start page, named by the entry (see docstring)


def contents():
    rows = list(csv.DictReader(open(CONTENTS), delimiter="\t"))
    return [(int(r["start"]), r["unit"]) for r in rows]


def unit_of_page(cs, p):
    u = None
    for start, name in cs:
        if p >= start:
            u = name
    return u


def candidates(cs, p):
    """Units that may hold text on page p: every unit starting on p, and the unit before them."""
    starts = [n for s, n in cs if s == p]
    if not starts:
        return {unit_of_page(cs, p)}, False
    if starts[-1] in NEW_PAGE:
        return {starts[-1]}, False
    before = [n for s, n in cs if s < p]
    if not before:            # p.1: nothing precedes Chapter 1 and Section 1.1
        return {starts[-1]}, False
    return set(starts) | set(before[-1:]), True


def page_item(page, loc):
    m = re.match(r"^lines? (-?\d+)\b", loc)
    if m and not re.match(r"^lines? -?\d+ (of|in|after|before|and|--|thru|through|from)\b", loc):
        return "v1:p%s:l%s" % (page, m.group(1))
    return "v1:p%s" % page


def main():
    reg = {r[0]: r for r in csv.reader(open("sources/registry.tsv"), delimiter="\t")}
    if os.path.exists(CACHE):
        digest = hashlib.sha256(open(CACHE, "rb").read()).hexdigest()
        assert digest == reg[SRC][6], "cached PostScript differs from its pin"
    cs = contents()
    heads = list(csv.DictReader(open(HEADS), delimiter="\t"))
    ann = {}
    for line in open(ANN, encoding="utf-8"):
        f = line.rstrip("\n").split("|", 4)
        assert len(f) == 5, line
        assert int(f[0]) not in ann, f[0]
        ann[int(f[0])] = dict(zip("ord spec nature concepts summary".split(), f))
    concepts = {f[:-5] for f in os.listdir("inventory/concepts") if f.endswith(".toml")}
    out = {z: [] for z, _ in ZONES}
    tally = {}
    for h in heads:
        n = int(h["ord"])
        page = h["page"]
        if page == "666":
            continue
        num = int(page) if page.isdigit() else None
        if num is None or not any(f(num) for _, f in ZONES):
            continue      # outside this take (resolved by earlier takes)
        a = ann.pop(n)
        rid = "%s:%d" % (SRC, n)
        assert a["nature"] in NATURES, (n, a["nature"])
        for c in a["concepts"].split(","):
            assert c == "none" or c in concepts, (n, c)
        spec = a["spec"].rstrip("!?")
        bang, doubt = a["spec"].endswith("!"), a["spec"].endswith("?")
        if ":" in spec:
            u, rest = spec.split(":", 1)
        else:
            u, rest = unit_of_page(cs, num), spec
        unit = "v1:" + u
        item = page_item(page, h["location"]) if rest == "p" else "v1:%s:%s" % (u, rest)
        cand, shared = candidates(cs, num)
        if n in PRE27_INDEX:
            assert u == "index" and bang, n
            basis = "named unit (pre-27th-printing index page)"
        else:
            assert u in cand, (n, u, cand)
            if shared and rest == "p" and not bang:
                basis = "shared page"
            else:
                basis = "contents" + (" (shared page, named item)" if shared else "")
        standing = "provisional" if (doubt or basis == "shared page") else "observed"
        tally[(standing, basis)] = tally.get((standing, basis), 0) + 1
        row = {"id": rid, "printed_key": h["printed_key"],
               "kind": h["kind"], "date": h["date"], "work": "v1", "page": page,
               "location": h["location"], "unit": unit, "item": item, "nature": a["nature"],
               "concepts": a["concepts"], "incorporated": INCORPORATED, "standing": standing,
               "summary": a["summary"]}
        for z, f in ZONES:
            if f(num):
                out[z].append(row)
                break
    assert not ann, sorted(ann)
    os.makedirs(OUT, exist_ok=True)
    for z, rows in out.items():
        with open(os.path.join(OUT, "p%s.tsv" % z), "w") as fh:
            fh.write("\t".join(HEADER) + "\n")
            for r in rows:
                assert not any(c in r[k] for k in HEADER for c in "\t\n\r"), r["id"]
                fh.write("\t".join(r[k] for k in HEADER) + "\n")
        print(z, len(rows))
    for k in sorted(tally):
        print(k, tally[k])


if __name__ == "__main__":
    main()
