"""Numbered answers in the rendered pinned pre-fascicle drafts (shared by match.py and check.py).

Drafts are read from sources/cache/fasc*.txt (gs pdfwrite + pdftotext -layout of the
digest-checked fasc*.ps.gz). pf3b holds 7.2.1.4's answers, then 7.2.1.5's.
"""
import re

DRAFT = {"v4a:7": "0a", "v4a:7.1.1": "0b", "v4a:7.1.2": "0c", "v4a:7.1.3": "1a", "v4a:7.1.4": "1b",
         "v4a:7.2.1.1": "2a", "v4a:7.2.1.2": "2b", "v4a:7.2.1.3": "3a", "v4a:7.2.1.4": "3b",
         "v4a:7.2.1.5": "3b", "v4a:7.2.1.6": "4a", "v4a:7.2.1.7": "4b"}
NUM = re.compile(r"^\s{0,6}(\d+)\.\s")


def norm(s):
    """Lower-case alphanumerics, without the letters the text layers drop (c and fi/fl/ff ligatures)."""
    s = re.sub(r"[^a-z0-9]", "", s.lower())
    return re.sub(r"[cfil]", "", s)


def answers(unit, cache="sources/cache"):
    """[(number, pdf_page, text)] for the answers of unit's section in its draft, in order."""
    d = DRAFT[unit]
    pages = open(f"{cache}/fasc{d}.txt", encoding="utf-8", errors="replace").read().split("\f")
    start = next(i for i, p in enumerate(pages) if "ANSWERS TO EXERCISES" in p)
    hits = []  # (pageidx, lineidx, n)
    for pi in range(start, len(pages)):
        for li, l in enumerate(pages[pi].split("\n")):
            m = NUM.match(l)
            if m:
                hits.append((pi, li, int(m.group(1))))
    # keep a strictly increasing chain of numbers that restarts at most once for pf3b
    seqs, cur, last = [], [], 0
    for h in hits:
        if h[2] == last + 1 or (cur and last < h[2] <= last + 8):
            cur.append(h); last = h[2]
        elif h[2] <= 3 and (not cur or h[2] < last - 10):
            if cur:
                seqs.append(cur)
            cur = [h]; last = h[2]
    if cur:
        seqs.append(cur)
    seqs = [s for s in seqs if len(s) > 5]
    seq = seqs[1] if unit == "v4a:7.2.1.5" else seqs[0]
    flat = [(pi, l) for pi in range(start, len(pages)) for l in pages[pi].split("\n")]
    pos = {(pi, li): k for k, (pi, li) in enumerate(
        (pi, li) for pi in range(start, len(pages)) for li in range(len(pages[pi].split("\n"))))}
    out = []
    for j, (pi, li, n) in enumerate(seq):
        a = pos[(pi, li)]
        b = pos[(seq[j + 1][0], seq[j + 1][1])] if j + 1 < len(seq) else min(a + 200, len(flat))
        out.append((n, pi + 1, "\n".join(l for _, l in flat[a:b])))
    return out
