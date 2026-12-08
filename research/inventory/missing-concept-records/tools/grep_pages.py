#!/usr/bin/env python3
"""Search per-page text of a rendered pre-fascicle (pagetext.py JSON) for a regex.

A reading aid: prints work, printed page and a short context window around each match, so a
reader can open the pinned PostScript page and confirm. Usage: grep_pages.py PAGES_JSON REGEX [W]
"""
import json
import re
import sys

pages = json.load(open(sys.argv[1]))
rx = re.compile(sys.argv[2], re.I | re.S)
w = int(sys.argv[3]) if len(sys.argv) > 3 else 90


def printed(p):
    """The printed folio: pagetext's value, else read from the running head (first line after
    the draft's date line), which ends or starts with the page number."""
    if p["printed"] != "unknown":
        return p["printed"]
    lines = [x for x in p["text"].splitlines() if x.strip()]
    if len(lines) > 1 and re.match(r"^[A-Z][a-z]+ \d+, \d{4}$", lines[0]):
        head = lines[1]
        m = re.match(r"^(\d+|[ivxl]+)\s", head) or re.search(r"\s(\d+|[ivxl]+)$", head)
        if m:
            return m.group(1)
    return "unknown"


for p in pages:
    t = re.sub(r"-\n", "", p["text"])
    t = re.sub(r"\s+", " ", t)
    for m in rx.finditer(t):
        print(f"p{printed(p)}\t{t[max(0, m.start() - w):m.end() + w]}")
