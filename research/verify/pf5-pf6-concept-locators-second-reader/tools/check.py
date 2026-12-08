"""Second reading of the 20 sampled pf5/pf6 -> v4f5/v4f6/v4b concept locators (rule frozen in ../README.md).

Usage: python3 -I check.py REPO TXTDIR OUTDIR
TXTDIR holds fasc5a.txt, fasc5b.txt, fasc5c.txt, fasc6a.txt: `pdftotext -layout` of the pinned
.ps.gz drafts rendered by ghostscript (digests checked separately against sources/registry.tsv).
Writes OUTDIR/results.tsv (one row per assertion), OUTDIR/verdicts.tsv (one row per sample row),
OUTDIR/folios.tsv (folio location per draft) and OUTDIR/control.tsv (term frequency on unlisted pages).
"""
import csv
import re
import sys
import tomllib
from pathlib import Path

repo, txtdir, out = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
LIG = {"ﬁ": "fi", "ﬂ": "fl", "ﬀ": "ff", "ﬃ": "ffi", "ﬄ": "ffl"}


def plain(s):
    for k, v in LIG.items():
        s = s.replace(k, v)
    return re.sub(r"[^A-Za-z]", "", s).lower()


def skel(s):
    """pf7a-reading skeleton: lowercase c and ff/fi/fl dropped (rendering faults), uppercase C kept."""
    for k, v in LIG.items():
        s = s.replace(k, v)
    s = re.sub(r"ff|fi|fl", "", s).replace("c", "")
    return re.sub(r"[^A-Za-z]", "", s).lower()


def has(pg, term):
    return plain(term) in pg[0] or skel(term) in pg[1]


FOLIO = re.compile(r"^\s*(\d+)\s|\s(\d+)\s*$")


def load(draft):
    chunks = (txtdir / f"fasc{draft[2:]}.txt").read_text().split("\f")
    idx = {}
    for i, ch in enumerate(chunks):
        lines = [l for l in ch.splitlines() if l.strip()]
        if lines:
            m = FOLIO.search(lines[0])
            if m:
                idx[i] = int(m.group(1) or m.group(2))
    for i in range(len(chunks)):
        if i not in idx and idx.get(i - 1) is not None and idx.get(i + 1) == idx[i - 1] + 2:
            idx[i] = idx[i - 1] + 1
    pages = {}
    for i, p in idx.items():
        pages.setdefault(p, (plain(chunks[i]), skel(chunks[i])))
    shifts = sorted({i - p for i, p in idx.items()})
    return pages, idx, shifts


drafts = {d: load(d) for d in ("pf5a", "pf5b", "pf5c", "pf6a")}

sample = list(csv.DictReader(open(repo / "research/inventory/printed-pf5-pf6-concept-locators/data/second-reader-sample.tsv"), delimiter="\t"))
terms = {r["concept"]: (r["kind"], r["terms"].split("|")) for r in csv.DictReader(open(Path(__file__).parent.parent / "data/terms.tsv"), delimiter="\t")}


def items_of(path):
    u = tomllib.load(open(repo / path, "rb"))
    out = {}
    for key, val in u.items():
        if isinstance(val, list):
            for it in val:
                if isinstance(it, dict) and "id" in it:
                    out[it["id"]] = it
    return out


draft_items = items_of("inventory/units/pf6a/7.2.2.2.toml")
printed_items = {**items_of("inventory/units/v4f6/7.2.2.2.toml")}

# errata keys with an explicit old text
keys = {}
for tgt, fn in (("v4f5", "err4f5"), ("v4f6", "err4f6"), ("v4b", "err4b")):
    err = (repo / f"sources/knuth/errata/{fn}.textxt").read_text()
    tag = fn[3:]
    ks = []
    for m in re.finditer(r"\\(bugonpage|improvepage|amendpage) " + re.escape(tag) + r"\.(\d+)([^\n]*)\n(.*?)\\endchange", err, re.S):
        line_no = err[: m.start()].count("\n") + 1
        for part in m.group(4).split("\\nl"):
            if "\\becomes" not in part:
                continue
            old = re.sub(r"^\s*lines? [^:]*:", "", part.split("\\becomes")[0].strip())
            txt = re.sub(r"\$[^$]*\$|\\[a-zA-Z@]+|[{}~`'\"]", " ", old)
            runs = re.findall(r"[A-Za-z][A-Za-z ,.;()-]*[A-Za-z]", txt)
            best = max(runs, key=len).strip() if runs else ""
            ks.append((int(m.group(2)), f"{fn}.textxt:{line_no}", m.group(3).strip(), best))
    keys[tgt] = ks

