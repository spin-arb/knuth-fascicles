#!/usr/bin/env python3
"""Check concept records against inventory/README.md's schema (a reading aid, not a CI gate).

Checks every inventory/concepts/*.toml (or the ids given): parses; required keys; type, relation,
facet scheme, SKOS match and standing values from the README's vocabularies; every
defined_in/occurs_in unit id has a unit record; every relation target is a concept record or is
listed in the record's trailing '# targets not (yet) recorded' comment; every facet has evidence.
Run from the repository root: python3 .../check_concepts.py [concept-id ...]
"""
import pathlib
import re
import sys
import tomllib

TYPES = {"algorithm", "data-structure", "problem", "mathematical-object", "theorem", "technique",
         "notation", "sequence", "machine", "program", "puzzle", "historical-note"}
RELS = {"defines", "uses", "requires", "generalises", "specialises", "variant-of", "implements",
        "solves", "applied-to", "reduces-to", "proves", "analyses", "counts", "exemplifies",
        "attributed-to", "named-after", "incorporated-into", "corrects"}
MATCH = {"exactMatch", "closeMatch", "broadMatch", "narrowMatch", "relatedMatch"}
STANDING = {"observed", "provisional", "conjecture", "unknown"}
SCHEMES = {"msc2020", "acm-ccs-2012", "oeis", "wikidata", "wikipedia", "nlab", "mathworld",
           "zbmath", "nist-dads", "knuth-programs"}


def unit_exists(uid):
    work, _, section = uid.partition(":")
    section = section.split(":")[0]
    return (pathlib.Path("inventory/units") / work / f"{section}.toml").exists()


def main(ids):
    root = pathlib.Path("inventory/concepts")
    known = {p.stem for p in root.glob("*.toml")}
    errors = 0
    for cid in ids or sorted(known):
        text = (root / f"{cid}.toml").read_text()
        d = tomllib.loads(text)
        problems = []
        if d.get("id") != cid:
            problems.append("id does not match file name")
        for k in ("label", "type", "summary", "defined_in", "relations", "facets"):
            if k not in d:
                problems.append(f"missing {k}")
        if d.get("type") not in TYPES:
            problems.append(f"type {d.get('type')!r}")
        for u in d.get("defined_in", []) + d.get("occurs_in", []):
            if not unit_exists(u):
                problems.append(f"no unit record for {u}")
        m = re.search(r"# targets not \(yet\) recorded as concepts: (.*)", text)
        listed = set() if not m or m.group(1).strip() == "none" else {x.strip() for x in m.group(1).split(",")}
        for r in d.get("relations", []):
            if r.get("rel") not in RELS:
                problems.append(f"relation {r.get('rel')!r}")
            if r.get("standing") not in STANDING or not r.get("evidence"):
                problems.append(f"relation to {r.get('to')} lacks standing/evidence")
            if r.get("to") not in known and r.get("to") not in listed:
                problems.append(f"unlisted missing target {r.get('to')}")
        for f in d.get("facets", []):
            if f.get("scheme") not in SCHEMES or f.get("match") not in MATCH or f.get("standing") not in STANDING:
                problems.append(f"facet {f}")
            if not f.get("evidence") or not f.get("code"):
                problems.append(f"facet without code/evidence: {f.get('scheme')}")
            if f.get("scheme") == "msc2020" and not re.fullmatch(r"\d\d[A-Z-][0-9x]{2}", f["code"]):
                problems.append(f"msc code form {f['code']}")
            if f.get("scheme") == "oeis" and not re.fullmatch(r"A\d{6}", f["code"]):
                problems.append(f"oeis code form {f['code']}")
            if f.get("scheme") == "wikidata" and not re.fullmatch(r"Q\d+", f["code"]):
                problems.append(f"wikidata code form {f['code']}")
        for p in problems:
            print(f"{cid}: {p}")
        errors += len(problems)
    print("problems:", errors)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
