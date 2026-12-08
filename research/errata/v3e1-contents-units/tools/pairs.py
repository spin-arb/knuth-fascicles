#!/usr/bin/env python3
"""Candidate A1 pairs for err3-1e (LOG.md 10:35Z): an answer-page row naming answer N and a text row
placed observed in a section, naming exercise N. Prints same-date candidates, then (with --topic)
same-number candidates of other dates, for reading. The reviewed table is data/pairs.tsv.

Numbers: the answer's from err3-1e-resolution's annotation (`ans-N`) plus ranges or pairs named in
its summary; the exercise's from the placed item (`ex-N`) plus ranges or pairs in its summary.
Usage (repository root, after place_text.py --apply): pairs.py [--topic]
"""
import csv
import re
import sys

INV = "inventory/errata/err3-1e.ps.gz/"
ANN = "research/errata/err3-1e-resolution/data/annotations.psv"
RANGE = re.compile(r"(?:exercises?|answers?) (\d+)\s*(?:-|to|and|through)\s*(\d+)", re.I)
SINGLE = re.compile(r"(?:exercises?|answers?) (\d+)", re.I)


def load(fn):
    with open(INV + fn) as f:
        lines = f.read().split("\n")
    head = lines[0].split("\t")
    return [dict(zip(head, l.split("\t"))) for l in lines[1:] if l]


def spec():
    out = {}
    with open(ANN) as f:
        for line in f:
            o, s = line.split("|")[:2]
            out["err3-1e.ps.gz:" + o] = s
    return out


def numbers(text, base):
    s = set(base)
    for a, b in RANGE.findall(text):
        a, b = int(a), int(b)
        if 0 < b - a <= 12:
            s |= set(range(a, b + 1))
    if not s:
        s |= {int(x) for x in SINGLE.findall(text)[:1]}
    return s


def main():
    sp = spec()
    text = [r for r in load("p5-570.tsv") if r["standing"] == "observed" and r["unit"] not in ("v3e1", "v3e1:5", "v3e1:6")]
    ans = load("p571-700.tsv")
    tex, anr = [], []
    for t in text:
        m = re.search(r":ex-(\d+)$", t["item"])
        base = {int(m.group(1))} if m else set()
        if not m and not re.search(r"\bexercises?\b", t["summary"] + t["printed_key"], re.I):
            continue
        n = numbers(t["summary"], base)
        if n:
            tex.append((t, n))
    for a in ans:
        m = re.match(r"ans-(\d+)$", sp[a["id"]])
        base = {int(m.group(1))} if m else set()
        n = numbers(a["summary"] + " " + a["printed_key"], base)
        if n:
            anr.append((a, n))
    topic = "--topic" in sys.argv
    w = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    w.writerow(["answer_row", "text_row", "section", "answer_page", "numbers", "answer_date",
                "text_date", "text_summary", "answer_summary"])
    for a, an in anr:
        for t, tn in tex:
            common = an & tn
            if not common:
                continue
            same = a["date"] == t["date"]
            if same != (not topic):
                continue
            w.writerow([a["id"], t["id"], t["unit"].split(":", 1)[1], a["page"],
                        ",".join(map(str, sorted(common))), a["date"], t["date"],
                        t["summary"], a["summary"]])
    print("answers with numbers", len(anr), "exercise rows", len(tex), file=sys.stderr)


if __name__ == "__main__":
    main()
