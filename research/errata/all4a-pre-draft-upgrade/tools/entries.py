#!/usr/bin/env python3
"""Split the rendered all4a-pre list into entries and pair each provisional inventory row with its
rendered entry by page and date (scratch reading aid; its output is not committed).

usage: python3 -I entries.py INVENTORY_DIR RENDERED_TXT OUT_JSON
"""
import csv, glob, json, re, sys

MON = {"Jan": 1, "Feb": 2, "Mar": 3, "Apr": 4, "May": 5, "Jun": 6, "Jul": 7, "Aug": 8,
       "Sep": 9, "Oct": 10, "Nov": 11, "De": 12, "Dec": 12}
HEAD = re.compile(r"^\s?x?\s*Page\s+(\S+)\s+(.*?)\s{2,}(\d{1,2})?\s*([A-Za-z][A-Za-z ]*?)?\s+(\d{4})\s*$")
lines = open(sys.argv[2], encoding="utf-8", errors="replace").read().split("\n")
ents, cur = [], None
for l in lines:
    m = HEAD.match(l.replace("\x01", ""))
    if m:
        cur = {"page": m.group(1).rstrip(","), "loc": m.group(2), "day": m.group(3),
               "mon": m.group(4), "year": m.group(5), "head": l.strip(), "body": []}
        ents.append(cur)
    elif cur is not None and "CHANGES TO VOLUME 4A" not in l:
        cur["body"].append(l)
rows = []
for p in sorted(glob.glob(sys.argv[1].rstrip("/") + "/*.tsv")):
    with open(p) as f:
        rows += [r for r in csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE)
                 if r["standing"] == "provisional"]
out, miss = [], []
for r in rows:
    y, mo, d = (r["date"].split("-") + ["", "", ""])[:3] if r["date"] != "unknown" else ("", "", "")
    c = [e for e in ents if e["page"] == r["page"] and (not y or e["year"] == y)
         and (not d or (e["day"] and int(e["day"]) == int(d)))]
    if not c:  # heads whose date the layout splits oddly: fall back to page and location
        nl = lambda t: re.sub(r"[cfil]", "", re.sub(r"[^a-z0-9]", "", t.lower()))
        c = [e for e in ents if e["page"] == r["page"] and nl(e["loc"]) == nl(r["location"])]
    if len(c) > 1:
        nl = lambda t: re.sub(r"[cfil]", "", re.sub(r"[^a-z0-9]", "", t.lower()))
        c = [e for e in c if nl(e["loc"]) == nl(r["location"])] or c
    if len(c) > 1:  # the bug mark renders as a leading x
        c = [e for e in c if e["head"].startswith("x") == (r["kind"] == "bug")] or c
    if len(c) != 1:
        miss.append((r["id"], r["printed_key"], len(c)))
        continue
    e = c[0]
    out.append({"id": r["id"], "key": r["printed_key"], "unit": r["unit"], "item": r["item"],
                "head": e["head"], "body": "\n".join(e["body"]).strip()})
json.dump(out, open(sys.argv[3], "w"), indent=1)
print("paired", len(out), "unpaired", len(miss))
for m in miss:
    print(*m)
