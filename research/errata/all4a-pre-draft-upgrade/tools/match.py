#!/usr/bin/env python3
"""Candidate verdicts: where the replaced text of each provisional all4a-pre entry occurs in the drafts.

usage: python3 -I match.py ENTRIES_JSON   (from entries.py; prints one scratch line per row, for
hand reading; writes nothing to the repository)
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from draftans import DRAFT, answers, norm

ARROW = re.compile(r"\s[y]\s")  # the maps-to arrow renders as a lone y


def old_reading(body):
    m = ARROW.search(" " + body.replace("\n", " ") + " ")
    return (" " + body.replace("\n", " ") + " ")[:m.start()] if m else ""


def probes(s, k=14):
    n = norm(s)
    return [n[i:i + k] for i in range(0, max(1, len(n) - k + 1), 7)] if len(n) >= k else ([n] if n else [])


def score(ps, text):
    t = norm(text)
    return sum(p in t for p in ps) / len(ps) if ps else 0.0


ANS = {u: answers(u) for u in DRAFT}
for e in json.load(open(sys.argv[1])):
    old = old_reading(e["body"])
    ps = probes(old)
    m = re.search(r"answers?\s+(\d+)", e["key"])
    n = int(m.group(1)) if m else None
    u = e["unit"]
    res = []
    if u in ANS:
        same = [a for a in ANS[u] if a[0] == n]
        if same:
            res.append(("same", n, same[0][1], round(score(ps, same[0][2]), 2)))
        best = max(ANS[u], key=lambda a: score(ps, a[2]))
        res.append(("sec-best", best[0], best[1], round(score(ps, best[2]), 2)))
    others = []
    for v in ANS:
        if v == u:
            continue
        b = max(ANS[v], key=lambda a: score(ps, a[2]))
        others.append((round(score(ps, b[2]), 2), v, b[0], b[1]))
    others.sort(reverse=True)
    print(e["id"], "|", e["key"], "|", u, "| old:", norm(old)[:50] or "-", "|", res, "| other:", others[0])
