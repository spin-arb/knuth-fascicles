"""Contents spans of Volume 3, 1st edition (data/contents-v3e1.tsv).

candidates(page) -> (list of units whose span holds the page, shared flag).
A listed entry runs from its start page to the page before the next listed entry with a larger
start; entries with equal start pages are not shared (the deepest, i.e. last listed, wins).
"""
import csv
import os

HERE = os.path.dirname(os.path.abspath(__file__))
CONTENTS = os.path.join(HERE, "..", "data", "contents-v3e1.tsv")


def load():
    with open(CONTENTS, newline="") as f:
        rows = [(r["unit"], int(r["start"])) for r in csv.DictReader(f, delimiter="\t")]
    return rows


def order():
    return [u for u, _ in load()]


def candidates(page):
    rows = load()
    # collapse equal starts: deepest (last listed) owns the start
    owner = {}
    for u, s in rows:
        owner[s] = u
    starts = sorted(owner)
    prev = None
    for i, s in enumerate(starts):
        nxt = starts[i + 1] if i + 1 < len(starts) else 10 ** 6
        if s <= page < nxt:
            if page == s and prev is not None:
                return [owner[prev], owner[s]], True
            return [owner[s]], False
        prev = s
    return [], False
