#!/usr/bin/env python3
"""Build inventory/errata/err4b.textxt/*.tsv from the vendored errata file and annotations.

Head fields (printed_key, kind, date, page, location) come mechanically from
sources/knuth/errata/err4b.textxt via research/errata/err4f6-resolution/tools/entries.py.
The unit comes from the printed page through data/sections.tsv (the publisher's contents for
text, appendices and index; the file's own answer numbering for the answer pages), unless an
annotation overrides it. Item, nature, concepts and summary come from data/annotations.txt
(compact form documented there). Standing is `observed` when the unit is fixed by
data/sections.tsv (and, for an answer page, the row's page lies in a numbered-answer span),
`provisional` where an annotation says why not; the basis per row goes to data/standing.tsv.
Ordinals 1-4 are Knuth's page-0.666 worked examples and get no row. Rows located only by page
and line (no numbered item) are listed in data/hardcover-check.tsv: the repository holds no copy
of Volume 4B, so those line locators are Knuth's and have not been checked against the book.
Checks: the vendored file's SHA-256 against sources/registry.tsv; every other ordinal annotated
exactly once; every nature in the schema vocabulary; every concept id an existing record; an
answer item lies on an answer page and an exercise item on a text page; no tab, newline or '|'.
Usage: build_rows.py   (from the repository root)
"""
import csv
import hashlib
import importlib.util
import os

SRC = "sources/knuth/errata/err4b.textxt"
OUT = "inventory/errata/err4b.textxt"
HERE = "research/errata/err4b-resolution"
INC = "unknown (the file says most corrections are already in recent printings, not which)"
HEADER = ["id", "printed_key", "kind", "date", "work", "page", "location", "unit", "item",
          "nature", "concepts", "incorporated", "standing", "summary"]
NATURES = set("typo math algorithm program exercise answer new-exercise history bibliography "
              "index cross-ref notation wording figure table new-text".split())
KINDS = {"e": "ex", "a": "ans", "q": "eq", "x": "alg", "t": "table", "f": "fig"}
ROMAN = {"v": 5, "vi": 6, "vii": 7, "viii": 8, "ix": 9, "x": 10, "xi": 11, "xii": 12,
         "xiii": 13, "xiv": 14, "xv": 15, "xvi": 16, "xvii": 17, "xviii": 18}
ZONES = [("front-29", -99, 29), ("30-184", 30, 184), ("185-369", 185, 369),
         ("370-548", 370, 548), ("549-714", 549, 714)]


def pagekey(p):
    """Roman front-matter pages sort before page 1 (as negative numbers)."""
    return -ROMAN[p] if p in ROMAN else int(p)


def load_entries():
    spec = importlib.util.spec_from_file_location(
        "entries", "research/errata/err4f6-resolution/tools/entries.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.entries(SRC)


def sections():
    out = []
    for r in csv.DictReader(open(os.path.join(HERE, "data/sections.tsv")), delimiter="\t"):
        a, b = pagekey(r["first"]), pagekey(r["last"])
        out.append((min(a, b), max(a, b), r["unit"], r["basis"]))
    return out


def annotations():
    ann = {}
    for line in open(os.path.join(HERE, "data/annotations.txt"), encoding="utf-8"):
        line = line.rstrip("\n")
        if not line or line.startswith("#"):
            continue
        f = line.split("|")
        assert 5 <= len(f) <= 6, ("bad annotation (a summary may not contain |)", line)
        o, item, nature, con, summ = f[:5]
        over = dict(kv.split("=", 1) for kv in f[5].split(";")) if len(f) == 6 else {}
        assert int(o) not in ann, o
        ann[int(o)] = dict(item=item, nature=nature, concepts="none" if con == "-" else con,
                           summary=summ, over=over)
    return ann


def item_id(code, unit):
    if code.startswith("p"):
        return "v4b:" + code
    return "%s:%s-%s" % (unit, KINDS[code[0]], code[1:])


def main():
    reg = {r[0]: r for r in csv.reader(open("sources/registry.tsv"), delimiter="\t")}
    digest = hashlib.sha256(open(SRC, "rb").read()).hexdigest()
    assert digest == reg["err4b.textxt"][6], "vendored file differs from its pin"
    secs, ann = sections(), annotations()
    concepts = {f[:-5] for f in os.listdir("inventory/concepts") if f.endswith(".toml")}
    out = {z: [] for z, _, _ in ZONES}
    basis_rows = []
    for n, e in enumerate(load_entries(), 1):
        if e["page"] == "666" and e["work"] == "0":
            assert n <= 4
            continue
        a = ann.pop(n)
        assert a["nature"] in NATURES, (n, a["nature"])
        for c in a["concepts"].split(","):
            assert c == "none" or c in concepts, (n, c)
        page = e["page"].rstrip(",")
        pk = pagekey(page)
        hit = [(u, b) for lo, hi, u, b in secs if lo <= pk <= hi]
        assert len(hit) <= 1, n
        unit, basis = hit[0] if hit else ("unknown", "page in no listed span")
        standing = "observed"
        if "unit" in a["over"]:
            unit = a["over"]["unit"]
            basis = "annotation: the entry's own content names the part (%s)" % unit
        if "standing" in a["over"]:
            standing, reason = a["over"]["standing"].split(":", 1)
            assert standing == "provisional", n
            basis = reason
        assert unit != "unknown" or standing == "provisional", n
        answer_page = 370 <= pk <= 655
        if a["item"][0] == "a":
            assert answer_page or unit.endswith("notes-on-exercises"), (n, page)
        if a["item"][0] == "e":
            assert 1 <= pk <= 369, (n, page)
        if a["item"].startswith("p") and not a["item"].startswith("p" + page):
            raise AssertionError((n, "page item does not match the head", a["item"], page))
        row = {"id": "err4b.textxt:%d" % n, "printed_key": e["key"].split(" ", 1)[1],
               "kind": e["kind"], "date": e["date"], "work": "v4b", "page": page,
               "location": e["loc"], "unit": unit, "item": item_id(a["item"], unit),
               "nature": a["nature"], "concepts": a["concepts"], "incorporated": INC,
               "standing": standing, "summary": a["summary"]}
        for z, lo, hi in ZONES:
            if lo <= pk <= hi:
                out[z].append(row)
                break
        else:
            raise AssertionError((n, page))
        basis_rows.append((row["id"], unit, standing, basis))
    assert not ann, sorted(ann)
    os.makedirs(OUT, exist_ok=True)
    for z, rows in out.items():
        with open(os.path.join(OUT, "p%s.tsv" % z), "w") as fh:
            fh.write("\t".join(HEADER) + "\n")
            for r in rows:
                assert not any(c in r[h] for h in HEADER for c in "\t\n|"), r["id"]
                fh.write("\t".join(r[h] for h in HEADER) + "\n")
        print(z, len(rows))
    with open(os.path.join(HERE, "data/hardcover-check.tsv"), "w") as fh:
        fh.write("id\tpage\tlocation\titem\n")
        for z in out.values():
            for r in z:
                if r["item"].startswith("v4b:p"):
                    fh.write("\t".join((r["id"], r["page"], r["location"], r["item"])) + "\n")
    with open(os.path.join(HERE, "data/standing.tsv"), "w") as fh:
        fh.write("id\tunit\tstanding\tbasis\n")
        for r in basis_rows:
            fh.write("\t".join(r) + "\n")


if __name__ == "__main__":
    main()
