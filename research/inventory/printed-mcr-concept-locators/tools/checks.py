#!/usr/bin/env python3
"""Checks (a)-(c) of ../LOG.md over data/locators.tsv. Usage (repository root): python3 -I checks.py

(a) span: the carried printed page lies in the W unit record's pages, exercise_pages or answer_pages span.
(b) errata: rows of inventory/errata/*/ for work W and unit W:SEC whose concepts column names the
    concept, or whose summary/printed_key names its label or an alias; the printed page of each
    such row is compared with the carried page (same page, or which pages the concept occupies).
(c) exercises: for concepts the pf3b 7.2.1.4 exercise-semantics sidecar links, the linked exercise
    numbers exist in the W:7.2.1.4 exercises table, and the carried page is one of those exercises'
    page or answer page (reported, not required: a concept may also occur in the text).
Writes data/check-a.tsv, data/check-b.tsv, data/check-c.tsv and prints a summary.
"""
import csv, glob, re, tomllib
from collections import Counter

HERE = "research/inventory/printed-mcr-concept-locators"


def tsv(p):
    return list(csv.DictReader(open(p, encoding="utf-8"), delimiter="\t"))


def spans(s):
    return [(int(a), int(b or a)) for a, b in re.findall(r"(\d+)(?:-(\d+))?", s.split("#")[0])]


def write(name, head, rows):
    with open(f"{HERE}/data/{name}", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(head)
        w.writerows(rows)


L = [r for r in tsv(f"{HERE}/data/locators.tsv") if r["printed_locator"]]
# (a)
A = []
for r in L:
    w, sec = r["printed_locator"].split(":")
    u = tomllib.load(open(f"inventory/units/{w}/{sec}.toml", "rb"))
    pg = int(r["printed_page"].split("-")[0])
    sp = [s for k in ("pages", "exercise_pages", "answer_pages") for s in spans(str(u.get(k, "")))]
    ok = any(a <= pg <= b for a, b in sp)
    A.append([r["concept"], r["printed_locator"], pg, u.get("pages", ""), u.get("answer_pages", ""), "pass" if ok else "FAIL"])
write("check-a.tsv", ["concept", "printed_locator", "printed_page", "unit_pages", "unit_answer_pages", "verdict"], A)

# (b)
E = [e for p in glob.glob("inventory/errata/*/*.tsv") for e in tsv(p)]
names = {}
for c in {r["concept"] for r in L}:
    d = tomllib.load(open(f"inventory/concepts/{c}.toml", "rb"))
    lab = re.sub(r"\s*\(.*?\)", "", d["label"]).strip()
    names[c] = [x for x in [lab] + d.get("aliases", []) if len(x) >= 5]
B = []
for r in L:
    c, loc, pg = r["concept"], r["printed_locator"], int(r["printed_page"].split("-")[0])
    for e in E:
        if e["unit"] != loc:
            continue
        hit = c in [x.strip() for x in e["concepts"].split(";")]
        txt = (e["summary"] + " " + e["printed_key"]).lower()
        term = next((n for n in names[c] if re.search(r"\b" + re.escape(n.lower()) + r"\b", txt)), "")
        if hit or term:
            ep = e["page"]
            rel = "same page" if ep == str(pg) else (f"other page (errata p.{ep})")
            B.append([c, loc, pg, e["id"], ep, "concepts column" if hit else f"names '{term}'", rel, e["summary"][:160]])
write("check-b.tsv", ["concept", "printed_locator", "carried_page", "erratum", "erratum_page", "match", "relation", "erratum_summary"], B)

# (c)
S = tsv("inventory/units/pf3b/7.2.1.4.exercise-semantics.tsv")
links = {}
for s in S:
    n = s["item"].rsplit("-", 1)[1]
    for x in s["links"].split(";"):
        t = x.strip().lstrip("~").split(":", 1)
        if len(t) == 2:
            links.setdefault(t[1], set()).add(n)
C = []
for r in L:
    w, sec = r["printed_locator"].split(":")
    if sec != "7.2.1.4" or r["concept"] not in links:
        continue
    ex = {x["n"]: x for x in tsv(f"inventory/units/{w}/7.2.1.4.exercises.tsv")}
    ns = sorted(links[r["concept"]], key=int)
    missing = [n for n in ns if n not in ex]
    pages = {p for n in ns if n in ex for k in ("page", "answer_page") for p in re.findall(r"\d+", ex[n][k])}
    C.append([r["concept"], r["printed_locator"], r["printed_page"], ",".join(ns), ",".join(missing) or "none",
              "carried page is a linked exercise's page" if r["printed_page"].split("-")[0] in pages else "carried page from another occurrence"])
write("check-c.tsv", ["concept", "printed_locator", "carried_page", "linked_exercises", "missing_in_printed_table", "relation"], C)

print("(a)", Counter(x[-1] for x in A))
print("(b)", len(B), "errata rows;", Counter(x[6].split(" (")[0] for x in B), "over", len({(x[0], x[1]) for x in B}), "locators")
print("(c)", len(C), "locators;", Counter(x[-1] for x in C), "; missing exercises:", sum(x[4] != "none" for x in C))
