#!/usr/bin/env python3
"""Write unit records for Volume 1 Fascicle 1 from the located structure.

Inputs: data/v1f1-structure.json (build_v1f1.py), the cached pages.json (pagetext.py) for
cross-reference extraction, and data/items.json (the curated item list: every entry carries the
printed page where it was read; see LOG.md for how each was located and checked).
Output: inventory/units/v1f1/<section>.toml and _work.toml. Locators, Knuth's names and our own
short notes only.

Usage: records_v1f1.py STRUCTURE PAGES ITEMS OUTDIR
"""
import collections
import json
import re
import sys

SRC = "sources/registry.tsv:fasc1.ps.gz"
EDITION = "v1f1 zeroth printing (revision 15), 15 Feb 2004 draft (fasc1.ps.gz)"

REFS = [
    ("section", re.compile(r"\bSections?\s+(\d+(?:\.\d+)+´?)")),
    ("algorithm", re.compile(r"\bAlgorithms?\s+(\d+(?:\.\d+)+´?[A-Z])\b")),
    ("program", re.compile(r"\bPrograms?\s+(\d+(?:\.\d+)+´?[A-Z])\b")),
    ("exercise", re.compile(r"\bexercises?\s+(\d+(?:\.\d+)+´?)[–{-](\d+)")),
    ("equation", re.compile(r"\bEq\.\s+(\d+(?:\.\d+)+´?)[–{-]\((\d+)\)")),
    ("table", re.compile(r"\bTable\s+(\d+(?:\.\d+)+´?)[–{-](\d+)")),
    ("chapter", re.compile(r"\bChapter\s+(\d+)\b")),
]


def q(s):
    return json.dumps(s, ensure_ascii=False)


def cross_refs(pages, section, first, last, own):
    """Knuth's references to other locations, read from the section's pages (text and exercises)."""
    found = set()
    for p in pages:
        if not p["printed"].isdigit() or not first <= int(p["printed"]) <= last:
            continue
        # keep only the part of the page that belongs to this section
        t = p["text"]
        heads = [m for m in re.finditer(r"(?m)^(1\.[34](?:\.\d)?´)\.\s+[A-Z][A-Za-z ]+$", t)]
        mine = [m for m in heads if m.group(1) == section]
        if mine:
            t = t[mine[0].start():]
        later = [m for m in re.finditer(r"(?m)^(1\.[34](?:\.\d)?´)\.\s+[A-Z][A-Za-z ]+$", t) if m.group(1) != section]
        if later:
            t = t[:later[0].start()]
        for kind, rx in REFS:
            for m in rx.finditer(t):
                g = m.groups()
                target = g[0]
                if kind in ("section", "chapter") and target.rstrip("´") == own.rstrip("´"):
                    continue
                if kind == "exercise":
                    found.add("exercise %s-%s" % (g[0], g[1]))
                elif kind in ("equation", "table"):
                    found.add("%s %s-%s" % (kind, g[0], g[1]))
                else:
                    found.add("%s %s" % (kind, target))
    return sorted(found)


