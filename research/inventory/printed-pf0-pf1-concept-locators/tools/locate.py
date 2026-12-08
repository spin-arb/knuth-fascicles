#!/usr/bin/env python3
"""Locate pf0a/pf0b/pf0c/pf1a/pf1b concept records in printed Fascicles 0 and 1 and Volume 4A.

Frozen rule in ../LOG.md. Item rule (printed item whose draft_item/draft is the record's draft item),
page rule (draft content pages inside the draft unit's span -> the printed section, provisional), no
carry (unknown); an observed integrated errata row naming the record at the printed unit raises the
locator to observed. Standard library only.
Usage: python3 -I locate.py REPO_ROOT CONCEPT_LIST OUT_TSV [--apply]
"""
import csv, glob, os, random, re, sys, tomllib

DRAFTS = {"pf0a": "7", "pf0b": "7.1.1", "pf0c": "7.1.2", "pf1a": "7.1.3", "pf1b": "7.1.4"}
FASC = {"pf0a": "v4f0", "pf0b": "v4f0", "pf0c": "v4f0", "pf1a": "v4f1", "pf1b": "v4f1"}
PFX = {"algorithm": "alg", "theorem": "thm", "lemma": "lemma", "corollary": "cor"}
ERRATA = ["err4f0.textxt", "err4f1.textxt", "err4a.textxt", "all4a-pre.ps.gz"]
INV = "research/inventory/printed-pf0-pf1-concept-locators"
NOTE = ("# printed v4f0/v4f1/v4a locators added 2026-12-08 from the printed units' draft-item alignment or the "
        "draft-to-print page alignments, not a reading of the printed text; standing and basis per locator: "
        f"{INV}/data/locators.tsv\n")


def load(p):
    with open(p, "rb") as f:
        return tomllib.load(f)