rows, verdicts, control = [], [], []
for s in sample:
    c, loc, dloc = s["concept"], s["printed_locator"], s["draft_locator"]
    draft, tgt = dloc.split(":")[0], loc.split(":")[0]
    pages = drafts[draft][0]
    kind, ts = terms[c]
    # C: record integrity
    rec = tomllib.load(open(repo / f"inventory/concepts/{c}.toml", "rb"))
    lists = [n for n in ("defined_in", "occurs_in") if loc in rec.get(n, [])]
    dl = [n for n in ("defined_in", "occurs_in") if dloc in rec.get(n, [])]
    c_ok = bool(lists) and lists == dl
    rows.append((c, loc, "C", "record", f"printed in {lists}; draft {dloc} in {dl}", "agree" if c_ok else "disagree"))
    # mapping and offset
    misses = []
    if kind == "item":
        pit = printed_items.get(loc)
        dit = draft_items.get(pit["draft_item"]) if pit else None
        dp = int(str(dit["page"]).split("-")[0]) if dit else None
        pp = int(str(pit["page"]).split("-")[0]) if pit else None
        listed = [int(x) for x in s["printed_pages"].split(",")]
        off = 0  # pf6a = v4f6 identity is what B tests
        mapping = [(dp, pp)]
        found = dp in pages and any(has(pages[dp], t) for t in ts)
        a_ok = found and pp == dp + off and pp in listed
        rows.append((c, loc, "A", f"draft p.{dp}", f"heading {ts} on draft p.{dp}: {found}; printed item p.{pp} in listed {listed}: {pp in listed}", "agree" if a_ok else "disagree"))
        offs = {off}
    else:
        mapping = [tuple(int(x) for x in m.split("->")) for m in s["printed_pages"].split(",")]
        offs = {p - d for d, p in mapping}
        carried = [d for d, _ in mapping if d in pages and any(has(pages[d], t) for t in ts)]
        misses = [d for d, _ in mapping if d not in carried]
        a_ok = bool(carried)
        for d, p in mapping:
            rows.append((c, loc, "A", f"draft p.{d} -> {tgt} p.{p}", f"terms {ts}", "carries" if d in carried else "miss"))
        # negative control: unlisted folio-located pages of this draft carrying a term
        others = [q for q in pages if q not in {d for d, _ in mapping}]
        hit = sum(any(has(pages[q], t) for t in ts) for q in others)
        control.append((c, draft, len(others), hit, f"{100 * hit / max(1, len(others)):.0f}%"))
    # B: local offset from the target's errata old texts
    b = [0, 0, 0]
    if len(offs) != 1:
        b_ok = False
        rows.append((c, loc, "B", "offset", f"offsets not constant: {sorted(offs)}", "disagree"))
    else:
        b_ok = True
        off = offs.pop()
        lo, hi = min(p for _, p in mapping) - 1, max(p for _, p in mapping) + 1
        for (Q, where, what, old) in keys[tgt]:
            if not (lo <= Q <= hi):
                continue
            if len(old) < 8 and len(old.split()) < 2:
                b[2] += 1
                rows.append((c, loc, "B", f"{where} {tgt}.{Q}", f"no usable old text ({what})", "uninformative"))
                continue
            q0 = Q - off
            on = [q for q in (q0 - 1, q0, q0 + 1) if q in pages and has(pages[q], old)]
            v = "agree" if q0 in on else ("contradict" if on else "uninformative")
            b[{"agree": 0, "contradict": 1, "uninformative": 2}[v]] += 1
            rows.append((c, loc, "B", f"{where} {tgt}.{Q} -> draft p.{q0}", f"old text '{old[:60]}' found on draft {on}", v))
    ok = a_ok and c_ok and b_ok and b[1] == 0
    note = "" if b[0] else "offset not locally tested"
    verdicts.append((c, loc, s["printed_pages"], "agrees" if ok else "disagrees", "pass" if a_ok else "fail",
                     "/".join(map(str, b)), "pass" if c_ok else "fail", ",".join(map(str, misses)), note))

out.mkdir(parents=True, exist_ok=True)


def write(name, header, data):
    with open(out / name, "w", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(header)
        w.writerows(data)


write("results.tsv", ["concept", "printed_locator", "test", "where", "detail", "result"], rows)
write("verdicts.tsv", ["concept", "printed_locator", "printed_pages", "verdict", "A_draft_reading", "B_agree/contradict/uninformative", "C_record", "page_level_misses", "note"], verdicts)
write("control.tsv", ["concept", "draft", "unlisted_pages", "pages_with_term", "share"], control)
write("folios.tsv", ["draft", "rendered_pages", "folios_located", "first", "last", "index_minus_folio"],
      [(d, None, len(p), min(p), max(p), ",".join(map(str, sh))) for d, (p, idx, sh) in drafts.items()])
for d, (p, idx, sh) in drafts.items():
    print(f"{d}: {len(p)} folios {min(p)}..{max(p)}; index-folio shifts {sh}")
print(f"agree {sum(v[3] == 'agrees' for v in verdicts)}/{len(verdicts)}")
