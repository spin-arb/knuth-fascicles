#!/usr/bin/env python3
"""Checks (a)-(d) of ../LOG.md over data/locators.tsv. Usage (repository root): checks.py OUT_TSV"""
import csv, re, sys, tomllib

HERE = "research/inventory/printed-pf5-pf6-concept-locators"
DRAFT = {"v4f5:mpr": "pf5a:mpr", "v4f5:7.2.2": "pf5b:7.2.2", "v4f5:7.2.2.1": "pf5c:7.2.2.1",
         "v4f6:7.2.2.2": "pf6a:7.2.2.2", "v4b:mpr": "pf5a:mpr", "v4b:7.2.2": "pf5b:7.2.2",
         "v4b:7.2.2.1": "pf5c:7.2.2.1", "v4b:7.2.2.2": "pf6a:7.2.2.2", "v4f7:7.2.2.3": "pf7a:7.2.2.3"}
ERR = {"v4f5": ("sources/knuth/errata/err4f5.textxt", "4f5"), "v4f6": ("sources/knuth/errata/err4f6.textxt", "4f6"),
       "v4b": ("sources/knuth/errata/err4b.textxt", "4b"), "v4f7": ("sources/knuth/errata/err4f7.textxt", "4f7")}
DEL = re.compile(r"\b(delete|deleted|deletion|remove|removed|omit|omitted|strike)\b", re.I)


def unit(u):
    w, s = u.split(":", 1)
    return tomllib.load(open(f"inventory/units/{w}/{s}.toml", "rb"))


def item_index(u):
    return {it["id"]: it for k in ("algorithms", "theorems") for it in unit(u).get(k, [])}


def pages_of(s):
    out = set()
    for part in re.split(r"[,\s]+", s):
        m = re.match(r"(\d+)(?:-(\d+))?$", part)
        if m:
            a, b = int(m.group(1)), int(m.group(2) or m.group(1))
            out.update(range(a, b + 1))
    return out


def errata_keys(work):
    path, pre = ERR[work]
    lines = open(path, encoding="utf-8", errors="replace").read().split("\n")
    keys = []
    for i, l in enumerate(lines):
        m = re.match(rf"\\(?:amendpage|bugonpage)\s+{pre}\.(\d+)", l)
        if m:
            body = l
            j = i + 1
            while j < len(lines) and not re.match(r"\\(amendpage|bugonpage)", lines[j]) and j < i + 12:
                body += " " + lines[j]; j += 1
            keys.append((int(m.group(1)), f"{path.split('/')[-1]}:{i+1}", l.strip(), body))
    return keys


def index_heads(path, start_pat):
    txt = open(path, encoding="utf-8", errors="replace").read().split("\n")
    st = next(i for i, l in enumerate(txt) if re.search(start_pat, l))
    heads = []
    for i in range(st, len(txt)):
        l = txt[i]
        if i > st and re.match(r"\\(amendpage|bugonpage)", l):
            break
        m = re.match(r"^(.*?),\s*(.*?)\.\s*%", l)
        if not m:
            continue
        head = re.sub(r"\\[a-zA-Z]+\s*|[{}$~]|\\.", "", m.group(1)).strip().lower()
        pg = pages_of(re.sub(r"\\also.*", "", m.group(2)).replace("--", "-"))
        heads.append((head, pg, f"{path.split('/')[-1]}:{i+1}"))
    return heads


