#!/usr/bin/env python3
"""Build inventory/errata/all3-pre.ps.gz/*.tsv from the head table and the annotations.

Head fields (printed_key, kind, date, page, location) come from data/heads.tsv, which heads.py
extracts mechanically from the locally rendered, digest-checked archival list.
Located and interpreted fields come from data/annotations.psv: ord|spec|nature|concepts|summary.

spec, resolved against the Volume 3 contents (research/errata/v1-v3-contents-units/data/contents-v3.tsv):
  p        unit from the contents spans; item = the page (and line, when the head is just `line N`);
  K-N      an item (ex-5, eq-13, fig-12, prog-T, alg-C) of the unit given by the spans;
  S:K-N    an item of an explicitly named unit S (answer pages; a shared start page's earlier side);
  S:p      an explicitly named unit with a page locator;
  @p       front matter (roman pages, the dust jacket's page 0): work-level unit v3, page item.
Suffixes: `!` = decided by a matched pair (data/pairs.tsv) on an answer page, or by an item the
head names on a shared text page; `?` = provisional anywhere.
Standing (LOG.md frozen rule of 10:55Z):
  text pages: observed, except a shared start page (the previous section ends on it) where the
    spec is a bare page with no `!`, which is provisional;
  answer pages (584-747): observed if the unit is `answers` (zone only), if `!` (pair; checked
    against data/pairs.tsv), if rule S decides it (anchors of the section strictly on both sides),
    or by item identity (ITEM_IDENTITY below); otherwise provisional;
  appendices, index, front matter: observed.
Usage (repository root): build_rows.py BASE_COMMIT
"""
import csv
import hashlib
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import answer_sections as AS  # noqa: E402

D = "research/errata/all3-pre-resolution/data/"
HEADS, ANN, PAIRS = D + "heads.tsv", D + "annotations.psv", D + "pairs.tsv"
CACHE = "sources/cache/all3-pre.ps.gz"
SRC = "all3-pre.ps.gz"
OUT = "inventory/errata/all3-pre.ps.gz"
HEADER = ["id", "printed_key", "kind", "date", "work", "page", "location", "unit", "item",
          "nature", "concepts", "incorporated", "standing", "summary"]
NATURES = set("typo math algorithm program exercise answer new-exercise history bibliography "
              "index cross-ref notation wording figure table new-text".split())
INCORPORATED = ("later printing (file note: all of these corrections have been made in subsequent "
                "printings; the list covers the 27th printing of 2011 to the 45th of 2022)")
NEW_PAGE = {"5", "6", "answers", "app-a", "app-b", "app-c", "index"}
ITEM_IDENTITY = {
    105: "steps D5'-D7' of answer 13 replace Algorithm 5.2D' steps; Appendix C places Algorithm 5.2D' on p.618 and err3.textxt:41 observes it there",
    114: "answer 16 of 5.2.3 on p.642 is observed by err3.textxt:42",
    132: "step A7 belongs to the Algorithm 6.4A that Appendix C places on pp.729-730"}
ZONES = [("0-xiv", lambda p: p is None or p < 1), ("1-391", lambda p: 1 <= p <= 391),
         ("392-583", lambda p: 392 <= p <= 583), ("584-747", lambda p: 584 <= p <= 747),
         ("748-782", lambda p: p >= 748)]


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
        return "v3:p%s:l%s" % (page, m.group(1))
    return "v3:p%s" % page


def main():
    base = sys.argv[1]
    reg = {r[0]: r for r in csv.reader(open("sources/registry.tsv"), delimiter="\t")}
    if os.path.exists(CACHE):
        digest = hashlib.sha256(open(CACHE, "rb").read()).hexdigest()
        assert digest == reg[SRC][6], "cached PostScript differs from its pin"
    cs = contents()
    sp = AS.spans(AS.anchors(base))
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
        if n <= 4:  # the introduction's four worked examples, all on the fictitious page 666
            assert h["page"] == "666"
            continue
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
            unit, item, basis = "v3", "v3:p%s" % page, "front"
        else:
            if ":" in spec:
                u, rest = spec.split(":", 1)
            else:
                u, rest = unit_of_page(cs, num), spec
            unit = "v3:" + u
            item = page_item(page, h["location"]) if rest == "p" else "v3:%s:%s" % (u, rest)
            basis = None
        standing = "observed"
        if basis is None and 584 <= num <= 747:
            sec = unit[3:]
            if sec == "answers":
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
            if doubt:
                basis = "shared page"
            elif prev and rest == "p" and not bang:
                standing, basis = "provisional", "shared page"
            else:
                basis = "contents" + (" (shared page, named item)" if prev else "")
            assert unit[3:] == pm or prev, n
        if doubt:
            standing = "provisional"
        tally[(standing, basis)] = tally.get((standing, basis), 0) + 1
        row = {"id": rid, "printed_key": h["printed_key"],
               "kind": h["kind"], "date": h["date"], "work": "v3", "page": page,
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
