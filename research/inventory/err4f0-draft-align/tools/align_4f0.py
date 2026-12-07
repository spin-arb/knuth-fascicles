#!/usr/bin/env python3
"""Align err4f0 heads with the pf0a/pf0b/pf0c drafts, zone by zone (4f1 format).

Reads only locators: the err4f0 rows of errata-heads.tsv, the pf0b/pf0c unit records and exercise
sidecars, and data/draft-item-pages.tsv (pages read in the rendered drafts for equations, Algorithm
H and every pf0a item, since pf0a has no unit record). For each head naming an exercise, answer,
step, table, algorithm or numbered equation, assign the printed page to a zone (constant offset
printed - draft, research/errata/err4f0/README.md page map and
research/inventory/v4f0-published-unit-records/data/page-zones.tsv), find the named item in that
zone's draft and compare. Writes the alignment TSV to stdout and a verdict count to stderr.

Usage: align_4f0.py REPO_ROOT > data/replication-align-4f0.tsv
"""
import collections
import csv
import glob
import re
import sys
import tomllib

# (first printed page, last printed page, zone label, draft, region, offset)
ZONES = [
    (1, 35, "Section 7 text", "pf0a", "main", 0),
    (36, 46, "Section 7 exercises", "pf0a", "exercises", 0),
    (47, 96, "7.1 opening, 7.1.1 text and exercises", "pf0b", "main", 46),
    (97, 134, "7.1.2 text and exercises", "pf0c", "main", 97),
    (135, 153, "answers for Section 7", "pf0a", "answers", 87),
    (154, 180, "answers for 7.1.1", "pf0b", "answers", 103),
    (181, 200, "answers for 7.1.2", "pf0c", "answers", 143),
]
UNIT = {"pf0a": "7", "pf0b": "7.1.1", "pf0c": "7.1.2"}
HERE = "research/inventory/err4f0-draft-align"


def load(root):
    D = {}
    for w in ("pf0b", "pf0c"):
        s = UNIT[w]
        rec = tomllib.load(open(f"{root}/inventory/units/{w}/{s}.toml", "rb"))
        ex = {}
        with open(f"{root}/inventory/units/{w}/{s}.exercises.tsv") as f:
            for r in csv.DictReader(f, delimiter="\t"):
                ex[int(r["n"])] = r
        D[w] = (rec, ex)
    T = {}
    with open(f"{root}/{HERE}/data/draft-item-pages.tsv") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            T[(r["draft"], r["kind"], r["number"])] = r["draft_page"]
    return D, T


def printed_items(root):
    """The item each integrated err4f0 row already assigns (inventory/errata/err4f0.textxt/)."""
    out = {}
    for path in glob.glob(f"{root}/inventory/errata/err4f0.textxt/*.tsv"):
        for r in csv.DictReader(open(path), delimiter="\t"):
            out[r["id"]] = r["item"]
    return out


def pages_of(p):
    nums = [int(x) for x in re.findall(r"\d+", p or "")]
    return (min(nums), max(nums)) if nums else None


def locate(key):
    loc = re.sub(r"\{\\it\s*|\\/\}|\$|\{|\}|~", " ", key)
    for pat, k in ((r"step ([A-Z]\d+)", "step"), (r"answer (\d+)", "answer"),
                   (r"solution to exercise (\d+)", "answer"), (r"exercise (\d+)", "exercise"),
                   (r"Table (\d+)", "table"), (r"Algorithm ([A-Z])\b", "algorithm"),
                   (r"\\eq\s*\(?(\d+)", "equation")):
        m = re.search(pat, loc)
        if m:
            return k, m.group(1)
    return None


def main(root):
    D, T = load(root)
    PI = printed_items(root)
    out = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    out.writerow(["id", "printed_key", "printed_page", "locator", "number", "zone", "draft",
                  "draft_item", "draft_page", "offset", "verdict", "printed_item"])
    counts = collections.Counter()
    for f in csv.reader(open(f"{root}/research/inventory/initial-research-surface/data/errata-heads.tsv"),
                        delimiter="\t"):
        if f[1] != "err4f0.textxt" or f[11] == "example" or not f[8].isdigit():
            continue
        key, page = f[3], int(f[8])
        found = locate(key)
        if not found:
            continue
        kind, n = found
        z = next((z for z in ZONES if z[0] <= page <= z[1]), None)
        if z is None:
            out.writerow([f[0], key, page, kind, n, "outside zones", "", "", "", "", "no-zone", PI.get(f[0], "")])
            counts["no-zone"] += 1
            continue
        lo, hi, zlabel, w, region, off = z
        sec = UNIT[w]
        if w == "pf0c" and kind == "exercise":
            off = 96  # 7.1.2's exercises sit one page earlier than its text (err4f0 README)
        item, span = "", None
        if w == "pf0a":
            tk = {"answer": "answer", "exercise": "exercise", "equation": "equation",
                  "algorithm": "algorithm"}.get(kind)
            p = T.get(("pf0a", tk, n), "unknown") if tk else "unknown"
            if p != "unknown":
                tag = {"answer": "ans", "exercise": "ex", "equation": "eq", "algorithm": "alg"}[kind]
                item, span = f"pf0a:7:{tag}-{n} (no unit record; page read in the draft)", (int(p),) * 2
        else:
            rec, ex = D[w]
            if kind == "exercise" and int(n) in ex:
                item, span = ex[int(n)]["item"], pages_of(ex[int(n)]["page"])
            elif kind == "answer" and int(n) in ex and ex[int(n)]["answer_page"]:
                item, span = ex[int(n)]["item"].replace(":ex-", ":ans-"), pages_of(ex[int(n)]["answer_page"])
            elif kind == "step":
                for a in rec.get("algorithms", []):
                    if n in [s.strip() for s in a.get("steps", "").split(",")]:
                        item, span = a["id"], pages_of(a["page"])
                        break
            elif kind == "table":
                for t in rec.get("tables", []):
                    if t["id"].endswith(f"table-{n}"):
                        item, span = t["id"], pages_of(t["page"])
            elif kind == "equation":
                item = f"{w}:{sec}:eq-{n}"
                if T.get((w, "equation", n), "unknown") != "unknown":
                    span = (int(T[(w, "equation", n)]),) * 2
        dpage = ""
        if not item:
            verdict = "no-draft-item"
        elif span is None:
            verdict = "draft-page-unrecorded"
        else:
            dpage = str(span[0]) if span[0] == span[1] else f"{span[0]}-{span[1]}"
            target = page - off
            d = 0 if span[0] <= target <= span[1] else min(abs(target - span[0]), abs(target - span[1]))
            verdict = "exact" if d == 0 else ("off-by-one" if d == 1 else f"off-by-{d}")
        counts[verdict] += 1
        out.writerow([f[0], key, page, kind, n, zlabel, w, item, dpage, off, verdict, PI.get(f[0], "")])
    print("verdicts:", dict(counts), file=sys.stderr)


if __name__ == "__main__":
    main(sys.argv[1])