def main():
    out = sys.argv[1]
    rows = [r for r in csv.DictReader(open(f"{HERE}/data/locators.tsv"), delimiter="\t") if r["printed_locator"]]
    res = []
    # (a) item locators
    for r in rows:
        loc = r["printed_locator"]
        if loc.count(":") != 2:
            continue
        u = loc.rsplit(":", 1)[0]
        it = item_index(u)[loc]
        di = item_index_draft(DRAFT[u], r["draft_item"])
        letter = loc.rsplit("-", 1)[1]
        kind = {"alg": "algorithm", "thm": "theorem", "lemma": "lemma", "cor": "corollary"}[loc.rsplit(":", 1)[1].split("-")[0]]
        lab_ok = it["label"].lower().startswith(f"{kind} {letter.lower()}") and (letter.lower().rstrip("$") in r["label"].lower() or kind in r["label"].lower())
        c = tomllib.load(open(f"inventory/concepts/{r['concept']}.toml", "rb"))
        dr = DRAFT[u].split(":")[0]
        cp = {int(m.group(1)) for x in c.get("content", []) for m in [re.match(rf"{dr}:p(\d+)$", x.get("at", ""))] if m}
        dp = pages_of(di.get("page", "")) if di else set()
        page_ok = bool(dp) and any(abs(a - b) <= 1 for a in cp for b in dp)
        res.append({"check": "a", "concept": r["concept"], "locator": loc,
                    "verdict": "agree" if lab_ok and page_ok else ("label-only" if lab_ok else "disagree"),
                    "detail": f"printed label '{it['label']}' p.{it['page']}; concept label '{r['label']}'; draft item page {sorted(dp)} vs concept {dr} pages {sorted(cp)}"})
    # (b) fascicle vs hardcover consistency on the same draft page
    by = {}
    for r in rows:
        if r["printed_locator"].count(":") == 1:
            for pr in r["printed_pages"].split(","):
                if "->" in pr:
                    a, b = pr.split("->")
                    by.setdefault((r["concept"], r["draft_locator"]), {}).setdefault(int(a), {})[r["target"]] = int(b)
    diffs = {}
    for (c, dl), pgs in by.items():
        for dp, t in pgs.items():
            if "v4b" in t and len(t) == 2:
                f = next(k for k in t if k != "v4b")
                diffs.setdefault((dl.split(":")[0], t["v4b"] - t[f]), []).append(f"{c}@{dp}")
    for (dr, d), lst in sorted(diffs.items()):
        res.append({"check": "b", "concept": f"{len(lst)} carried pages", "locator": dr, "verdict": f"v4b - fascicle = {d}",
                    "detail": ", ".join(lst[:6]) + (" ..." if len(lst) > 6 else "")})
    # (c) errata keys on carried printed pages
    keys = {w: errata_keys(w) for w in ERR}
    for r in rows:
        pp = set()
        for x in r["printed_pages"].split(","):
            pp |= {int(x.split("->")[1])} if "->" in x else pages_of(x)
        hits = [k for k in keys[r["target"]] if k[0] in pp]
        dels = [k for k in hits if DEL.search(k[3])]
        res.append({"check": "c", "concept": r["concept"], "locator": r["printed_locator"],
                    "verdict": f"{len(hits)} keys, {len(dels)} deletion-worded",
                    "detail": "; ".join(f"{k[1]} {k[2][:70]}" for k in dels)})
    # (d) index amendments
    heads = index_heads("sources/knuth/errata/err4f5.textxt", r"amendpage 4f5\.361 and following") \
        + index_heads("sources/knuth/errata/err4f6.textxt", r"amendpage 4f6\.293 and following")
    for r in rows:
        if r["target"] not in ("v4f5", "v4f6"):
            continue
        c = tomllib.load(open(f"inventory/concepts/{r['concept']}.toml", "rb"))
        names = {c["label"].lower()} | {a.lower() for a in c.get("aliases", [])}
        src = "err4f5" if r["target"] == "v4f5" else "err4f6"
        pp = set()
        for x in r["printed_pages"].split(","):
            pp |= {int(x.split("->")[1])} if "->" in x else pages_of(x)
        for h, ip, where in heads:
            if h in names and where.startswith(src):
                hit = sorted(p for p in ip if any(abs(p - q) <= 1 for q in pp))
                res.append({"check": "d", "concept": r["concept"], "locator": r["printed_locator"],
                            "verdict": "agree" if hit else "no-common-page",
                            "detail": f"{where} '{h}' {sorted(ip)} vs carried {sorted(pp)}"})
    with open(out, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["check", "concept", "locator", "verdict", "detail"], delimiter="\t", lineterminator="\n")
        w.writeheader(); w.writerows(res)
    from collections import Counter
    print(Counter((x["check"], x["verdict"] if x["check"] != "c" else ("del" if not x["verdict"].endswith(" 0 deletion-worded") else "nodel")) for x in res))


def item_index_draft(u, di):
    if not di:
        return None
    for k in ("algorithms", "theorems"):
        for it in unit(u).get(k, []):
            if it["id"] == di:
                return it
    return None


if __name__ == "__main__":
    main()
