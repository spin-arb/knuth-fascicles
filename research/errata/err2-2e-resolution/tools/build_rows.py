#!/usr/bin/env python3
"""Build inventory/errata/err2-2e.ps.gz/*.tsv (rule: LOG.md 07:30Z, 07:40Z, 08:05Z).

Adapted from research/errata/all1-prepre-chapter2-appendices/tools/build_rows.py.
Heads: research/errata/archival-edition-changes/data/err2-2e.heads.tsv (extracted mechanically by
the all1-prepre extractor; re-extracted here, identical). Annotations: data/annotations.psv,
ord|spec|nature|concepts|summary.

spec, resolved against the Volume 2 2nd-edition contents
(research/errata/archival-edition-changes/data/contents-v2e2.tsv) with data/overrides.tsv applied:
  p        unit from the contents spans; item = the page (and line, when the head is just `line N`);
  K-N      an item (ex-5, eq-13, fig-1, alg-S, table-1, ans-7, thm-C) of the unit the spans give;
  S:K-N    an item of an explicitly named unit S;
  S:p      an explicitly named unit with a page locator;
  @p       work-level unit v2e2 with a page locator (front matter; the endpapers).
Suffixes: `!` = the head or body names an item or heading that decides the side of a shared start
page (or, on an answer page, names the answer's section); `?` = provisional.
Answers (pp.516-658): unit v2e2:answers unless the entry names the section (S:ans-N!).
Usage (repository root): build_rows.py
"""
import csv
import hashlib
import os
import re

HEADS = "research/errata/archival-edition-changes/data/err2-2e.heads.tsv"
BASE = "research/errata/err2-2e-resolution/"
ANN = BASE + "data/annotations.psv"
OVERRIDES = BASE + "data/overrides.tsv"
CONTENTS = "research/errata/archival-edition-changes/data/contents-v2e2.tsv"
CACHE = "sources/cache/err2-2e.ps.gz"
SRC = "err2-2e.ps.gz"
WORK = "v2e2"
OUT = "inventory/errata/err2-2e.ps.gz"
HEADER = ["id", "printed_key", "kind", "date", "work", "page", "location", "unit", "item",
          "nature", "concepts", "incorporated", "standing", "summary"]
NATURES = set("typo math algorithm program exercise answer new-exercise history bibliography "
              "index cross-ref notation wording figure table new-text".split())
INCORPORATED = "unknown"
NEW_PAGE = {"3", "4", "answers", "app-a", "app-b", "index"}
ENDPAPERS = {693}
ROMAN = re.compile(r"^[ivxlcdm]+$")
ZONES = [("v-xii", lambda p: p is None),
         ("1-177", lambda p: p is not None and 1 <= p <= 177),
         ("178-515", lambda p: p is not None and 178 <= p <= 515),
         ("516-658", lambda p: p is not None and 516 <= p <= 658),
         ("659-693", lambda p: p is not None and 659 <= p <= 693)]


def contents():
    rows = list(csv.DictReader(open(CONTENTS), delimiter="\t"))
    over = {r["unit"]: r for r in csv.DictReader(open(OVERRIDES), delimiter="\t")}
    out = []
    for r in rows:
        start = int(r["start"])
        o = over.pop(r["unit"], None)
        if o:
            assert o["field"] == "start" and int(o["scan_value"]) == start, o
            start = int(o["value"])
        out.append((start, r["unit"]))
    assert not over, over
    return out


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
    if not before:            # p.1: Chapter 3 and Section 3.1 both start; nothing precedes
        return set(starts), False
    return set(starts) | set(before[-1:]), True


def page_item(page, loc):
    m = re.match(r"^line (-?\d+)$", loc)
    if m:
        return "%s:p%s:l%s" % (WORK, page, m.group(1))
    return "%s:p%s" % (WORK, page)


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
    sections = {n for _, n in cs}
    out = {z: [] for z, _ in ZONES}
    tally = {}
    for h in heads:
        n = int(h["ord"])
        if n <= 3:
            continue          # the three worked examples on p.666 (archival-edition-changes)
        page = h["page"]
        num = int(page) if page.isdigit() else None
        assert num is not None or ROMAN.match(page), (n, page)
        a = ann.pop(n)
        rid = "%s:%d" % (SRC, n)
        assert a["nature"] in NATURES, (n, a["nature"])
        for c in a["concepts"].split(","):
            assert c == "none" or c in concepts, (n, c)
        spec = a["spec"].rstrip("!?")
        bang, doubt = a["spec"].endswith("!"), a["spec"].endswith("?")
        if spec.startswith("@"):
            assert spec == "@p" and (num is None or num in ENDPAPERS), n
            unit, item = WORK, page_item(page, h["location"])
            basis = "front matter" if num is None else "endpapers (outside the contents)"
        else:
            if ":" in spec:
                u, rest = spec.split(":", 1)
                assert u in sections, (n, u)
            else:
                u, rest = unit_of_page(cs, num), spec
            unit = "%s:%s" % (WORK, u)
            item = page_item(page, h["location"]) if rest == "p" else "%s:%s:%s" % (WORK, u, rest)
            cand, shared = candidates(cs, num)
            if 516 <= num <= 658 and u != "answers":
                assert bang and rest.startswith("ans-"), n
                basis = "answer names its section"
            else:
                assert u in cand, (n, u, cand)
                if shared and ":" not in spec and rest != "p":
                    raise AssertionError((n, "item on a shared page needs a named unit"))
                if shared and not bang:
                    basis = "shared page"
                else:
                    basis = "contents" + (" (shared page, named item)" if shared else "")
        standing = "provisional" if (doubt or basis == "shared page") else "observed"
        tally[(standing, basis)] = tally.get((standing, basis), 0) + 1
        row = {"id": rid, "printed_key": h["printed_key"],
               "kind": h["kind"], "date": h["date"], "work": WORK, "page": page,
               "location": h["location"], "unit": unit, "item": item, "nature": a["nature"],
               "concepts": a["concepts"], "incorporated": INCORPORATED, "standing": standing,
               "summary": a["summary"]}
        for z, f in ZONES:
            if f(num):
                out[z].append(row)
                break
        else:
            raise AssertionError((n, page))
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
