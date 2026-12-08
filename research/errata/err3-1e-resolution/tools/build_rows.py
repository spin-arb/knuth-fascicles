#!/usr/bin/env python3
"""Build inventory/errata/err3-1e.ps.gz/*.tsv (rule: LOG.md 08:01Z, 08:25Z, 08:10Z).

Heads: research/errata/archival-edition-changes/data/err3-1e.heads.tsv (extracted mechanically by
the all1-prepre extractor; re-extracted this session, identical). Annotations:
data/annotations.psv, ord|spec|nature|concepts|summary. Anchors: data/anchors.tsv.

No free pagination source exists for Volume 3, 1st edition, so units come only from anchors (entries
that name their own section, LOG.md A1-A5) by the LCA rule: a row lies between its nearest anchors
in list order, hence in the lowest common ancestor of their sections.
spec: `p` (page item), an item such as `ex-19` (used only when the row's unit is the deepest section
named by an anchor; otherwise the page item), or `@p` (work-level page item: front matter,
endpapers).
Zones (LOG.md 08:10Z): front matter ords 4-7; text ords 8-446; answers ords 447-699; appendices
and index ords 700-708.
Usage (repository root): build_rows.py
"""
import csv
import hashlib
import os
import re

HEADS = "research/errata/archival-edition-changes/data/err3-1e.heads.tsv"
BASE = "research/errata/err3-1e-resolution/"
ANN = BASE + "data/annotations.psv"
ANCHORS = BASE + "data/anchors.tsv"
CACHE = "sources/cache/err3-1e.ps.gz"
SRC = "err3-1e.ps.gz"
WORK = "v3e1"
OUT = "inventory/errata/err3-1e.ps.gz"
HEADER = ["id", "printed_key", "kind", "date", "work", "page", "location", "unit", "item",
          "nature", "concepts", "incorporated", "standing", "summary"]
NATURES = set("typo math algorithm program exercise answer new-exercise history bibliography "
              "index cross-ref notation wording figure table new-text".split())
ZONE = [("front", 4, 7), ("text", 8, 446), ("answers", 447, 699), ("back", 700, 708)]
NAMED_BACK = {706: "index"}     # ord 706 names the index of Volume 3 as its subject
NOT_DONE = {7, 343, 446}        # plans for Sections 6.2.5 and 6.6 (LOG.md 08:10Z)
NOT_DONE_TEXT = ("not in v3 2nd ed. (planned section absent: the 2nd-edition contents end "
                 "Chapter 6 at 6.5, v3-contents-scan)")
ROMAN = re.compile(r"^[ivxlcdm]+$")


def zone_of(n):
    for z, a, b in ZONE:
        if a <= n <= b:
            return z
    raise AssertionError(n)


def key(s):
    return tuple(int(x) for x in s.split("."))


def lca(a, b):
    ka, kb = key(a), key(b)
    out = []
    for x, y in zip(ka, kb):
        if x != y:
            break
        out.append(x)
    return ".".join(map(str, out)) or None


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
    heads = {int(h["ord"]): h for h in csv.DictReader(open(HEADS), delimiter="\t")}
    anchors = list(csv.DictReader(open(ANCHORS), delimiter="\t"))
    named = {int(a["ord"]): a["section"] for a in anchors if a["page"] == "-"}
    pages = [(int(a["page"]), a["section"], zone_of(int(a["ord"]))) for a in anchors
             if a["page"] != "-"]
    named_secs = {a["section"] for a in anchors}
    ann = {}
    for line in open(ANN, encoding="utf-8"):
        f = line.rstrip("\n").split("|", 4)
        assert len(f) == 5, line
        assert int(f[0]) not in ann, f[0]
        ann[int(f[0])] = dict(zip("ord spec nature concepts summary".split(), f))
    concepts = {f[:-5] for f in os.listdir("inventory/concepts") if f.endswith(".toml")}

    def neighbours(n, z):
        """Nearest anchor sections before and after row n in zone z (entry and page anchors)."""
        q = int(heads[n]["page"])
        before, after = [], []
        for o, s in named.items():
            if zone_of(o) != z or o == n:
                continue
            (before if o < n else after).append(((int(heads[o]["page"]), o), s))
        for p, s, pz in pages:
            if pz != z or p == q:
                continue
            (before if p < q else after).append(((p, 0 if p < q else 10 ** 6), s))
        b = max(before)[1] if before else None
        a = min(after)[1] if after else None
        return b, a

    out = {"front": [], "text": [], "answers": [], "back": []}
    tally = {}
    for n in sorted(heads):
        if n <= 3:
            continue          # the three worked examples on p.666 (archival-edition-changes)
        h = heads[n]
        page = h["page"]
        a = ann.pop(n)
        z = zone_of(n)
        assert a["nature"] in NATURES, (n, a["nature"])
        for c in a["concepts"].split(","):
            assert c == "none" or c in concepts, (n, c)
        spec = a["spec"]
        if z == "front" or spec == "@p":
            assert spec == "@p" and (ROMAN.match(page) or n == 708), n
            unit, basis = WORK, "front matter" if z == "front" else "endpapers"
        elif z == "back":
            unit = WORK + ":" + NAMED_BACK[n] if n in NAMED_BACK else WORK
            basis = "named back matter" if n in NAMED_BACK else "back matter, unnamed"
        else:
            assert page.isdigit(), n
            if n in named:
                sec, basis = named[n], "anchor"
            else:
                b, f = neighbours(n, z)
                if z == "answers":
                    sec = b if (b is not None and b == f) else None
                    basis = "answers, same-section anchors" if sec else "answers"
                else:
                    sec = lca(b, f) if (b and f) else None
                    basis = "LCA" if sec else "one-sided or no common section"
            if sec is None:
                unit = WORK + (":answers" if z == "answers" else "")
            else:
                unit = "%s:%s" % (WORK, sec)
        sec = unit.split(":", 1)[1] if unit.count(":") == 1 else None
        if spec in ("p", "@p") or sec is None or sec not in named_secs or sec in ("answers", "index"):
            item = page_item(page, h["location"])
        else:
            item = "%s:%s" % (unit, spec)
        tally[(z, basis)] = tally.get((z, basis), 0) + 1
        row = {"id": "%s:%d" % (SRC, n), "printed_key": h["printed_key"],
               "kind": h["kind"], "date": h["date"], "work": WORK, "page": page,
               "location": h["location"], "unit": unit, "item": item, "nature": a["nature"],
               "concepts": a["concepts"],
               "incorporated": NOT_DONE_TEXT if n in NOT_DONE else "unknown",
               "standing": "observed", "summary": a["summary"]}
        out[z].append(row)
    assert not ann, sorted(ann)
    os.makedirs(OUT, exist_ok=True)
    names = {"front": "pviii-x", "text": "p5-570", "answers": "p571-700", "back": "p702-727"}
    for z, rows in out.items():
        with open(os.path.join(OUT, names[z] + ".tsv"), "w") as fh:
            fh.write("\t".join(HEADER) + "\n")
            for r in rows:
                assert not any(c in r[k] for k in HEADER for c in "\t\n\r"), r["id"]
                fh.write("\t".join(r[k] for k in HEADER) + "\n")
        print(z, len(rows))
    for k in sorted(tally):
        print(k, tally[k])


if __name__ == "__main__":
    main()
