#!/usr/bin/env python3
"""Locate the structure of pre-fascicle 4b from `pdftotext -raw` output (pages split on form feeds).

Printed page = PDF page - 5 for pp.0-37 (pp.i-iv are PDF pages 1-4). Main text pp.0-25, exercises
from the EXERCISES head on p.25, answers from "SECTION 7.2.1.7" on p.28, index from p.34.
Outputs JSON with locators only (no running text): run-in heads (from a fixed list confirmed by
glyph-advance widths, see LOG.md), exercise heads (number, page, rating, recommended mark), answer
start pages, equation-number pages, figure and table pages, step blocks of lettered algorithms in
the answers with their owning answer.

Usage: structure.py RAW.txt > structure.json
"""
import json
import re
import sys

OFFSET = 5
HEADS = ["7.2.1.7. History and further references.", "Indian prosody.", "Early lists of permutations.",
         "Seki's list.", "Lists of combinations.", "Rolling dice.", "Ramon Llull.", "The null case.",
         "The work of N", "Permutable poetry.", "Set partitions.", "Integer partitions.",
         "Hindenburg's hype.", "After 1950."]


def main():
    pages = open(sys.argv[1], encoding="utf-8").read().split("\f")
    folio = lambda i: i - OFFSET  # noqa: E731  (1-based PDF index -> printed page)
    ex_pdf = next(i for i, p in enumerate(pages, 1) if "\nEXERCISES\n" in "\n" + p)
    ans_pdf = next(i for i, p in enumerate(pages, 1) if "\nSECTION 7.2.1.7\n" in "\n" + p)
    idx_pdf = next(i for i, p in enumerate(pages, 1) if i > ans_pdf and "INDEX AND GLOSSARY" in p.split("\n", 1)[0])
    heads = []
    for h in HEADS:
        hits = [i for i, p in enumerate(pages, 1) if OFFSET <= i <= ex_pdf and re.search(r"(^|\n)" + re.escape(h), p)]
        if len(hits) != 1:
            sys.exit("run-in head %r found %d times" % (h, len(hits)))
        heads.append({"head": h, "page": folio(hits[0])})
    head = re.compile(r"^(x )?(\d{1,3})\. \[(HM|M)?(\d{2}) ?\]")
    exercises, seen = [], set()
    for i in range(ex_pdf, ans_pdf):
        text = pages[i - 1]
        if i == ex_pdf:
            text = text[text.find("\nEXERCISES\n"):]
        for line in text.splitlines():
            m = head.match(line)
            if m and int(m[2]) not in seen:
                seen.add(int(m[2]))
                exercises.append({"n": int(m[2]), "page": folio(i), "rating": (m[3] or "") + m[4],
                                  "recommended": bool(m[1])})
    answers, last, owner_of_steps = {}, 0, {}
    for i in range(ans_pdf, idx_pdf):
        text = pages[i - 1]
        if i == ans_pdf:
            text = text[text.find("\nSECTION 7.2.1.7\n"):]
        for line in text.splitlines():
            m = re.match(r"^(\d{1,3})\.( |$)", line)
            if m and last < int(m[1]) <= last + 6:
                last = int(m[1])
                answers[last] = folio(i)
            for s in re.finditer(r"(?:^|\. )([A-Z])(\d)\. \[", line):
                if last:
                    owner_of_steps.setdefault(s[1], {"answer": last, "first_page": folio(i), "steps": []})
                    owner_of_steps[s[1]]["last_page"] = folio(i)
                    if s[1] + s[2] not in owner_of_steps[s[1]]["steps"]:
                        owner_of_steps[s[1]]["steps"].append(s[1] + s[2])
    eqs, figs, tables = {}, {}, {}
    for i in range(OFFSET, ex_pdf + 1):
        for line in pages[i - 1].splitlines():
            for m in re.finditer(r"\((\d{1,3})\)$", line.strip()):
                eqs.setdefault(int(m[1]), folio(i))
    for i in range(OFFSET, idx_pdf):
        for line in pages[i - 1].splitlines():
            m = re.match(r"^Fig\. (\d+)\. ", line)
            if m:
                figs.setdefault(int(m[1]), folio(i))
            m = re.match(r"^Table (\d+)$", line.strip())
            if m:
                tables.setdefault(int(m[1]), folio(i))
    body = re.sub(r"-\n", "-", "\n".join(pages[OFFSET - 1:idx_pdf - 1]).replace("{", "-"))
    refs = set()
    for m in re.finditer(r"\b(Sections?|exercises?|Eq\.|Algo-?\s*rithm|Theorem|Lemma|Table)\s+(\d\.\d[\d.]*[A-Z]?(?:-\(?\d+\)?)?)", body):
        t = m[2].rstrip(".")
        if t.count(")") > t.count("("):
            t = t[:-1]
        kind = re.sub(r"[\s-]", "", m[1]).lower().rstrip("s") if not m[1].startswith("Eq") else "eq."
        if kind == "section" and "-" in t or t.startswith("7.2.1.7"):
            continue
        refs.add("%s %s" % (kind, t))
    json.dump({"pdf_offset": OFFSET, "text_pages": [0, folio(ex_pdf)], "exercise_pages": [folio(ex_pdf), folio(ans_pdf) - 1],
               "answer_pages": [folio(ans_pdf), folio(idx_pdf) - 1], "index_pages": [folio(idx_pdf), folio(len(pages) - 1)],
               "run_in_heads": heads, "exercises": exercises, "answers": answers, "answer_algorithms": owner_of_steps,
               "cross_refs": sorted(refs), "equations": eqs, "figures": figs, "tables": tables}, sys.stdout, indent=1, sort_keys=True)


if __name__ == "__main__":
    main()
