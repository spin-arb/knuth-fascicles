#!/usr/bin/env python3
"""Independent check of err1-2e-answer-pairing (LOG.md 10:35Z, frozen check 1), written apart from
place_text.py and place.py. Reads the base rows by `git show BASE:path`, re-derives every unit from
data/contents-v1e2.tsv, data/shared.tsv, data/pairs.tsv and data/provisional.tsv, and compares
with the working tree and with data/changes-*.tsv. Also runs T0 and T1.
Usage (repository root): check.py BASE   (e.g. origin/master)
"""
import csv
import io
import re
import subprocess
import sys

D = "research/errata/err1-2e-answer-pairing/data/"
INV = "inventory/errata/err1-2e.ps.gz/"
FILES = ["pv-xxi.tsv", "p1-463.tsv", "p465-606.tsv", "p608-637.tsv"]
FIELDS_MAY_CHANGE = {"unit", "item", "standing"}
A2 = {282: "1.1", 287: "1.2.2", 357: "1.2.11.1", 358: "1.2.11.2", 360: "1.2.11.2"}


def parse(text):
    lines = [l for l in text.split("\n") if l]
    head = lines[0].split("\t")
    return [dict(zip(head, l.split("\t"))) for l in lines[1:]]


def table(name):
    with open(D + name) as f:
        return list(csv.DictReader(f, delimiter="\t"))


def ordn(rid):
    return int(rid.rsplit(":", 1)[1])


base_ref = sys.argv[1] if len(sys.argv) > 1 else "origin/master"
base, now = {}, {}
for fn in FILES:
    for r in parse(subprocess.run(["git", "show", "%s:%s%s" % (base_ref, INV, fn)],
                                  capture_output=True, text=True, check=True).stdout):
        base[ordn(r["id"])] = r
    with open(INV + fn) as f:
        for r in parse(f.read()):
            now[ordn(r["id"])] = r
problems = []
if set(base) != set(now):
    problems.append("row sets differ")

# contents: list of (start, unit) in listed order; section of a page = the last listed entry whose
# start is <= page; the page is "shared" when it equals that entry's start and some earlier-listed
# entry has a smaller start (i.e. text of the previous entry can stand on it).
contents = [(int(r["start"]), r["unit"]) for r in table("contents-v1e2.tsv")]
rank = {u: i for i, (_, u) in enumerate(contents)}


def owner(p):
    best = None
    for s, u in contents:
        if s <= p:
            best = (s, u)
    return best


def previous_owner(p):
    s0, _ = owner(p)
    return owner(s0 - 1)[1]


def text_unit(r, shared):
    p = int(r["page"])
    s0, u = owner(p)
    if p == s0 and any(s < p for s, _ in contents):
        prev = previous_owner(p)
        names_ex = "exercise" in (r["printed_key"] + " " + r["summary"].split(":")[0]).lower() \
            or re.search(r":ex-\d+$", r["item"] or "")
        if names_ex:
            return prev, "observed"
        d = shared[r["id"]]
        assert set(d["candidates"].split("|")) == {prev, u}, r["id"]
        if d["standing"] == "unchanged":
            return None
        return d["unit"], "provisional"
    return u, "observed"


shared = {r["id"]: r for r in table("shared.tsv")}
expect = {}
for n, r in base.items():
    pg = r["page"]
    if not pg.isdigit():
        continue
    p = int(pg)
    if p <= 463 and r["unit"] in ("v1e2", "v1e2:2.3"):
        got = text_unit(r, shared)
        if got:
            expect[n] = ("v1e2:" + got[0], got[1])
    elif 607 <= p <= 634 and r["unit"] == "v1e2":
        u = owner(p)[1]
        expect[n] = ("v1e2:" + {"appendix-a": "app-a", "appendix-b": "app-b"}.get(u, u), "observed")

