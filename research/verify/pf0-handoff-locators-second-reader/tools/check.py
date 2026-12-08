"""Second reading of the six pf0 -> v4f0/v4a concept locators of #189 (rule frozen in ../README.md).

Copied from research/verify/pf0-pf1-concept-locators-second-reader/tools/check.py; changes: the
sample path, the drafts (pf0a, pf0b) and the errata targets (v4a, v4f0) only.

Usage: python3 -I check.py REPO TXTDIR OUTDIR
TXTDIR holds fasc0a.txt and fasc0b.txt: `pdftotext -layout` of the pinned .ps.gz drafts rendered by
ghostscript pdfwrite (digests checked separately against sources/registry.tsv).
Writes OUTDIR/results.tsv, verdicts.tsv, folios.tsv and control.tsv.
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
    for k, v in LIG.items():
        s = s.replace(k, v)
    s = re.sub(r"ff|fi|fl", "", s).replace("c", "")
    return re.sub(r"[^A-Za-z]", "", s).lower()


def has(pg, term):
    return plain(term) in pg[0] or skel(term) in pg[1]


LEAD = re.compile(r"^\s*(\d+)\s")
TRAIL = re.compile(r"\s(\d+)\s*$")
SEC = {"pf0a": "7", "pf0b": "7.1.1", "pf0c": "7.1.2", "pf1a": "7.1.3", "pf1b": "7.1.4"}


def load(draft):
    chunks = (txtdir / f"fasc{draft[2:]}.txt").read_text().split("\f")
    idx = {}
    for i, ch in enumerate(chunks):
        lines = [l for l in ch.splitlines() if l.strip()]
        if not lines:
            continue
        tok = lines[0].split()
        sec = SEC[draft]
        if len(tok) > 1 and tok[0] == sec and tok[-1].isdigit():
            idx[i] = int(tok[-1])  # odd head: section ... folio
        elif len(tok) > 1 and tok[-1] == sec and tok[0].isdigit():
            idx[i] = int(tok[0])  # even head: folio ... section
        else:  # frozen rule (amendment 1 keeps it for heads without the section number)
            m = LEAD.search(lines[0]) if "COMBINATORIAL ALGORITHMS" in lines[0] else TRAIL.search(lines[0])
            if m:
                idx[i] = int(m.group(1))
    for i in range(len(chunks)):
        if i not in idx and idx.get(i - 1) is not None and idx.get(i + 1) == idx[i - 1] + 2:
            idx[i] = idx[i - 1] + 1
    pages = {}
    for i, p in idx.items():
        pages.setdefault(p, (plain(chunks[i]), skel(chunks[i])))
    shifts = sorted({i - p for i, p in idx.items()})
    return pages, idx, shifts, len(chunks)


drafts = {d: load(d) for d in ("pf0a", "pf0b")}
sample = list(csv.DictReader(open(repo / "research/inventory/printed-pf0-handoff-locators/data/second-reader-sample.tsv"), delimiter="\t"))
terms = {r["concept"]: (r["kind"], r["terms"].split("|")) for r in csv.DictReader(open(Path(__file__).parent.parent / "data/terms.tsv"), delimiter="\t")}


def items_of(path):
    u = tomllib.load(open(repo / path, "rb"))
    res = {}
    for val in u.values():
        if isinstance(val, list):
            for it in val:
                if isinstance(it, dict) and "id" in it:
                    res[it["id"]] = it
    return res


keys = {}
for tgt, fn in (("v4a", "err4a"), ("v4f0", "err4f0")):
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


def pnum(x):
    x = x.strip()
    if x == "unknown":
        return None, False
    return int(x.lstrip("~")), x.startswith("~")


rows, verdicts, control = [], [], []
for s in sample:
    c, loc, dloc = s["concept"], s["printed_locator"], s["draft_locator"]
    draft, tgt = dloc.split(":")[0], loc.split(":")[0]
    dsec = dloc.split(":")[1]
    pages = drafts[draft][0]
    kind, ts = terms[c]
    rec = tomllib.load(open(repo / f"inventory/concepts/{c}.toml", "rb"))
    lists = [n for n in ("defined_in", "occurs_in") if loc in rec.get(n, [])]
    dl = [n for n in ("defined_in", "occurs_in") if dloc in rec.get(n, [])]
    c_ok = bool(lists) and lists == dl
    rows.append((c, loc, "C", "record", f"printed in {lists}; draft {dloc} in {dl}", "agree" if c_ok else "disagree"))
    misses = []
    if kind == "item":
        sec = loc.split(":")[1]
        pit = items_of(f"inventory/units/{tgt}/{sec}.toml").get(loc)
        dref = pit.get("draft_item") or pit.get("draft") if pit else None
        dit = items_of(f"inventory/units/{draft}/{dsec}.toml").get(dref) if dref else None
        dp = int(str(dit["page"]).split("-")[0]) if dit else None
        pp = int(str(pit["page"]).split("-")[0]) if pit else None
        listed = int(s["printed_pages"])
        found = dp in pages and any(has(pages[dp], t) for t in ts)
        a_ok = found and pp == listed
        rows.append((c, loc, "A", f"draft item {dref} p.{dp}", f"heading {ts} on draft p.{dp}: {found}; printed item p.{pp} = listed {listed}: {pp == listed}", "agree" if a_ok else "disagree"))
        mapping = [(dp, pp, False)]
    else:
        ds = [int(x) for x in s["draft_pages"].split(",")]
        ps = [pnum(x) for x in s["printed_pages"].split(",")]
        mapping = [(d, p, approx) for d, (p, approx) in zip(ds, ps)]
        carried = [d for d in ds if d in pages and any(has(pages[d], t) for t in ts)]
        misses = [d for d in ds if d not in carried]
        a_ok = bool(carried)
        for d, p, approx in mapping:
            rows.append((c, loc, "A", f"draft p.{d} -> {tgt} p.{'~' if approx else ''}{p if p is not None else 'unknown'}", f"terms {ts}", "carries" if d in carried else "miss"))
        others = [q for q in pages if q not in set(ds)]
        hit = sum(any(has(pages[q], t) for t in ts) for q in others)
        control.append((c, draft, len(others), hit, f"{100 * hit / max(1, len(others)):.0f}%"))
    b = [0, 0, 0]
    seen = set()
    for d, P, approx in mapping:
        if P is None:
            rows.append((c, loc, "B", f"draft p.{d}", "printed page unknown: no offset claimed, not tested", "untested"))
            continue
        o = P - d
        for (Q, where, what, old) in keys[tgt]:
            if not (P - 1 <= Q <= P + 1) or (where, o) in seen:
                continue
            seen.add((where, o))
            tagp = f"{tgt}.{Q}" + (" (approx. page)" if approx else "")
            if len(old) < 8 and len(old.split()) < 2:
                b[2] += 1
                rows.append((c, loc, "B", f"{where} {tagp}", f"no usable old text ({what})", "uninformative"))
                continue
            q0 = Q - o
            on = [q for q in (q0 - 1, q0, q0 + 1) if q in pages and has(pages[q], old)]
            v = "agree" if q0 in on else ("contradict" if on else "uninformative")
            b[{"agree": 0, "contradict": 1, "uninformative": 2}[v]] += 1
            rows.append((c, loc, "B", f"{where} {tagp} -> draft p.{q0} (offset {o:+d})", f"old text '{old[:60]}' found on draft {on}", v))
    ok = a_ok and c_ok and b[1] == 0
    note = "" if b[0] else "offset not locally tested"
    verdicts.append((c, loc, s["draft_pages"], s["printed_pages"], "agrees" if ok else "disagrees", "pass" if a_ok else "fail",
                     "/".join(map(str, b)), "pass" if c_ok else "fail", ",".join(map(str, misses)), note))

out.mkdir(parents=True, exist_ok=True)


def write(name, header, data):
    with open(out / name, "w", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(header)
        w.writerows(data)


write("results.tsv", ["concept", "printed_locator", "test", "where", "detail", "result"], rows)
write("verdicts.tsv", ["concept", "printed_locator", "draft_pages", "printed_pages", "verdict", "A_draft_reading", "B_agree/contradict/uninformative", "C_record", "page_level_misses", "note"], verdicts)
write("control.tsv", ["concept", "draft", "unlisted_pages", "pages_with_term", "share"], control)
write("folios.tsv", ["draft", "rendered_pages", "folios_located", "first", "last", "index_minus_folio"],
      [(d, n, len(p), min(p), max(p), ",".join(map(str, sh))) for d, (p, idx, sh, n) in drafts.items()])
for d, (p, idx, sh, n) in drafts.items():
    print(f"{d}: {n} chunks, {len(p)} folios {min(p)}..{max(p)}; index-folio shifts {sh}")
print(f"agree {sum(v[4] == 'agrees' for v in verdicts)}/{len(verdicts)}")

# Supplementary (declared after the frozen B found few local keys; does not enter any verdict):
# for each distinct (draft, target, offset) in the sample, every errata key of the target with
# Q within 10 printed pages of a sampled page at that offset, searched as in B.
groups = {}
for s in sample:
    draft, tgt = s["draft_locator"].split(":")[0], s["printed_locator"].split(":")[0]
    if terms[s["concept"]][0] == "item":
        sec = s["printed_locator"].split(":")[1]
        pit = items_of(f"inventory/units/{tgt}/{sec}.toml")[s["printed_locator"]]
        dref = pit.get("draft_item") or pit.get("draft")
        dit = items_of(f"inventory/units/{draft}/{s['draft_locator'].split(':')[1]}.toml")[dref]
        prs = [(int(str(dit["page"]).split("-")[0]), int(str(pit["page"]).split("-")[0]))]
    else:
        prs = [(int(d), pnum(p)[0]) for d, p in zip(s["draft_pages"].split(","), s["printed_pages"].split(",")) if pnum(p)[0] is not None]
    for d, p in prs:
        groups.setdefault((draft, tgt, p - d), set()).add(p)
sup = []
for (draft, tgt, o), ps in sorted(groups.items()):
    pages = drafts[draft][0]
    cnt = [0, 0, 0]
    for (Q, where, what, old) in keys[tgt]:
        if not any(abs(Q - p) <= 10 for p in ps):
            continue
        if len(old) < 8 and len(old.split()) < 2:
            cnt[2] += 1
            continue
        q0 = Q - o
        on = [q for q in (q0 - 1, q0, q0 + 1) if q in pages and has(pages[q], old)]
        v = "agree" if q0 in on else ("contradict" if on else "uninformative")
        cnt[{"agree": 0, "contradict": 1, "uninformative": 2}[v]] += 1
        sup.append((draft, tgt, f"{o:+d}", where, f"{tgt}.{Q} -> draft p.{q0}", old[:60], ",".join(map(str, on)), v))
    print(f"supplementary {draft}->{tgt} offset {o:+d} (sampled pages {sorted(ps)}): agree/contradict/uninformative {cnt}")
write("offsets.tsv", ["draft", "target", "offset", "errata_row", "key", "old_text", "found_on_draft", "result"], sup)
