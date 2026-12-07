#!/usr/bin/env python3
"""Align err4f1 heads with the pf1a/pf1b draft records, zone by zone (4f2/4f3 format).

Reads only locators: the err4f1 rows of errata-heads.tsv, the pf1a/pf1b unit records and exercise
sidecars. For each head naming an exercise, answer, step, figure or numbered equation, assign the
printed page to a zone (constant offset printed - draft, from research/errata/err4f1/README.md),
find the named item in that zone's draft and compare. Writes the alignment TSV to stdout and a
verdict count to stderr.

Usage: align_4f1.py REPO_ROOT > data/errata-align-4f1.tsv
"""
import collections
import csv
import re
import sys
import tomllib

# (first printed page, last printed page, zone label, draft, region, offset)
ZONES = [
    (1, 69, "7.1.3 text and exercises", "pf1a", "main", 0),
    (70, 148, "7.1.4 text and exercises", "pf1b", "main", 70),
    (149, 186, "answers for 7.1.3", "pf1a", "answers", 78),
    (187, 244, "answers for 7.1.4", "pf1b", "answers", 108),
]
UNIT = {"pf1a": "7.1.3", "pf1b": "7.1.4"}


def load(root):
    D = {}
    for w, s in UNIT.items():
        rec = tomllib.load(open(f"{root}/inventory/units/{w}/{s}.toml", "rb"))
        ex = {}
        with open(f"{root}/inventory/units/{w}/{s}.exercises.tsv") as f:
            for r in csv.DictReader(f, delimiter="\t"):
                ex[int(r["n"])] = r
        D[w] = (rec, ex)
    eqp = {}
    with open(f"{root}/research/inventory/v4f1-printed-units/data/draft-equation-pages.tsv") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            eqp[(r["draft"], r["equation"])] = r["draft_page"]
    return D, eqp


def printed_items(root):
    """The item each integrated err4f1 row already assigns (inventory/errata/err4f1.textxt/)."""
    import glob
    out = {}
    for path in glob.glob(f"{root}/inventory/errata/err4f1.textxt/*.tsv"):
        for r in csv.DictReader(open(path), delimiter="\t"):
            out[r["id"]] = r["item"]
    return out


def zone_of(page, number=None, kind=None):
    if page == 70 and kind == "exercise":
        # p.70 holds the end of 7.1.3's exercises and the start of 7.1.4 (err4f1 README)
        return ZONES[0][:2] + ("7.1.3 text and exercises (p.70 shared)", "pf1a", "main", 0)
    for z in ZONES:
        if z[0] <= page <= z[1]:
            return z
    return None


def first_page(p):
    m = re.match(r"\d+", p or "")
    return int(m.group()) if m else None


def pages_of(p):
    nums = [int(x) for x in re.findall(r"\d+", p or "")]
    return (min(nums), max(nums)) if nums else None


def main(root):
    D, eqp = load(root)
    PI = printed_items(root)
    out = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    out.writerow(["id", "printed_key", "printed_page", "locator", "number", "zone", "draft",
                  "draft_item", "draft_page", "offset", "verdict", "printed_item"])
    counts = collections.Counter()
    for f in csv.reader(open(f"{root}/research/inventory/initial-research-surface/data/errata-heads.tsv"),
                        delimiter="\t"):
        if f[1] != "err4f1.textxt" or f[11] == "example" or not f[8].isdigit():
            continue
        key, page = f[3], int(f[8])
        loc = re.sub(r"\{\\it\s*|\\/\}|\$|\{|\}|~", " ", key)
        found = None
        for pat, k in ((r"step ([A-Z]\d+)", "step"), (r"answer (\d+)", "answer"),
                       (r"exercise (\d+)", "exercise"), (r"Fig\.\s*(\d+)", "figure"),
                       (r"\\eq\s*\(?(\d+)", "equation")):
            m = re.search(pat, loc)
            if m:
                found = (k, m.group(1))
                break
        if not found and "new exercise" in key:
            found = ("exercise", "new")
        if not found:
            continue
        kind, n = found
        z = zone_of(page, n if n.isdigit() else None, kind)
        if z is None:
            out.writerow([f[0], key, page, kind, n, "outside zones", "", "", "", "", "no-zone", PI.get(f[0], "")])
            counts["no-zone"] += 1
            continue
        lo, hi, zlabel, w, region, off = z
        rec, ex = D[w]
        sec = UNIT[w]
        item = dpage = ""
        span = None
        if kind == "exercise" and n.isdigit() and int(n) in ex:
            item, span = ex[int(n)]["item"], pages_of(ex[int(n)]["page"])
        elif kind == "answer" and n.isdigit() and int(n) in ex and ex[int(n)]["answer_page"]:
            item = ex[int(n)]["item"].replace(":ex-", ":ans-")
            span = pages_of(ex[int(n)]["answer_page"])
        elif kind == "step":
            # a step named inside an answer: the algorithm stated in that answer
            am = re.search(r"answer (\d+)", loc)
            for a in rec.get("algorithms", []):
                steps = [s.strip() for s in a.get("steps", "").split(",")]
                if n in steps and (not am or str(a.get("answer")) == am.group(1)):
                    item, span = a["id"], pages_of(a["page"])
                    break
            if not item and am and int(am.group(1)) in ex:
                r = ex[int(am.group(1))]
                item = r["item"].replace(":ex-", ":ans-") + f" (step {n}; no algorithm record)"
                span = pages_of(r["answer_page"])
        elif kind == "figure":
            for fg in rec.get("figures", []):
                if fg["id"].endswith(f"fig-{n}"):
                    item, span = fg["id"], pages_of(fg["page"])
        elif kind == "equation":
            item = f"{w}:{sec}:eq-{n}"
            if eqp.get((w, n), "unknown") != "unknown":
                span = (int(eqp[(w, n)]),) * 2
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
