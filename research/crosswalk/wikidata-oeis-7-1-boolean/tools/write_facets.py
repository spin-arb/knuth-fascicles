#!/usr/bin/env python3
"""Append the Wikidata (and enwiki sitelink) facets of data/placements.tsv to the concept records.

Usage: write_facets.py REPO_ROOT data/placements.tsv data/items-20261208.json
(Copied from research/crosswalk/wikidata-oeis-7-2-2-backtracking/tools/write_facets.py at 7de54b406a; PIN changed.)
For a 'mirror' row the record's existing Wikipedia facet must name the item's enwiki article (else
the row is refused). For a 'new' row an enwiki facet with the same match is added too, unless the
record already has a Wikipedia facet on that article (with or without a section anchor).
Idempotent: a facet whose scheme and code the record already has is not added again.
"""
import csv
import json
import re
import sys
import tomllib

PIN = "research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json"


def esc(s):
    return s.replace("\\", "\\\\").replace('"', '\\"')


def facet(scheme, code, match, standing, evidence):
    return (f'  {{ scheme = "{scheme}", code = "{esc(code)}", match = "{match}", '
            f'standing = "{standing}", evidence = "{esc(evidence)}" }}')


def main(root, ppath, ipath):
    items = json.load(open(ipath))
    fetched, items = items["fetched"], items["items"]
    rows = list(csv.DictReader(open(ppath), delimiter="\t"))
    added = refused = 0
    for r in rows:
        path = f"{root}/inventory/concepts/{r['concept']}.toml"
        text = open(path).read()
        rec = tomllib.loads(text)
        have = {(f["scheme"], f["code"]) for f in rec.get("facets", [])}
        wp = [f["code"] for f in rec.get("facets", []) if f["scheme"] == "wikipedia"]
        it = items[r["qid"]]
        art = it["enwiki"].replace(" ", "_")
        if r["basis"] == "mirror" and not any(c.split("#")[0] == "en:" + art for c in wp):
            print("REFUSED (mirror without article)", r["concept"], r["qid"], file=sys.stderr)
            refused += 1
            continue
        ev_item = (f"Wikidata item '{it['label']}' ({it['description'] or 'no English description'}), "
                   f"enwiki sitelink {('en:' + art) if art else 'none'}, fetched from Special:EntityData "
                   f"rev {it['lastrevid']} {fetched} ({PIN}); match strength is a classification judgement: {r['note']}")
        new = []
        if ("wikidata", r["qid"]) not in have:
            new.append(facet("wikidata", r["qid"], r["match"], "provisional", ev_item))
        if r["basis"] == "new" and art and not any(c.split("#")[0] == "en:" + art for c in wp) \
                and ("wikipedia", "en:" + art) not in have:
            new.append(facet("wikipedia", "en:" + art, r["match"], "provisional",
                             f"enwiki sitelink of Wikidata {r['qid']} ({PIN}); same match as the item: {r['note']}"))
        if not new:
            continue
        m = re.search(r"^facets = \[(.*?)^\]", text, re.S | re.M)
        if m:
            body = m.group(1).rstrip()
            sep = "," if body.strip() and not body.endswith(",") else ""
            text = text[:m.start()] + "facets = [" + body + sep + "\n" + ",\n".join(new) + "\n]" + text[m.end():]
        else:
            m = re.search(r"^facets = \[\]\s*$", text, re.M)
            assert m, path
            text = text[:m.start()] + "facets = [\n" + ",\n".join(new) + "\n]" + text[m.end():]
        try:
            tomllib.loads(text)
        except Exception as e:
            print("TOML", path, e, file=sys.stderr)
            raise
        open(path, "w").write(text)
        added += len(new)
    print(f"facets added {added}; rows refused {refused}", file=sys.stderr)


if __name__ == "__main__":
    main(*sys.argv[1:])
