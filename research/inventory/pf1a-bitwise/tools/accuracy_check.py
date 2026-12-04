#!/usr/bin/env python3
"""Seeded re-reading of recorded locators through the independent `pdftotext -layout` text.

Population: every exercise (page and rating; answer page), every named algorithm/theorem
(label on its first page) and every equation number cited by a concept record (number at the
end of a line on the cited page). A seeded sample is re-read; prints one line per check.

Usage: accuracy_check.py LAYOUT.txt UNIT.toml SIDECAR.tsv CONCEPT_DIR SEED N
LAYOUT.txt is the -layout rendering of the repaired local copy (printed page = pdf page - 5).
"""
import csv
import random
import re
import sys
import tomllib
import os


def main():
    layout, unit, sidecar, cdir, seed, n = sys.argv[1:7]
    pages = open(layout, encoding="utf-8").read().split("\f")
    pg = lambda p: pages[int(p) + 4]
    u = tomllib.load(open(unit, "rb"))
    pop = []
    for r in csv.DictReader(open(sidecar, encoding="utf-8"), delimiter="\t"):
        pop.append(("exercise", r["n"], r["page"], r["rating"]))
        if r["answer_page"].isdigit():
            pop.append(("answer", r["n"], r["answer_page"], ""))
    for a in u["algorithms"] + u["theorems"]:
        pop.append(("item", a["label"].split(" (")[0], a["page"].split("-")[0], ""))
    eqs = set()
    for fn in os.listdir(cdir):
        t = open(os.path.join(cdir, fn), encoding="utf-8").read()
        if "pf1a:7.1.3" not in t:
            continue
        for m in re.finditer(r"p\.(\d+), eqs?\. \((\d+)\)", t):
            eqs.add((m.group(2), m.group(1)))
    pop += [("equation", e, p, "") for e, p in sorted(eqs)]
    rnd = random.Random(int(seed))
    ok = 0
    sample = rnd.sample(pop, int(n))
    for kind, key, page, extra in sample:
        text = pg(page)
        if kind == "exercise":
            rat = r"\s*".join(re.escape(ch) for ch in extra)
            hit = re.search(rf"(^|\s){key}\.\s*\[\s*{rat}\s*\]", text, re.M)
        elif kind == "answer":
            hit = re.search(rf"^\s*{key}\.\s", text, re.M)
        elif kind == "item":
            word, letter = key.split(" ", 1)
            letter = letter.replace("′", "")
            hit = re.search(rf"{word}\s+{re.escape(letter)}", text)
        else:
            hit = re.search(rf"\({key}\)\s*$", text, re.M)
        ok += bool(hit)
        print(f"{'agree' if hit else 'DISAGREE'}\t{kind}\t{key}\tp.{page}\t{extra}")
    print(f"{ok}/{len(sample)} agree (population {len(pop)}, seed {seed})")


if __name__ == "__main__":
    main()