def main(structure, pages_path, items_path, outdir):
    S = json.load(open(structure))
    pages = json.load(open(pages_path))
    items = json.load(open(items_path))
    ex = collections.defaultdict(list)
    for e in S["exercises"]:
        ex[e["section"]].append(e)
    for sec in items["sections"]:
        s = sec["section"]
        E = ex.get(s, [])
        L = []
        L.append('id = %s' % q("v1f1:" + s))
        L.append('work = "v1f1"')
        L.append('section = %s' % q(s))
        L.append('title = %s' % q(sec["title"]))
        L.append('parent = %s' % q(("v1f1:" + sec["parent"]) if sec["parent"] else "v1f1"))
        L.append('pages = %s' % q(sec["pages"]))
        if E:
            L.append('exercise_pages = %s' % q("%d-%d" % (min(e["page"] for e in E), max(e["page"] for e in E))))
            ap = [int(v) for k, v in S["answer_pages"].get(s, {}).items() if k != "_start"]
            L.append('answer_pages = %s' % q("%d-%s" % (min(ap), sec.get("answer_end", "unknown"))))
        L.append('editions = [%s]' % q(EDITION))
        L.append('incorporated_into = "unknown"  # see _work.toml')
        L.append('subsections = [')
        L.append(",\n".join('  { title = %s, page = %s }' % (q(h["title"]), q(h["page"])) for h in sec.get("subsections", [])))
        L.append(']')
        L.append('algorithms = [')
        L.append(",\n".join('  { id = %s, label = %s, page = %s, steps = %s%s, standing = "observed", evidence = %s }' % (
            q("v1f1:%s:alg-%s" % (s, a["letter"])), q(a["label"]), q(a["page"]), q(a["steps"]),
            (", in_exercise = %s" % q("v1f1:%s:ex-%d" % (s, a["in_exercise"]))) if a.get("in_exercise") else "",
            q("%s p.%s" % (SRC, a["page"]))) for a in sec.get("algorithms", [])))
        L.append(']')
        L.append('programs = [')
        L.append(",\n".join('  { id = %s, label = %s, page = %s, lines = %s%s, standing = "observed", evidence = %s }' % (
            q(("v1f1:%s:prog-%s" % (s, p["letter"])) if p.get("letter") else "unknown"),
            q(p["label"]), q(p["page"]), q(p.get("lines", "unknown")),
            (", implements = %s" % q(p["implements"])) if p.get("implements") else "",
            q("%s p.%s" % (SRC, p["page"]))) for p in sec.get("programs", [])))
        L.append(']')
        L.append('theorems = []  # no Theorem, Lemma or Corollary head in this section of the draft')
        L.append('figures = [')
        L.append(",\n".join('  { id = %s, label = %s, page = %s%s }' % (
            q("v1f1:%s:fig-%d" % (s, f["n"])), q(f["label"]), q(f["page"]),
            (", in_exercises = true" if f.get("in_exercises") else "")) for f in sec.get("figures", [])))
        L.append(']')
        L.append('tables = [')
        L.append(",\n".join('  { id = %s, label = %s, page = %s }' % (
            q("v1f1:%s:table-%d" % (s, t["n"])), q(t["label"]), q(t["page"])) for t in sec.get("tables", [])))
        L.append(']')
        if E:
            ns = sorted(e["n"] for e in E)
            sets = S["exercise_sets"].get(s, [])
            L.append('exercises = { count = %d, ranges = [%s], numbering_gaps = %d, recommended = %d, sets = [%s], sidecar = %s }' % (
                len(E), q("%d-%d" % (ns[0], ns[-1])), ns[-1] - len(set(ns)), sum(e["recommended"] for e in E),
                ", ".join('{ set = %d, page = %s, first = %d }' % (x["set"], q(str(x["page"])), min(e["n"] for e in E if e["set"] == x["set"])) for x in sets),
                q("inventory/units/v1f1/%s.exercises.tsv" % s)))
        else:
            L.append('exercises = { count = 0, ranges = [] }  # the draft prints no exercises for this section')
        L.append('defines = []  # concept records not yet written for this work (see the investigation findings)')
        L.append('uses = []')
        first, last = [int(x) for x in sec["body_span"].split("-")]
        L.append('cross_refs = [%s]' % ", ".join(q(r) for r in cross_refs(pages, s, first, last, s)))
        L.append('standing = "observed"')
        L.append('evidence = [%s, %s]' % (q(SRC), q("research/inventory/v1f1-mmix-draft/LOG.md")))
        L.append('notes = """%s"""' % sec["notes"])
        with open("%s/%s.toml" % (outdir, s), "w") as f:
            f.write("\n".join(L).replace("[\n\n]", "[]").replace("[\n]", "[]") + "\n")
    with open("%s/_work.toml" % outdir, "w") as f:
        f.write(items["work_toml"])


if __name__ == "__main__":
    main(*sys.argv[1:5])