# T0: rows observed in a named section before this change lie in that section's span or answers
for n, r in base.items():
    if r["unit"].count(":") == 1 and r["unit"] not in ("v1e2:answers", "v1e2:index", "v1e2:2.3") \
            and r["page"].isdigit():
        p, sec = int(r["page"]), r["unit"].split(":")[1]
        if p <= 463:
            s0, u = owner(p)
            ok = u == sec or (p == s0 and previous_owner(p) == sec)
        else:
            ok = 465 <= p <= 606
        if not ok:
            problems.append("T0 %d %s p%d" % (n, sec, p))

# answers: anchors
anchor = {}
for r in table("pairs.tsv"):
    a, t = ordn(r["answer_row"]), ordn(r["text_row"])
    tr = now[t]
    if tr["standing"] != "observed" or tr["unit"] != "v1e2:" + r["section"]:
        problems.append("pair %d-%d: text row not observed in %s" % (a, t, r["section"]))
    if anchor.setdefault(a, r["section"]) != r["section"]:
        problems.append("anchor %d has two sections" % a)
for a, s in A2.items():
    if anchor.setdefault(a, s) != s:
        problems.append("A2 %d conflicts" % a)
anch = sorted((int(base[a]["page"]), s, a) for a, s in anchor.items())
for i in range(len(anch)):
    for j in range(len(anch)):
        if anch[i][0] < anch[j][0] and rank[anch[i][1]] > rank[anch[j][1]]:
            problems.append("T1 %d %s p%d before %d %s p%d" % (anch[i][2], anch[i][1], anch[i][0],
                                                               anch[j][2], anch[j][1], anch[j][0]))
prov = {ordn(r["id"]): r["section"] for r in table("provisional.tsv")}
for n, r in base.items():
    if r["unit"] != "v1e2:answers" and n not in anchor:
        continue
    p = int(r["page"])
    if n in anchor:
        expect[n] = ("v1e2:" + anchor[n], "observed")
        continue
    pages_of = {}
    for q, s, _ in anch:
        pages_of.setdefault(s, []).append(q)
    hit = []
    for s, qs in pages_of.items():
        lower = [q for q in qs if q < p]
        upper = [q for q in qs if q > p]
        if lower and upper:
            lo, hi = max(lower), min(upper)
            if not [t for q, t, _ in anch if lo <= q <= hi and t != s]:
                hit.append(s)
    if len(hit) > 1:
        problems.append("%d sandwiched in two sections" % n)
    if hit:
        expect[n] = ("v1e2:" + hit[0], "observed")
    elif n in prov:
        lo = max([rank[s] for q, s, _ in anch if q < p] or [0])
        hi = min([rank[s] for q, s, _ in anch if q > p] or [len(rank)])
        if not lo <= rank[prov[n]] <= hi:
            problems.append("%d provisional section %s outside candidates" % (n, prov[n]))
        expect[n] = ("v1e2:" + prov[n], "provisional")

# compare
changed = set()
for n in base:
    b, w = base[n], now[n]
    diff = {f for f in b if b[f] != w[f]}
    if diff - FIELDS_MAY_CHANGE:
        problems.append("%d changed %s" % (n, sorted(diff - FIELDS_MAY_CHANGE)))
    want = expect.get(n, (b["unit"], b["standing"]))
    if (w["unit"], w["standing"]) != want:
        problems.append("%d unit/standing %s/%s != %s/%s" % ((n, w["unit"], w["standing"]) + want))
    if w["item"] != b["item"]:
        if not (w["item"].startswith(w["unit"] + ":") and
                re.search(r":(ex|ans|eq|alg|prog|table|fig)-[0-9A-Z]+$", w["item"])):
            problems.append("%d item %s" % (n, w["item"]))
    if diff:
        changed.add(n)
listed = {ordn(r["id"]) for name in ("changes-text.tsv", "changes-answers.tsv") for r in table(name)}
if changed != listed:
    problems.append("changed rows != changes tables: %s" % sorted(changed ^ listed)[:10])
n_obs = sum(1 for n in changed if now[n]["standing"] == "observed")
print("changed", len(changed), "observed", n_obs, "provisional", len(changed) - n_obs,
      "anchors", len(anch), "problems", len(problems))
for p in problems:
    print("  " + p)
sys.exit(1 if problems else 0)
