#!/usr/bin/env python3
"""Per-page text of Knuth's 2004 MMIX fascicle draft, repairing font-encoding defects.

Input: a PDF rendered locally from the pinned, digest-checked fasc1.ps (`gs -sDEVICE=pdfwrite`).
The draft's Type 3 bitmap fonts carry no usable Unicode for several glyphs. pdfium reports:
  U+000D  either the letter c or the fl ligature (told apart by glyph height against the
          x-height letters around it: fl has an ascender, c does not);
  U+000B ff, U+000C fi, U+000E and U+00C6 ffi, U+000F bullet, U+0013 the prime of the
  section numbers (written here as the acute accent used in the repository ids, 1.3.1´),
  U+2104 closing bracket, U+0008 the @ of MMIXAL.
Output: JSON list of {index, printed, text} to stdout, written only to the gitignored cache.
A reading aid, not a source; records cite the pinned PostScript by printed page.
Usage: pagetext.py PDF > pages.json
"""
import json
import re
import sys

import pypdfium2 as pdfium

LIGS = {"\x0b": "ff", "\x0c": "fi", "\x0e": "ffi", "\x0f": "•", "Æ": "ffi",
        "\x13": "´", "℄": "]", "\x08": "@", "￾": ""}


XLETTERS = set("aceomnrsuvwxz")


def is_fl(tp, i, n):
    """fl rises well above the x-height of nearby x-height letters; c does not."""
    l, b, r, t = tp.get_charbox(i)
    hs = []
    for j in range(max(0, i - 12), min(n, i + 13)):
        if j != i and tp.get_text_range(j, 1) in XLETTERS:
            jl, jb, jr, jt = tp.get_charbox(j)
            hs.append(jt - jb)
    if not hs:
        return False
    hs.sort()
    return (t - b) > 1.25 * hs[len(hs) // 2]


def page_text(page):
    tp = page.get_textpage()
    n = tp.count_chars()
    out = []
    for i in range(n):
        ch = tp.get_text_range(i, 1)
        if ch == "\r":
            if i + 1 < n and tp.get_text_range(i + 1, 1) == "\n":
                continue  # the \n that follows supplies the line break
            out.append("fl" if is_fl(tp, i, n) else "c")
        else:
            out.append(LIGS.get(ch, ch))
    return "".join(out)


def printed_page(text):
    lines = [l.strip() for l in text.split("\n") if l.strip()]
    if not lines:
        return "unknown"
    head = lines[0]
    m = re.match(r"^(\d+|[ivxl]+)\s+[A-Z]", head) or re.search(r"[A-Z]\s+(\d+|[ivxl]+)$", head)
    if m:
        return m.group(1)
    tail = lines[-1]  # section-opening pages carry the folio at the foot
    if re.fullmatch(r"\d+|[ivxl]+", tail):
        return tail
    return "unknown"


def main(path):
    pdf = pdfium.PdfDocument(path)
    out = []
    for i in range(len(pdf)):
        t = page_text(pdf[i])
        out.append({"index": i, "printed": printed_page(t), "text": t})
    json.dump(out, sys.stdout, ensure_ascii=False)


if __name__ == "__main__":
    main(sys.argv[1])
