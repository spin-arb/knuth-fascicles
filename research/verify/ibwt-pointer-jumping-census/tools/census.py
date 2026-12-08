#!/usr/bin/env python3
"""Term census over local text layers of pinned TAOCP drafts and vendored errata.

Usage: census.py OUT.tsv FILE...   (FILE: pdftotext -layout output, pages split by form feed,
or a vendored errata .textxt file, treated as one page).

Emits locators and counts only (source, pdf page, printed folio when the page head shows one,
term, hits); no source text is written. Reading aid; the text layer can drop glyphs, so a zero
count is evidence of absence in the layer, not proof of absence on the page.
"""
import os
import re
import sys

TERMS = {
    "pointer-jumping": r"pointer[\s-]*jump",
    "jump": r"\bjump",
    "list-ranking": r"list[\s-]*rank",
    "rank": r"\brank(?:s|ing|ed)?\b",
    "doubling": r"\bdoubling\b|\brepeated squaring\b|\bpath doubling\b",
    "wyllie": r"\bWyllie\b",
    "burrows": r"\bBurrows\b",
    "wheeler": r"\bWheeler\b",
    "suffix-array": r"suffix[\s-]*(?:array|tree|sort)",
    "lyndon": r"\bLyndon\b",
    "successor": r"\bsuccessors?\b",
    "inverse-permutation": r"inverse\s+(?:of\s+(?:a|the)\s+)?permutation|permutation\s+inver",
    "select": r"\bselect\b",
    "parallel": r"\bin parallel\b|\bparallel (?:algorithm|processing|computation|prefix)",
    "schieber-vishkin": r"\bSchieber\b|\bVishkin\b",
    "linked-list": r"\blinked lists?\b",
    "sideways": r"\bsideways (?:addition|sum)",
}


def folio(page):
    head = page.strip().split("\n", 1)[0] if page.strip() else ""
    m = re.match(r"\s*(\d+)\s", head) or re.search(r"\s(\d+)\s*$", head)
    return m.group(1) if m else ""


def main():
    out = open(sys.argv[1], "w")
    out.write("source\tpdf_page\tfolio\tterm\thits\n")
    for path in sys.argv[2:]:
        name = os.path.basename(path)
        pages = open(path, encoding="utf-8", errors="replace").read().split("\f")
        for i, page in enumerate(pages, 1):
            flat = re.sub(r"\s+", " ", page)
            for term, rx in TERMS.items():
                n = len(re.findall(rx, flat, re.I if term not in ("wyllie", "burrows", "wheeler", "lyndon", "schieber-vishkin") else 0))
                if n:
                    out.write(f"{name}\t{i}\t{folio(page)}\t{term}\t{n}\n")
    out.close()


if __name__ == "__main__":
    main()
