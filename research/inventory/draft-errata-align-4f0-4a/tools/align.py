#!/usr/bin/env python3
"""Align the integrated rows of one errata file with the pre-fascicle drafts, zone by zone.

Format of the 4f1/4f2/4f4 alignments, plus a reading test. For every integrated row
(inventory/errata/<FILE>/*.tsv) whose printed page falls in a zone of ZONES.tsv:

* item test: when the row names an exercise, answer, rating, equation, table, figure, step or
  algorithm, find that item in the draft's unit record, exercise sidecar or (equations only) the
  draft page text, and compare its draft page with printed page - zone offset:
  `exact`, `off-by-k`, `no-draft-item` (the draft has no such item) or `draft-page-unrecorded`;
* reading test: when the erratum body says `OLD \\becomes NEW`, the OLD reading (TeX stripped,
  normalised to lower-case word tokens, never written out) is sought on the mapped draft page and
  then, when it is long enough to be distinctive, on the pages up to 2 either side: `before` = yes / no / near(+k) / weak (too short to test);
  NEW, when it adds tokens OLD lacks, is sought on the mapped page and its two neighbours:
  `after_absent` = yes (the draft still reads the old way there) / no;
  (Lists vendored only as PostScript, such as all4a-pre.ps.gz, get the item test alone.)
* rating rows compare the replaced rating with the draft sidecar's rating: `rating_match`.

An item one page short of the mapped page whose OLD reading is on the mapped page is
`exact (item continues; page reading)`: the sidecars record where an item starts.
A row with no item and an OLD reading found on the mapped page is `exact (page reading)`; with a
reading found nearby, `reading-off-by-k`; with nothing testable, `page-only`.

Draft text: pagetext.json from research/inventory/v1f1-mmix-draft/tools/pagetext.py over a PDF
rendered with Ghostscript pdfwrite from the pinned, digest-checked PostScript in sources/cache/.
Readings are compared in memory; the output holds verdicts only, no transcription.

Usage: align.py REPO_ROOT ERRATA_FILE[,ERRATA_FILE...] ZONES.tsv > data/errata-align-<file>.tsv
"""
import collections
import csv
import glob
import json
import re
import sys
import tomllib

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from texnorm import tokens  # noqa: E402

UNIT = {"pf0a": None, "pf0b": "7.1.1", "pf0c": "7.1.2", "pf1a": "7.1.3", "pf1b": "7.1.4",
        "pf2a": None, "pf2b": "7.2.1.2", "pf3a": "7.2.1.3", "pf3b": None, "pf4a": "7.2.1.6",
        "pf4b": "7.2.1.7"}
CACHE = {"pf0a": "fasc0a", "pf0b": "fasc0b", "pf0c": "fasc0c", "pf1a": "fasc1a", "pf1b": "fasc1b",
         "pf2a": "fasc2a", "pf2b": "fasc2b", "pf3a": "fasc3a", "pf3b": "fasc3b", "pf4a": "fasc4a",
         "pf4b": "fasc4b"}
HEAD = re.compile(r"^\\(bugonpage|amendpage|improvepage|planforpage)\s")


def bodies(path):
    """ordinal -> body text of each entry (1-based over all entries, as entries.py counts)."""
    lines = open(path, encoding="latin-1").read().split("\n")
    out, n, i = {}, 0, 0
    while i < len(lines):
        if not HEAD.match(lines[i]):
            i += 1
            continue
        n += 1
        while not re.search(r"\(\d\d\.\d\d\.\d\d\)\s*$", lines[i]):
            i += 1
        j = i + 1
        while j < len(lines) and not lines[j].startswith("\\endchange"):
            j += 1
        out[n] = "\n".join(lines[i + 1:j])
        i = j
    return out


