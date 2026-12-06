#!/usr/bin/env python3
"""Derived local copy of pf7a's PostScript whose bitmap glyphs carry code-derived names.

dvips names bitmap glyphs by base 36 of (code + 360); code 99 ('c') becomes the name "cr", which
Poppler maps to a carriage return, and the ff/fi/fl ligatures are lost (failure 1 of
research/inventory/prefascicles-5-7/LOG.md). This replaces the IEn construction with a literal
array: letters and digits by their own names, codes 11-15 as ff fi fl ffi ffl, space, and gNNN
otherwise. The pinned file is never changed; write the copy outside the repository.
Usage: fix_glyph_names.py IN.ps OUT.ps   (IN.ps = zcat sources/cache/fasc7a.ps.gz)
"""
import sys

DIGITS = "zero one two three four five six seven eight nine".split()
SPECIAL = {11: "ff", 12: "fi", 13: "fl", 14: "ffi", 15: "ffl", 32: "space"}
OLD = "/IEn 256 array N 2 string 0 1 255{IEn S A 360 add 36 4\nindex cvrs cvn put}for pop"


def name(c):
    if c in SPECIAL:
        return SPECIAL[c]
    if 48 <= c <= 57:
        return DIGITS[c - 48]
    if c < 128 and chr(c).isalpha():
        return chr(c)
    return "g%d" % c


def main():
    src, dst = sys.argv[1], sys.argv[2]
    t = open(src, encoding="latin-1").read()
    assert t.count(OLD) == 1, "IEn construction not found exactly once"
    new = "/IEn [" + " ".join("/" + name(c) for c in range(256)) + "] N"
    open(dst, "w", encoding="latin-1").write(t.replace(OLD, new))


if __name__ == "__main__":
    main()
