#!/usr/bin/env python3
"""Re-check a seeded sample of printed-unit assertions against the draft rendering and the errata TeX.

For each sampled item: its label/number is searched on the claimed page of the draft rendering
(page identity), and for `observed` items every cited erratum's head in the vendored TeX is
checked to carry that printed page.

    python3 -I sample_check.py RENDER6 RENDER7 [SEED]
"""
import random
import re
import sys
import tomllib
from pathlib import Path

REPO = Path(__file__).resolve().parents[4]
OFF = {"v4f6": 7, "v4f7": 13}
TEX = {"v4f6": "err4f6.textxt", "v4f7": "err4f7.textxt"}
ROMAN = {"vi": 6, "vii": 7, "viii": 8, "ix": 9, "x": 10, "xi": 11}


def ff(work, page):
    page = page.split("-")[0]
    return (int(page) if page.isdigit() else ROMAN[page] - 1) + (OFF[work] if page.isdigit() else 0)


def heads(work):
    txt = (REPO / "sources/knuth/errata" / TEX[work]).read_text("utf-8", errors="replace")
    return re.findall(r"\\(?:bug|amend|improve|plan)\w*page\s+(\S+?)\.([0-9ivx]+)", txt)


def main(r6, r7, seed=20261207):
    pages = {"v4f6": Path(r6).read_text("utf-8", "replace").split("\f"),
             "v4f7": Path(r7).read_text("utf-8", "replace").split("\f")}
    pool = []
    for work, secs in (("v4f6", ["7.2.2.2"]), ("v4f7", ["7.2.2.3", "7.4.1.2", "7.5.1"])):
        for s in secs:
            d = tomllib.loads((REPO / f"inventory/units/{work}/{s}.toml").read_text("utf-8"))
            for g in ("algorithms", "theorems", "figures", "tables"):
                for e in d[g]:
                    pool.append((work, g, e))
    rng = random.Random(int(seed))
    sample = rng.sample(pool, 12)
    ok = 0
    for work, g, e in sample:
        suf = e["id"].split(":")[-1]
        kind, _, tag = suf.partition("-")
        word = {"alg": "Algorithm", "thm": "Theorem", "lemma": "Lemma", "cor": "Corollary",
                "fig": "Fig.", "table": "Table", "prog": "Program"}[kind]
        first, last = e["page"].split("-")[0], e["page"].split("-")[-1]
        text = "".join(pages[work][ff(work, p)] for p in {first, last})
        if kind == "alg" and "steps" in e and e["steps"] not in ("unknown", "see step list"):
            pat = re.escape(e["steps"].split(",")[0].strip()) + r"\."
        elif kind in ("fig", "table"):
            pat = re.escape(word) + r"\s*" + re.escape(tag) + r"\b"
        else:
            pat = re.escape(word) + r"\s+" + re.escape(tag.rstrip("′+$")) 
        found = bool(re.search(pat, text))
        cited_ok = True
        if e["standing"] == "observed":
            hs = heads(work)
            cited_ok = any(p in (first, last) or (p.isdigit() and first.isdigit() and int(first) <= int(p) <= int(last))
                           for _, p in hs)
        verdict = "agree" if found and cited_ok else "CHECK"
        ok += verdict == "agree"
        print(f"{e['id']}\t{e['page']}\t{e['standing']}\tpattern {pat!r} on draft page: {found}\t{verdict}")
    print(f"{ok}/{len(sample)} agree")


if __name__ == "__main__":
    main(*sys.argv[1:])
