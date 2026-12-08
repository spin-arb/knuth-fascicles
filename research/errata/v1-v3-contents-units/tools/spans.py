"""Page-to-section lookup from data/contents-v<n>.tsv (shared helper).

A listed entry owns the pages from its start to the start of the next listed entry. A page that is
the start of an entry E while an earlier entry P began on an earlier page is shared (boundary):
sections run on within a page, so P's text may end on it. Chapters, the Answers, the appendices
and the index begin on a new page (HARD), so their start page is never shared.
"""
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
HARD = {"answers", "app-a", "app-b", "app-c", "index"}


def load(vol: str):
    with open(DATA / f"contents-{vol}.tsv", newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    return [(r["unit"], int(r["start"])) for r in rows]


def is_hard(unit: str) -> bool:
    return unit in HARD or "." not in unit  # a bare number is a chapter


def locate(vol: str, page: int):
    """('interior', unit) | ('boundary', previous, unit) | ('before', None)."""
    ents = load(vol)
    best = None
    for i, (u, s) in enumerate(ents):
        if s <= page:
            best = i
    if best is None:
        return ("before", None)
    # deepest entry with that start: the last one in contents order with start <= page
    u, s = ents[best]
    if page == s and not is_hard(u):
        prev = [e for e in ents[:best] if e[1] < s]
        if prev:
            return ("boundary", prev[-1][0], u)
    return ("interior", u)
