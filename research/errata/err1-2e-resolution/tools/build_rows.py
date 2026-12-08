#!/usr/bin/env python3
"""Build inventory/errata/err1-2e.ps.gz/*.tsv (rule: LOG.md 08:15Z, which adopts the err3-1e rule
of research/errata/err3-1e-resolution/LOG.md 08:01Z with its 08:03Z amendment; zones LOG.md).

Heads: research/errata/archival-edition-changes/data/err1-2e.heads.tsv (extracted mechanically by
the all1-prepre extractor; re-extracted this session, identical). Annotations:
data/annotations.psv, ord|spec|nature|concepts|summary. Anchors: data/anchors.tsv.

No free pagination source exists for Volume 1, 2nd edition, so units come only from anchors
(entries that name their own section, A1-A5) by the LCA rule: a row lies between its nearest
anchors in list order, hence in the lowest common ancestor of their sections. err1-2e has no page
(A5) anchors, so list order is ordinal order.
spec: `p` (page item), an item such as `ex-19` or `ans-7` (used only when the row's unit is the
deepest section named by an anchor; otherwise the page item), or `@p` (work-level page item:
front matter, endpapers).
Zones (LOG.md): front matter ords 4-9; text ords 10-280; answers ords 281-497; appendices and
index ords 498-510.
incorporated: bugs and amendments `v1 3rd ed. (implied ...)`; plans `unknown` (no plan names a
planned section, so the 3rd-edition contents settle none).
Usage (repository root): build_rows.py
"""
import csv
import hashlib
import os
import re

HEADS = "research/errata/archival-edition-changes/data/err1-2e.heads.tsv"
BASE = "research/errata/err1-2e-resolution/"
ANN = BASE + "data/annotations.psv"
ANCHORS = BASE + "data/anchors.tsv"
CACHE = "sources/cache/err1-2e.ps.gz"
SRC = "err1-2e.ps.gz"
WORK = "v1e2"
OUT = "inventory/errata/err1-2e.ps.gz"
HEADER = ["id", "printed_key", "kind", "date", "work", "page", "location", "unit", "item",
          "nature", "concepts", "incorporated", "standing", "summary"]
NATURES = set("typo math algorithm program exercise answer new-exercise history bibliography "
              "index cross-ref notation wording figure table new-text".split())
ZONE = [("front", 4, 9), ("text", 10, 280), ("answers", 281, 497), ("back", 498, 510)]
NAMED_BACK = {508: "index"}     # ord 508 names the index of Volume 1 as its subject
INC = "v1 3rd ed. (implied by the list's introduction; not checked row by row)"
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

    assert not pages, "err1-2e has no page anchors; list order is ordinal order"

    def neighbours(n, z):
        """Nearest anchor sections before and after row n in zone z, in list (ordinal) order."""
        before = [(o, s) for o, s in named.items() if zone_of(o) == z and o < n]
        after = [(o, s) for o, s in named.items() if zone_of(o) == z and o > n]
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
            assert spec == "@p" and (ROMAN.match(page) or n == 510), n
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
               "incorporated": "unknown" if h["kind"] == "plan" else INC,
               "standing": "observed", "summary": a["summary"]}
        out[z].append(row)
    assert not ann, sorted(ann)
    os.makedirs(OUT, exist_ok=True)
    names = {"front": "pv-xxi", "text": "p1-463", "answers": "p465-606", "back": "p608-637"}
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
