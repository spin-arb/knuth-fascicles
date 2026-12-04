#!/usr/bin/env python3
"""Build located structure, unit records and errata page checks for Volume 1 Fascicle 1.

Inputs (all derived locally from the pinned, digest-checked fasc1.ps.gz; see LOG.md):
  pages.json   from tools/pagetext.py (per-page text, reading aid only)
  bold.json    from tools/psfonts.py  (bold runs per sheet: Knuth's heads)
  errata-heads.tsv from research/inventory/initial-research-surface/data (heads of err1f1.textxt)
Outputs:
  data/v1f1-structure.json   located items, no running text
  data/errata-pagecheck.tsv  each err1f1 head with an exercise, answer, step or program-line
                             locator, tested against the same locator in the 2004 draft
  inventory/units/v1f1/<section>.toml and <section>.exercises.tsv
Nothing here transcribes text: only Knuth's numbers, ratings, names and labels.

Usage: build_v1f1.py PAGES BOLD ERRATA_HEADS OUTDIR_DATA OUTDIR_UNITS
"""
import collections
import json
import re
import sys

SRC = "sources/registry.tsv:fasc1.ps.gz"
EDITION = "v1f1 zeroth printing (revision 15), 15 Feb 2004 draft (fasc1.ps.gz)"

# Section order and titles as printed in the draft's contents page (p.1) and section heads.
SECTIONS = [
    ("1.3´", "MMIX", None),
    ("1.3.1´", "Description of MMIX", "1.3´"),
    ("1.3.2´", "The MMIX Assembly Language", "1.3´"),
    ("1.3.3´", "Applications to Permutations", "1.3´"),
    ("1.4´", "Some Fundamental Programming Techniques", None),
    ("1.4.1´", "Subroutines", "1.4´"),
    ("1.4.2´", "Coroutines", "1.4´"),
    ("1.4.3´", "Interpretive Routines", "1.4´"),
]
HEAD = re.compile(r"^(1\.[34](?:\.\d)?´)\.\s+([A-Z][A-Za-z ]+)$")
EX = re.compile(r"^(\S )?(\d{1,2})\. \[\s*(HM|M)?\s*(\d{1,2})\s*\]")


def load_pages(path):
    P = json.load(open(path))
    for p in P:
        p["lines"] = [l.strip() for l in p["text"].split("\n")]
    return P


def body_structure(P):
    """Section starts, exercises (with set number) and per-page section of the main text."""
    sec, setno = None, collections.Counter()
    starts, exercises, ex_sets = {}, [], {}
    for p in P:
        if p["printed"] == "unknown" or not p["printed"].isdigit():
            continue
        pg = int(p["printed"])
        if pg < 2 or pg > 93:
            continue
        for l in p["lines"]:
            h = HEAD.match(l)
            if h and h.group(1) in dict((s, t) for s, t, _ in SECTIONS):
                sec = h.group(1)
                starts.setdefault(sec, pg)
            if l.startswith("EXERCISES"):
                setno[sec] += 1
                ex_sets.setdefault(sec, []).append({"set": setno[sec], "page": pg,
                                                    "label": l[len("EXERCISES"):].strip(" |—-")})
            m = EX.match(l)
            if m and setno[sec]:
                exercises.append({"section": sec, "set": setno[sec], "n": int(m.group(2)),
                                  "rating": (m.group(3) or "") + m.group(4),
                                  "level": int(m.group(4)),
                                  "recommended": bool(m.group(1)), "page": pg})
    return starts, exercises, ex_sets


def answers(P, exercises):
    """First page of each answer, by monotone matching of answer heads within each section."""
    nums = collections.defaultdict(set)
    for e in exercises:
        nums[e["section"]].add(e["n"])
    out, sec, last = {}, None, 0
    for p in P:
        if not p["printed"].isdigit() or not 94 <= int(p["printed"]) <= 126:
            continue
        pg = int(p["printed"])
        for l in p["lines"]:
            m = re.match(r"^SECTION (1\.[34](?:\.\d)?´)$", l)
            if m:
                sec, last = m.group(1), 0
                out.setdefault(sec, {})["_start"] = pg
                continue
            m = re.match(r"^(\d{1,2})\. ", l)
            if sec and m:
                k = int(m.group(1))
                if last < k <= last + 12 and k in nums[sec]:
                    out[sec][k] = pg
                    last = k
    return out


def bold_heads(B, P):
    """Bold runs, each placed on the printed page whose text has a line starting with it.
    (PS sheets and PDF pages do not align one to one: figure inserts are separate sheets.)"""
    heads, seen = [], set()
    for sheet in B:
        for r in sheet["bold"]:
            t = r["text"].strip()
            if t in seen:
                continue
            seen.add(t)
            pages = [p["printed"] for p in P[6:98]
                     if any(l.startswith(t.rstrip(".")) for l in p["lines"])] if len(t) >= 4 else []
            heads.append({"page": pages[0] if len(pages) == 1 else ("unknown" if not pages else "ambiguous: " + ",".join(pages)),
                          "font": r["font"], "size": r["size"], "text": t})
    return heads