def draft_pages(root, w):
    """printed page number -> normalised token string, from the cached page-text JSON.

    Folios are read from the page itself; where a running head hides the folio (pf0a's odd
    pages print the section number), the page is numbered from its neighbours by index."""
    d = json.load(open(f"{root}/sources/cache/{CACHE[w]}.json"))
    base = next(p["index"] - int(p["printed"]) for p in d if p["printed"].isdigit()
                and int(p["printed"]) in (0, 1))
    pages, raw = {}, {}
    for p in d:
        n = p["index"] - base
        if n < 0:
            continue
        t = re.sub(r"-\n", "", p["text"])
        pages[n] = " ".join(tokens(t))
        raw[n] = t
    return pages, raw


def load_draft(root, w):
    sec = UNIT[w]
    recs, ex = {}, {}
    for fn in sorted(glob.glob(f"{root}/inventory/units/{w}/*.toml")):
        s = fn.rsplit("/", 1)[1][:-5]
        recs[s] = tomllib.load(open(fn, "rb"))
        side = f"{root}/inventory/units/{w}/{s}.exercises.tsv"
        try:
            ex[s] = {int(r["n"]): r for r in csv.DictReader(open(side), delimiter="\t")}
        except FileNotFoundError:
            ex[s] = {}
    return sec, recs, ex


def span(p):
    nums = [int(x) for x in re.findall(r"\d+", str(p or ""))]
    return (min(nums), max(nums)) if nums else None


def contains(page, toks):
    return f" {' '.join(toks)} " in f" {page} "


def shingle_hit(page, toks, k=4):
    """Fraction of OLD's k-token shingles present on the page (OLD of >= k tokens)."""
    sh = [" ".join(toks[i:i + k]) for i in range(len(toks) - k + 1)]
    pg = f" {page} "
    return sum(f" {s} " in pg for s in sh) / len(sh)


def char_hit(page, toks, k=8):
    """Fraction of OLD's k-character shingles (spaces removed) present on the page: the test
    for mathematics, whose extracted subscripts and superscripts break the token stream."""
    s, pg = "".join(toks), page.replace(" ", "")
    sh = [s[i:i + k] for i in range(len(s) - k + 1)]
    return sum(x in pg for x in sh) / len(sh)


def reading_on(page, toks):
    if len(toks) >= 4 and shingle_hit(page, toks) >= 0.6:
        return True
    if len("".join(toks)) >= 8 and char_hit(page, toks) >= 0.7:
        return True
    return contains(page, toks)


def testable(toks):
    """Long enough to be distinctive: 8 or more characters, or a word of 4+ letters among
    several tokens. Short mathematics (x1x2x3) and lone numbers or ratings are `weak`."""
    if any(re.fullmatch(r"\d*(?:pt|em)|(?:height|depth|width)\d*|to\d+", t) for t in toks):
        return False  # a TeX picture: its tokens are box dimensions, not words on the page
    chars = len("".join(toks))
    return chars >= 8 or (len(toks) >= 2 and any(len(t) >= 4 and t.isalpha() for t in toks))


LINE = re.compile(r"^\s*(?:\\ninepoint\s*)?(?:\{\\(?:it|sl)\s*)?(?:lines?|step [A-Z]\d+)\s+[^:\n]{0,40}:\}?\s*")


def old_new(body):
    """The \\becomes pairs of an entry: [(OLD fragments, NEW tokens)], OLD split at \\dots
    (an elision) and stripped of a leading 'line N:' label."""
    pairs = []
    for seg in re.split(r"\\nl\b", body):
        if "\\becomes" not in seg:
            continue
        old, new = seg.split("\\becomes", 1)
        old = LINE.sub("", re.sub(r"^\s*\\ninepoint\s*", "", old.strip()))
        frags = [tokens(f) for f in re.split(r"\\(?:dots|ldots)\b", old)]
        pairs.append(([f for f in frags if f], tokens(new)))
    return pairs


