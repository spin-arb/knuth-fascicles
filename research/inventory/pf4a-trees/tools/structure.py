#!/usr/bin/env python3
"""Locate the structure of pre-fascicle 4a from `pdftotext -raw` output (pages split on form feeds).

Printed page = PDF page - 6 for pp.0-81 (pp.i-v are PDF pages 1-5). Main text pp.0-31, exercises
start at the EXERCISES head on p.31, answers at "SECTION 7.2.1.6" on p.46, index from p.76.
Outputs JSON with locators only (no running text): exercise heads (number, page, rating,
recommended mark), answer start pages, equation-number pages, figure and table pages, step
blocks of lettered algorithms with their owning answer. initial-research-surface's
prefascicle.py found no folios in this draft (its running heads differ), hence this reader.

Usage: structure.py RAW.txt > structure.json
"""
import json
import re
import sys


def main():
    pages = open(sys.argv[1], encoding="utf-8").read().split("\f")
    folio = lambda i: i - 6  # noqa: E731  (1-based PDF index -> printed page)
    ex_pdf = next(i for i, p in enumerate(pages, 1) if "\nEXERCISES\n" in "\n" + p)
    ans_pdf = next(i for i, p in enumerate(pages, 1) if "\nSECTION 7.2.1.6\n" in "\n" + p)
    idx_pdf = next(i for i, p in enumerate(pages, 1) if i > ans_pdf and p.lstrip().startswith(("INDEX AND GLOSSARY", "76 INDEX")))
    head = re.compile(r"^(x )?(\d{1,3})\. \[(HM|M)?(\d{2})\]")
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
    answers, last = {}, 0
    owner_of_steps = {}
    for i in range(ans_pdf, idx_pdf):
        text = pages[i - 1]
        if i == ans_pdf:
            text = text[text.find("\nSECTION 7.2.1.6\n"):]
        for line in text.splitlines():
            m = re.match(r"^(\d{1,3})\.( |$)", line)
            if m and last < int(m[1]) <= last + 6:
                last = int(m[1])
                answers[last] = folio(i)
            s = re.match(r"^([A-Z])(\d)\. \[", line)
            if s and last:
                owner_of_steps.setdefault(s[1], {"answer": last, "first_page": folio(i)})
                owner_of_steps[s[1]]["last_page"] = folio(i)
    eqs, figs, tables = {}, {}, {}
    for i in range(6, ex_pdf + 1):
        for line in pages[i - 1].splitlines():
            for m in re.finditer(r"\((\d{1,3})\)$", line.strip()):
                eqs.setdefault(int(m[1]), folio(i))
    for i in range(6, idx_pdf):
        for line in pages[i - 1].splitlines():
            m = re.match(r"^Fig\. (\d+)\. ", line)
            if m:
                figs.setdefault(int(m[1]), folio(i))
            m = re.match(r"^Table (\d+)$", line.strip())
            if m:
                tables.setdefault(int(m[1]), folio(i))
    json.dump({"pdf_offset": 6, "text_pages": [0, folio(ex_pdf)], "exercise_pages": [folio(ex_pdf), folio(ans_pdf) - 1],
               "answer_pages": [folio(ans_pdf), folio(idx_pdf) - 1], "index_pages": [folio(idx_pdf), folio(len(pages) - 1)],
               "exercises": exercises, "answers": answers, "answer_algorithms": owner_of_steps,
               "equations": eqs, "figures": figs, "tables": tables}, sys.stdout, indent=1, sort_keys=True)


if __name__ == "__main__":
    main()
