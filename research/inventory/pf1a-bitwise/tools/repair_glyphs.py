#!/usr/bin/env python3
"""Derived local copy of a dvips PostScript file whose bitmap glyph names defeat Poppler.

dvips names glyph code c by base-36 of (c+360); code 99 ('c') becomes "cr", which Poppler maps to
a carriage return, so every lowercase c vanishes from the text layer. This replaces the encoding
vector IEn with explicit names g000..g255 (ff, fi, fl, ffi, ffl for codes 11-15). The pinned file
is not modified; the output is a reading aid only and is never committed.

Usage: repair_glyphs.py IN.ps OUT.ps
"""
import sys

OLD = b"/IEn 256 array N 2 string 0 1 255{IEn S A 360 add 36 4\nindex cvrs cvn put}for pop"
LIG = {11: "ff", 12: "fi", 13: "fl", 14: "ffi", 15: "ffl"}


def main():
    src = open(sys.argv[1], "rb").read()
    if src.count(OLD) != 1:
        sys.exit("encoding definition not found exactly once")
    names = " ".join("/" + LIG.get(c, "g%03d" % c) for c in range(256))
    open(sys.argv[2], "wb").write(src.replace(OLD, ("/IEn[" + names + "]N").encode()))


if __name__ == "__main__":
    main()