def item_of(row, key):
    """(locator kind, number) named by the integrated row's item, else by the printed key."""
    m = re.search(r":(ex|ans|eq|table|fig|alg|thm|lemma|cor)-(\w+)$", row["item"])
    loc = re.sub(r"\{\\it\s*|\\/\}|\$|\{|\}|~", " ", key)
    if "rating" in loc:
        r = re.search(r"exercise (\d+)", loc)
        if r:
            return "rating", r.group(1)
    st = re.search(r"step ([A-Z]\d+)", loc)
    if st:
        a = re.search(r"answer (\d+)", loc)
        return "step", st.group(1) + (f"@ans-{a.group(1)}" if a else "")
    if m:
        k = {"ex": "exercise", "ans": "answer", "eq": "equation", "table": "table",
             "fig": "figure", "alg": "algorithm", "thm": "theorem", "lemma": "lemma",
             "cor": "corollary"}[m.group(1)]
        return k, m.group(2)
    for pat, k in ((r"answer (\d+)", "answer"), (r"exercise (\d+)", "exercise"),
                   (r"Fig(?:ure|\.)\s*(\d+)", "figure"), (r"Table (\d+)", "table"),
                   (r"\\eq\s*\(?(\d+)", "equation"), (r"Algorithm ([A-Z])", "algorithm")):
        mm = re.search(pat, loc)
        if mm:
            return k, mm.group(1)
    return "page", ""


def find_item(kind, n, w, sec, recs, ex, pages_raw, region_pages):
    """(draft item id, draft page span) or ('', None)."""
    if kind in ("exercise", "rating", "answer"):
        for s, side in ex.items():
            if sec and s != sec:
                continue
            if n.isdigit() and int(n) in side:
                r = side[int(n)]
                if kind == "answer":
                    return r["item"].replace(":ex-", ":ans-"), span(r["answer_page"])
                return r["item"], span(r["page"])
        return "", None
    if kind == "step":
        st, _, ans = n.partition("@ans-")
        for s, rec in recs.items():
            for a in rec.get("algorithms", []):
                steps = [x.strip() for x in re.split(r"[,;:]", a.get("steps", ""))]
                if st in steps and (not ans or str(a.get("answer")) == ans):
                    return a["id"], span(a["page"])
        return "", None
    if kind == "equation":
        hits = [p for p in sorted(region_pages)
                if re.search(r"\(\s*%s\s*\)\s*$" % n, pages_raw.get(p, ""), re.M)]
        if hits:
            return f"{w}:{sec}:eq-{n}", (hits[0], hits[0]) if len(hits) == 1 else (hits[0], hits[-1])
        return f"{w}:{sec}:eq-{n}", None
    field = {"table": "tables", "figure": "figures", "algorithm": "algorithms",
             "theorem": "theorems", "lemma": "theorems", "corollary": "theorems"}[kind]
    suffix = {"table": "table", "figure": "fig", "algorithm": "alg", "theorem": "thm",
              "lemma": "lemma", "corollary": "cor"}[kind]
    for s, rec in recs.items():
        for it in rec.get(field, []):
            if it["id"].endswith(f":{suffix}-{n}"):
                return it["id"], span(it["page"])
    return "", None


