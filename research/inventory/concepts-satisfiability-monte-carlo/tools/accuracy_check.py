#!/usr/bin/env python3
"""Seeded accuracy check (copied from concepts-satisfiability, reading mc_data.py): sample content items and test them against the -layout page text.

For each sampled item, every number of the item text (integers with >= 2 digits and decimals)
must occur in the independent pdftotext -layout rendering of its cited page or an adjacent page
(the item may summarise a span). Prints each sample with the numbers found/missing, for a manual
reading of the rest. Usage: accuracy_check.py LAYOUT_TXT SEED N
"""
import os
import random
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mc_data as D  # noqa: E402

layout, seed, n = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
pages = open(layout, encoding="utf-8").read().split("\f")
OFF = 8  # printed page = PDF page - 8
items = [(c["id"], it) for c in D.CONCEPTS for it in c["content"]]
random.seed(seed)
ok = 0
for cid, (kind, page, text, *_) in random.sample(items, n):
    hay = re.sub(r"[\s,]", "", "".join(pages[page + OFF - 2 + k] for k in (-1, 0, 1, 2))).replace(":", ".")
    body = re.sub(r"\(\d+,\d+[;,]\d+(,\d+)?\)", "", text)  # instance names such as waerden(3,10;97)
    nums = [re.sub(r"^0(?=\.)", "", x) for x in re.findall(r"\d+\.\d+|\d{2,}", body.replace(",", ""))
            if not re.fullmatch(r"(19|20)\d\d", x)]
    miss = [x for x in nums if x not in hay]
    ok += not miss
    print(f"{cid} p.{page} {kind}: {len(nums)} numbers, missing {miss}\n    {text[:160]}")
print(f"{ok}/{n} samples with every number found on the cited page or a neighbour")
