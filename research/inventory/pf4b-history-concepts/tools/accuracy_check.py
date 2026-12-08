#!/usr/bin/env python3
"""Whole-population locator check: every content item's `at` page must carry its key phrase.

Usage: python3 -I accuracy_check.py TEXT REPO_ROOT   (TEXT: local pdftotext -layout of fasc4b.ps.gz;
printed page p is form-feed chunk p + 4)."""
import sys
import tomllib

KEYS = {  # text-layer forms: macrons and umlauts are control bytes, ligatures are single glyphs, decimal points print as colons
    # concept -> one key phrase per content item, in order (read off the page text)
    "king-wen-ordering": ["King Wen", "reﬂection", "Shao Yung", "tetragrams", "34 through 54"],
    "morse-code-sequence": ["Morse code", "Fibonacci numbers", "314159", "compositions", "Morse code"],
    "indian-prosody-ranking": ["unrank", "Ked", "code-names", "Ked"],
    "yamatarajabhanasalagam": ["ya m", "Brown"],
    "algorithm-7-2-1-7n": ["N1.", "N4.", "F", "sutras 79 and 80"],
    "seki-permutation-rule": ["basic permutations", "1342", "both alive and dead", "ﬂipping the ends"],
    "ludus-clericalis": ["56 virtues", "546:6", "Chaunce of the Dyse"],
    "tot-tibi-problem": ["sidera", "3312", "2580", "backtrack", "24480"],
    "genji-ko": ["genji-ko", "intersecting lines", "Matsunaga", "not well deﬁned"],
    "indecomposable-set-partition": ["Arte of English Poesie", "426", "Bell numbers", "14j235", "vacillating"],
    "wallis-factorization-algorithm": ["colexico", "cbbaaa", "(7; 11; 13)", "multiset partitions"],
    "boscovich-partition-algorithm": ["Boscovich", "Algorithm 7.2.1.4H", "successor", "Montmort"],
    "hindenburg-combinatorial-school": ["Hindenburg", "Kl\x7fugel", "Ettingshausen"],
    "llull-combinatorial-art": ["sixteen attributes", "K16", "wheels", "Schillinger"],
}
pages = open(sys.argv[1], encoding="utf-8").read().split("\f")
ok = bad = 0
for cid, keys in KEYS.items():
    rec = tomllib.load(open("%s/inventory/concepts/%s.toml" % (sys.argv[2], cid), "rb"))
    assert len(rec["content"]) == len(keys), cid
    for i, (item, key) in enumerate(zip(rec["content"], keys)):
        p = int(item["at"].split(":p")[1])
        hit = key in pages[p + 4]
        ok += hit
        bad += not hit
        print("%-32s %d p.%-3d %-26s %s" % (cid, i, p, key, "ok" if hit else "MISSING"))
print("agree %d of %d" % (ok, ok + bad))