def main(root, efiles, zfile):
    zones = list(csv.DictReader(open(zfile), delimiter="\t"))
    body, rows = {}, []
    for efile in efiles.split(","):
        tex = f"{root}/sources/knuth/errata/{efile}"
        if efile.endswith(".textxt"):  # PostScript-only lists have no vendored bodies to read
            body.update({f"{efile}:{k}": v for k, v in bodies(tex).items()})
        part = []
        for fn in sorted(glob.glob(f"{root}/inventory/errata/{efile}/*.tsv")):
            part += list(csv.DictReader(open(fn), delimiter="\t"))
        rows += sorted(part, key=lambda r: int(r["id"].split(":")[1]))
    drafts = {}
    out = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    out.writerow(["id", "printed_key", "printed_page", "printed_unit", "locator", "number", "zone",
                  "draft", "offset", "draft_item", "draft_page", "verdict", "before_in_draft",
                  "after_absent_from_draft", "rating_match", "printed_item"])
    counts = collections.Counter()
    for r in rows:
        if not r["page"].isdigit():
            continue
        page = int(r["page"])
        z = next((z for z in zones if int(z["lo"]) <= page <= int(z["hi"])
                  and (not z.get("unit") or z["unit"] == r["unit"])), None)
        if z is None:
            continue
        w, off = z["draft"], int(z["offset"])
        if w not in drafts:
            drafts[w] = (draft_pages(root, w), load_draft(root, w))
        (pages, raw), (sec0, recs, ex) = drafts[w]
        sec = z.get("section") or sec0
        lo_d, hi_d = (int(x) for x in z["draft_region"].split("-"))
        region = range(lo_d, hi_d + 1)
        kind, n = item_of(r, r["printed_key"])
        if kind == "answer" and z["region"] != "answers":
            kind = "page"  # an answer named in a text-zone key is a cross-reference
        target = page - off
        item, sp, verdict = "", None, ""
        if kind != "page" and not recs:
            item = "(draft not inventoried)"
        elif kind != "page":
            item, sp = find_item(kind, n, w, sec, recs, ex, raw, region)
            if not item and kind == "figure":
                # figure numbers shift between draft and book: the one figure on the mapped page
                on = [f["id"] for rec in recs.values() for f in rec.get("figures", [])
                      if span(f["page"]) and span(f["page"])[0] <= target <= span(f["page"])[1]]
                if len(on) == 1:
                    item, sp = on[0], (target, target)
                    verdict = f"renumbered (draft {on[0].rsplit(':', 1)[1]} on the mapped page)"
                else:
                    verdict = "no-draft-item"
            elif not item:
                verdict = "no-draft-item"
            elif sp is None:
                verdict = "draft-page-unrecorded"
            else:
                d = 0 if sp[0] <= target <= sp[1] else min(abs(target - sp[0]), abs(target - sp[1]))
                verdict = "exact" if d == 0 else f"off-by-{d}"
        pairs = old_new(body.get(r["id"], ""))
        before = after = rating = ""
        frags = [f for olds, _ in pairs for f in olds if testable(f)]
        if frags:
            def score(p):
                return sum(reading_on(pages.get(p, ""), f) for f in frags) / len(frags)
            if score(target) >= 0.5:
                before = "yes"
            else:
                long_ = all(len(f) >= 4 or len("".join(f)) >= 16 for f in frags)
                near = [k for k in (1, -1, 2, -2) if long_ and score(target + k) >= 0.5]
                before = f"near({near[0]:+d})" if near else "no"
            near_text = " ".join(pages.get(target + k, "") for k in (-1, 0, 1))
            news = [nw for olds, nw in pairs if testable(nw)
                    and any(t not in {x for o in olds for x in o} for t in nw)]
            if news:
                after = "no" if any(reading_on(near_text, nw) for nw in news) else "yes"
        elif pairs:
            before = "weak"
        if kind == "rating" and pairs and item and recs:
            side = ex.get(sec, {})
            draft_rating = side[int(n)]["rating"] if int(n) in side else ""
            old = [x for o in pairs[0][0] for x in o]
            rating = "yes" if " ".join(tokens(draft_rating)) == " ".join(old) else "no"
        if verdict == "off-by-1" and sp and target == sp[1] + 1 and before == "yes":
            verdict = "exact (item continues; page reading)"
        if kind == "page" or not verdict:
            if before == "yes":
                verdict = "exact (page reading)"
            elif before.startswith("near"):
                verdict = f"reading-off-by-{abs(int(before[5:-1]))}"
            elif before == "no":
                verdict = "reading-not-found"
            else:
                verdict = "page-only"
            if not (lo_d <= target <= hi_d):
                verdict += " (outside draft region)"
        counts[verdict.split(" (")[0] if "reading" not in verdict else verdict] += 1
        out.writerow([r["id"], r["printed_key"], page, r["unit"], kind, n, z["label"], w, off, item,
                      "" if sp is None else (str(sp[0]) if sp[0] == sp[1] else f"{sp[0]}-{sp[1]}"),
                      verdict, before, after, rating, r["item"]])
    print("verdicts:", dict(sorted(counts.items())), file=sys.stderr)


if __name__ == "__main__":
    main(*sys.argv[1:4])
