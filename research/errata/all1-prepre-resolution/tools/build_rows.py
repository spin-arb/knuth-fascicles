#!/usr/bin/env python3
"""Build inventory/errata/all1-prepre.ps.gz/p465-618.tsv (answer pages only, LOG.md 05:07Z) from the head table and the annotations.

Head fields (printed_key, kind, date, page, location) come from data/heads.tsv, which heads.py
extracts mechanically from the locally rendered, digest-checked archival list.
Located and interpreted fields come from data/annotations.psv: ord|spec|nature|concepts|summary.

spec, resolved against the Volume 1 contents (research/errata/v1-v3-contents-units/data/contents-v1.tsv):
  p        unit from the contents spans; item = the page (and line, when the head is just `line N`);
  K-N      an item (ex-5, eq-13, fig-12, prog-T, alg-C) of the unit given by the spans;
  S:K-N    an item of an explicitly named unit S (answer pages; a shared start page's earlier side);
  S:p      an explicitly named unit with a page locator;
  @p       front matter (roman pages, the dust jacket's page 0): work-level unit v1, page item.
Suffixes: `!` = decided by a matched pair (data/pairs.tsv) on an answer page, or by an item the
head names on a shared text page; `?` = provisional anywhere.
Standing (LOG.md frozen rule and its 05:05Z amendment):
  text pages: observed, except a shared start page (the previous section ends on it) where the
    spec is a bare page with no `!`, which is provisional;
  answer pages (466-618): observed if the unit is `answers` (zone only), if `!` (pair; checked
    against data/pairs.tsv), if rule S decides it (anchors of the section strictly on both sides),
    or by item identity (ITEM_IDENTITY below); otherwise provisional; p.465 (epigraph page before
    the first answer page) is provisional;
  appendices, index, front matter: observed.
Usage (repository root): build_rows.py BASE_COMMIT
"""
import csv
import hashlib
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import answer_sections as AS  # this investigation's copy: both pair tables  # noqa: E402

D = "research/errata/all1-prepre-resolution/data/"
HEADS, ANN, PAIRS = D + "heads.tsv", D + "annotations.psv", D + "pairs.tsv"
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
ITEM_IDENTITY = {}
ZONES = [("465-618", lambda p: p is not None and 465 <= p <= 618)]
# 2.3.1's Appendix C anchors for Program C (pp.572-573) are contradicted by answer numbering
# (README, findings): 2.3.1's answers 30-31 (p.570) and 37 (p.571) precede an answer 12 on p.572.
# Rule S is therefore not used for 2.3.1 beyond p.571.
DROP = {("2.3.1", 572), ("2.3.1", 573)}


def contents():
    rows = list(csv.DictReader(open(AS.CONTENTS), delimiter="\t"))
    return [(int(r["start"]), r["unit"]) for r in rows]


def unit_of_page(cs, p):
    u = None
    for start, name in cs:
        if p >= start:
            u = name
    return u


def shared_prev(cs, p):
    """If p is the start page of an entry and an earlier entry has text before p, return it."""
    starts = [(s, n) for s, n in cs if s == p]
    if not starts or starts[-1][1] in NEW_PAGE:
        return None
    before = [(s, n) for s, n in cs if s < p]
    return before[-1][1] if before else None


def page_item(page, loc):
    m = re.match(r"^lines? (-?\d+)\b", loc)
    if m and not re.match(r"^lines? -?\d+ (of|in|after|before|and|--|thru)\b", loc):
        return "v1:p%s:l%s" % (page, m.group(1))
    return "v1:p%s" % page


def main():
    base = sys.argv[1]
    reg = {r[0]: r for r in csv.reader(open("sources/registry.tsv"), delimiter="\t")}
    if os.path.exists(CACHE):
        digest = hashlib.sha256(open(CACHE, "rb").read()).hexdigest()
        assert digest == reg[SRC][6], "cached PostScript differs from its pin"
    cs = contents()
    sp = AS.spans([a for a in AS.anchors(base) if (a[1], a[0]) not in DROP])
    pairs = {r["answer_row"]: r for r in csv.DictReader(open(PAIRS), delimiter="\t")}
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
        if h["page"] == "666":
            assert n <= 4
            continue
        if not (h["page"].isdigit() and 465 <= int(h["page"]) <= 618):
            continue      # outside this take (handed off, README)
        a = ann.pop(n)
        rid = "%s:%d" % (SRC, n)
        assert a["nature"] in NATURES, (n, a["nature"])
        for c in a["concepts"].split(","):
            assert c == "none" or c in concepts, (n, c)
        spec = a["spec"].rstrip("!?")
        bang, doubt = a["spec"].endswith("!"), a["spec"].endswith("?")
        page = h["page"]
        num = int(page) if page.isdigit() else None
        if spec == "@p" or num is None or num == 0:
            assert spec == "@p", n
            unit, item, basis = "v1", "v1:p%s" % page, "front"
        else:
            if ":" in spec:
                u, rest = spec.split(":", 1)
            else:
                u, rest = unit_of_page(cs, num), spec
            unit = "v1:" + u
            item = page_item(page, h["location"]) if rest == "p" else "v1:%s:%s" % (u, rest)
            basis = None
        standing = "observed"
        if basis is None and 465 <= num <= 618:
            sec = unit[3:]
            if num == 465:
                standing, basis = "provisional", "epigraph page"
            elif sec == "answers":
                basis = "answers zone"
            elif bang:
                assert rid in pairs and pairs[rid]["section"] == sec \
                    and int(pairs[rid]["answer_page"]) == num, (n, sec)
                basis = "pair"
            elif AS.decide(sp, sec, num):
                basis = "rule S"
            elif n in ITEM_IDENTITY:
                basis = "item identity"
            else:
                standing, basis = "provisional", "numbering and topic"
        elif basis is None:
            pm = unit_of_page(cs, num)
            prev = shared_prev(cs, num)
            assert unit[3:] in (pm, prev), (n, unit, pm, prev)
            if prev and rest == "p" and not bang:
                standing, basis = "provisional", "shared page"
            else:
                basis = "contents" + (" (shared page, named item)" if prev else "")
            assert unit[3:] == pm or prev, n
        if doubt:
            standing = "provisional"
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
