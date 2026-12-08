"""Print the start of answer N in a pinned pre-fascicle draft's answers (reading aid only).

usage: python3 -I draftans.py DRAFT N [LINES]   (DRAFT like 0a; reads sources/cache/fascDRAFT.txt,
produced by gs pdfwrite + pdftotext -layout from the digest-checked fasc*.ps.gz)
"""
import re, sys
draft, n = sys.argv[1], sys.argv[2]
k = int(sys.argv[3]) if len(sys.argv) > 3 else 30
text = open(f"sources/cache/fasc{draft}.txt", encoding="utf-8", errors="replace").read()
pages = text.split("\f")
start = next(i for i, p in enumerate(pages) if re.search(r"ANSWERS TO EXERCISES", p))
pat = re.compile(r"^\s{0,6}" + re.escape(n) + r"\.\s")
for pi in range(start, len(pages)):
    lines = pages[pi].splitlines()
    for li, line in enumerate(lines):
        if pat.match(line):
            print(f"== fasc{draft} pdf page {pi+1} line {li+1}")
            rest = lines[li:] + (pages[pi+1].splitlines() if pi + 1 < len(pages) else [])
            print("\n".join(rest[:k]))
            sys.exit(0)
print("not found")
