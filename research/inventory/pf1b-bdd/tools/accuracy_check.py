#!/usr/bin/env python3
"""Locator check for the 7.1.4 concept records: every number of three or more digits in a content
item (and every equation number '(N)') must occur on the printed page the item cites, or on the
next page (items whose statement runs over a page break), in the derived text layer.

Usage: accuracy_check.py LAYOUT.txt REPO_ROOT   (LAYOUT.txt: pdftotext -layout of the repaired PDF)
Prints each miss; a miss is a lead for reading the page image, not a verdict.
"""
import os
import re
import sys
import tomllib

sys.path.insert(0, os.path.dirname(__file__))
from concept_data import CONCEPTS  # noqa: E402


def norm(s):
    return re.sub(r"[\s,;]", "", s)  # the text layer prints commas in numbers and tuples as ';'



def main():
    pages = open(sys.argv[1], encoding="utf-8").read().split("\f")
    root = sys.argv[2]
    total = misses = 0
    for c in CONCEPTS:
        rec = tomllib.load(open(os.path.join(root, "inventory", "concepts", c["id"] + ".toml"), "rb"))
        for it in rec["content"]:
            pg = int(it["at"].split(":p")[1])
            body = norm(pages[pg + 7] + (pages[pg + 8] if pg + 8 < len(pages) else ""))
            text = re.sub(r"exercises? [\d, -]+|answer \d+|7\.\d(\.\d)*-\(?\d+\)?|eq\. 4\.3\.2-\(24\)|Theorem 4\.12\.3|\d{4}\)?,? \d+-\d+|\(\d{4}\)", " ", it["text"])
            toks = set(re.findall(r"\d[\d,]{2,}\d|\d{3,}", text)) | {f"({m})" for m in re.findall(r"eqs?\. \((\d+)\)", it["text"])}
            for t in toks:
                total += 1
                if norm(t) not in body:
                    misses += 1
                    print(f"miss {c['id']} {it['at']}: {t}")
    print(f"{total} tokens checked, {misses} not found on the cited page or the next")


if __name__ == "__main__":
    main()
