#!/usr/bin/env python3
"""Candidate exercise/answer pairs in all1-prepre (LOG.md 05:07Z, anchors (b)).

Mechanical candidates: a text-page head (pp.1-464) and an answer-page head (pp.466-618) of the
list with the same date, where the text head names an exercise number or is a new exercise, and
the answer head names the same answer number, or a new answer. The text page's section comes from
the Volume 1 contents spans. Candidates are printed for reading; data/pairs.tsv keeps the ones
whose bodies confirm the match (with the reason).
Usage (repository root): pairs.py
"""
import csv
import re

HEADS = "research/errata/all1-prepre-resolution/data/heads.tsv"
CONTENTS = "research/errata/v1-v3-contents-units/data/contents-v1.tsv"


def nums(loc, word):
    out = set()
    for m in re.finditer(word + r"s? ([0-9][0-9, and]*)", loc):
        out |= set(re.findall(r"\d+", m.group(1)))
    return out


def main():
    cs = [(int(r["start"]), r["unit"]) for r in csv.DictReader(open(CONTENTS), delimiter="\t")]
    hs = list(csv.DictReader(open(HEADS), delimiter="\t"))
    text = [h for h in hs if h["page"].isdigit() and 1 <= int(h["page"]) <= 464]
    ans = [h for h in hs if h["page"].isdigit() and 466 <= int(h["page"]) <= 618]
    for a in ans:
        an = nums(a["location"], "answer") | nums(a["location"], "exercise")
        new_a = "new answer" in a["location"]
        for t in text:
            if t["date"] != a["date"]:
                continue
            tn = nums(t["location"], "exercise")
            new_t = "new exercise" in t["location"]
            sec = [u for s, u in cs if s <= int(t["page"])][-1]
            why = []
            if an & tn:
                why.append("same number %s" % ",".join(sorted(an & tn)))
            if new_a and new_t:
                why.append("new exercise / new answer")
            print("\t".join([a["ord"], a["page"], a["location"], t["ord"], t["page"],
                             t["location"], sec, a["date"], "; ".join(why) or "same date only"]))


if __name__ == "__main__":
    main()