def tsv(p):
    with open(p, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def span(s):
    nums = [int(x) for x in re.findall(r"\d+", str(s or ""))]
    return (min(nums), max(nums)) if nums else None


def main():
    root, lst, out = sys.argv[1:4]
    apply = "--apply" in sys.argv
    R = lambda *a: os.path.join(root, *a)
    # printed units and their items keyed by draft item
    units, items = {}, {}
    for d, s in DRAFTS.items():
        for w in (FASC[d], "v4a"):
            u = load(R("inventory/units", w, s + ".toml"))
            units[u["id"]] = u
            for k, v in u.items():
                if isinstance(v, list):
                    for it in v:
                        if isinstance(it, dict) and it.get("id", "").startswith(u["id"] + ":"):
                            di = it.get("draft_item") or it.get("draft")
                            if di and di.count(":") == 2:
                                items[(u["id"], di)] = it
    # draft spans
    dspan = {}
    for d, s in DRAFTS.items():
        u = load(R("inventory/units", d, s + ".toml"))
        sp = [span(u.get(k)) for k in ("pages", "exercise_pages", "answer_pages")]
        sp = [x for x in sp if x]
        dspan[d] = (min(a for a, _ in sp), max(b for _, b in sp))
    # page alignments
    segs = tsv(R("research/inventory/v4a-printed-units/data/segments.tsv"))
    s7 = {int(r["printed_page"]): r for r in tsv(R("research/inventory/v4a-printed-units/data/section7-pages.tsv"))}
    zones = []
    for f, w in (("v4f0-published-unit-records", "v4f0"), ("v4f1-printed-units", "v4f1")):
        for r in tsv(R("research/inventory", f, "data/page-zones.tsv")):
            dr = r["draft"].split()[0]
            sp = span(r["draft_pages"])
            off = re.match(r"(\d+)(?:-(\d+))?", r["offset_print_minus_draft"])
            if dr in DRAFTS and sp and off:
                zones.append((w, dr, sp, int(off.group(1)), bool(off.group(2)), r["zone"]))

    def v4a_page(d, n):
        if d == "pf0a":
            r = s7.get(n)
            return (str(n), "section7-pages.tsv p.%d observed" % n) if r and r["standing"] == "observed" and r["first_line_draft_folio"] == str(n) else ("unknown", "")
        for r in segs:
            if r["draft"] == d and int(r["dlo"]) <= n <= int(r["dhi"]):
                o = r["olo"] if r["olo"] == r["ohi"] else None
                return ((str(n + int(o)) if o else "unknown"), "segment %s (offset %s, %s)" % (r["id"], r["olo"], r["standing"]))
        return "unknown", ""

    def fasc_page(w, d, n):
        for zw, zd, (a, b), off, amb, z in zones:
            if zw == w and zd == d and a <= n <= b:
                return ("~%d" % (n + off) if amb else str(n + off)), "%s zone %s offset %d (provisional)" % (w, z, off)
        return "unknown", ""

    # errata rows naming concepts
    er = {}
    for e in ERRATA:
        for p in sorted(glob.glob(R("inventory/errata", e, "*.tsv"))):
            for r in tsv(p):
                for c in filter(None, (x.strip() for x in r["concepts"].split(","))):
                    er.setdefault(c, []).append(r)

    rows, checks = [], []
    for c in [l.strip() for l in open(lst) if l.strip()]:
        p = R("inventory/concepts", c + ".toml")
        d = load(p)
        lists = {k: list(d.get(k, [])) for k in ("defined_in", "occurs_in")}
        orig = {k: list(v) for k, v in lists.items()}
        pages = {}
        for x in d.get("content", []):
            m = re.match(r"(pf[01][abc]):p(\d+)", x.get("at", ""))
            if m:
                pages.setdefault(m.group(1), set()).add(int(m.group(2)))
        idm = re.match(r"(algorithm|theorem|lemma|corollary)-(7(?:-1-[1-4])?)([a-z])(-prime|-plus|-minus)?$", c)
        targets = {}  # printed unit -> (list, draft locator) ; defined_in wins
        for k in ("defined_in", "occurs_in"):
            for L in orig[k]:
                dr = L.split(":")[0]
                if dr not in DRAFTS:
                    continue
                for w in (FASC[dr], "v4a"):
                    uid = f"{w}:{DRAFTS[dr]}"
                    if uid not in targets or (k == "defined_in" and targets[uid][0] != "defined_in"):
                        targets[uid] = (k, L)
        for uid, (k, L) in targets.items():
            dr = L.split(":")[0]
            sec = DRAFTS[dr]
            w = uid.split(":")[0]
            di = L if L.count(":") == 2 else None
            if not di and idm and idm.group(2).replace("-", ".") == sec:
                di = f"{dr}:{sec}:{PFX[idm.group(1)]}-{idm.group(3).upper()}{idm.group(4) or ''}"
            lo, hi = dspan[dr]
            carried = sorted(n for n in pages.get(dr, ()) if lo <= n <= hi)
            loc = std = None
            ppages, bases = [], []
            if di and (uid, di) in items:
                it = items[(uid, di)]
                loc, std = it["id"], it.get("standing", "provisional")
                basis = f"printed item {it['id']} ('{it.get('label','')}', p.{it.get('page','?')}) has draft item {di} ({it.get('evidence','')[:160]})"
                ppages = [str(it.get("page", "unknown"))]
            elif carried:
                loc, std = uid, "provisional"
                for n in carried:
                    pg, b = v4a_page(dr, n) if w == "v4a" else fasc_page(w, dr, n)
                    ppages.append(pg)
                    if b:
                        bases.append(b)
                basis = (f"content at {dr} pp.{','.join(map(str, carried))} inside the draft unit's span {lo}-{hi}; {uid} is the printed "
                         f"counterpart of {dr}:{sec}; pages by " + ("; ".join(sorted(set(bases))) or "no page alignment (section only)"))
            else:
                std = "unknown"
                basis = (f"no aligned printed item{' for '+di if di else ''} in {uid} and no {dr} content page in {lo}-{hi} "
                         f"(the record cites {dr}:{sec} without a page)")
            # errata evidence
            ers = [r for r in er.get(c, []) if r["unit"] == uid or (loc and r["item"] == loc)]
            if loc and any(r["standing"] == "observed" for r in ers):
                std = "observed"
                basis += "; errata naming the record at this unit: " + ", ".join(f"{r['id']} (p.{r['page']}, {r['standing']})" for r in ers)
            elif ers:
                basis += "; errata naming the record here: " + ", ".join(r["id"] for r in ers)
            have = [x for kk in lists for x in lists[kk] if x == uid or x.startswith(uid + ":")]
            if not loc:
                action = "none"
            elif loc in have:
                action = "present"
            elif have and uid in have and loc != uid:
                kk = "defined_in" if uid in lists["defined_in"] else "occurs_in"
                lists[kk][lists[kk].index(uid)] = loc
                action, k = "upgraded", kk
            elif have:
                action = "present-other"
            else:
                lists[k].append(loc)
                action = "added"
            rows.append({"concept": c, "label": d["label"], "list": k, "draft_locator": L, "printed_unit": uid,
                         "printed_locator": loc or "", "action": action, "standing": std,
                         "draft_pages": ",".join(map(str, carried)), "printed_pages": ",".join(ppages),
                         "survives_in_print": "yes" if loc else "unknown", "basis": basis})
        if apply and lists != orig:
            txt = open(p, encoding="utf-8").read()
            for k in lists:
                if lists[k] != orig[k]:
                    m = re.compile(rf"^{k} = \[.*\]$", re.M).search(txt)
                    txt = txt[:m.start()] + f"{k} = [" + ", ".join(f'"{x}"' for x in lists[k]) + "]" + txt[m.end():]
            if not txt.endswith("\n"):
                txt += "\n"
            txt += NOTE
            open(p, "w", encoding="utf-8").write(txt)
    with open(out, "w", encoding="utf-8", newline="") as f:
        wr = csv.DictWriter(f, fieldnames=list(rows[0]), delimiter="\t", lineterminator="\n")
        wr.writeheader()
        wr.writerows(rows)
    from collections import Counter
    print(len(rows), "rows over", len({r["concept"] for r in rows}), "records")
    print(Counter((r["printed_unit"].split(":")[0], r["action"], "item" if r["printed_locator"].count(":") == 2 else "sec", r["standing"]) for r in rows))
    loc = {r["concept"] for r in rows if r["printed_locator"]}
    print("records with no printed locator from this rule:", sorted({r["concept"] for r in rows} - loc))


if __name__ == "__main__":
    main()