def section_of_page(starts, pg):
    best = None
    for s, _, _ in SECTIONS:
        if s in starts and starts[s] <= pg:
            if best is None or starts[s] >= starts[best]:
                best = s
    return best


def errata_check(heads_tsv, P, exercises, ans):
    """Test err1f1 heads whose locator names an exercise, answer, step or program line."""
    bypage = {p["printed"]: p for p in P}
    rows = []
    for line in open(heads_tsv):
        f = line.rstrip("\n").split("\t")
        if f[1] != "err1f1.textxt" or f[0] == "id":
            continue
        key, page = f[3], f[8]
        if f[11] == "example":
            continue
        loc = re.sub(r"\{\\it\s*|\\/\}|\$", "", key)
        kind, n, verdict, detail = None, None, "not-checkable", ""
        for pat, k in ((r"exercise (\d+)", "exercise"), (r"answer (\d+)", "answer"),
                       (r"step ([A-Z]\d+)", "step"), (r"lines? (\d{3})(?:--\d{3})? of the program", "program-line")):
            m = re.search(pat, loc)
            if m:
                kind, n = k, m.group(1)
                break
        if kind and page.isdigit():
            pg = int(page)
            if kind == "exercise":
                hits = [e for e in exercises if e["n"] == int(n)]
                pages = sorted({e["page"] for e in hits})
                # the exercise may start on an earlier page and continue onto this one
                ok = any(e["page"] in (pg, pg - 1) for e in hits)
                verdict = "agree" if any(e["page"] == pg for e in hits) else ("agree-continued" if ok else "disagree")
                detail = "draft pages of exercise %s heads: %s" % (n, pages)
            elif kind == "answer":
                hits = [(s, a[int(n)]) for s, a in ans.items() if int(n) in a]
                ok = [h for h in hits if h[1] in (pg, pg - 1)]
                verdict = "agree" if any(h[1] == pg for h in hits) else ("agree-continued" if ok else "disagree")
                detail = "draft pages of answer %s heads: %s" % (n, sorted(hits))
            elif kind == "step":
                t = bypage.get(page, {}).get("lines", [])
                verdict = "agree" if any(l.startswith(n + ".") for l in t) else "disagree"
                detail = "step %s on draft p.%s" % (n, page)
            elif kind == "program-line":
                t = bypage.get(page, {}).get("lines", [])
                verdict = "agree" if any(l.startswith(n + " ") for l in t) else "disagree"
                detail = "program line %s on draft p.%s" % (n, page)
        rows.append([f[0], key, page, kind or "", n or "", verdict, detail])
    return rows


def toml_str(s):
    return json.dumps(s, ensure_ascii=False)


def main(pages, bold, heads_tsv, outdata, outunits):
    P = load_pages(pages)
    B = json.load(open(bold))
    starts, exercises, ex_sets = body_structure(P)
    ans = answers(P, exercises)
    heads = bold_heads(B, P)
    structure = {"source": SRC, "edition": EDITION, "section_starts": starts,
                 "exercise_sets": ex_sets, "exercises": exercises,
                 "answer_pages": {s: {str(k): v for k, v in a.items()} for s, a in ans.items()},
                 "bold_heads": [h for h in heads if not re.fullmatch(r"\d+ ?\.?", h["text"])
                                and not h["font"].startswith("cmssbx")]}
    json.dump(structure, open(outdata + "/v1f1-structure.json", "w"), ensure_ascii=False, indent=1)
    rows = errata_check(heads_tsv, P, exercises, ans)
    with open(outdata + "/errata-pagecheck.tsv", "w") as f:
        f.write("id\tprinted_key\tpage\tlocator\tnumber\tverdict\tdetail\n")
        for r in rows:
            f.write("\t".join(r) + "\n")
    c = collections.Counter(r[5] for r in rows)
    print("errata checks:", dict(c), file=sys.stderr)
    # exercise sidecars
    for s, _, _ in SECTIONS:
        ex = [e for e in exercises if e["section"] == s]
        if not ex:
            continue
        a = ans.get(s, {})
        with open("%s/%s.exercises.tsv" % (outunits, s), "w") as f:
            f.write("item\tn\tset\tpage\trating\tlevel\trecommended\tanswer_page\tstanding\tevidence\n")
            for e in ex:
                ap = a.get(e["n"], "unknown")
                f.write("v1f1:%s:ex-%d\t%d\t%d\t%d\t%s\t%d\t%s\t%s\tobserved\t%s p.%d%s\n" % (
                    s, e["n"], e["n"], e["set"], e["page"], e["rating"], e["level"],
                    str(e["recommended"]).lower(), ap, SRC, e["page"],
                    "; answer p.%s" % ap if ap != "unknown" else "; no answer head found"))
    print(json.dumps({s: len([e for e in exercises if e["section"] == s]) for s, _, _ in SECTIONS}),
          file=sys.stderr)
    print(json.dumps({s: len([k for k in a if k != "_start"]) for s, a in ans.items()}), file=sys.stderr)


if __name__ == "__main__":
    main(*sys.argv[1:6])
