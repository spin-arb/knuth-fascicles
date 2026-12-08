"""Negative control for test A (not part of the verdicts): how often do a row's frozen terms occur on
pages of 7.2.2.3's text (1-112) that the row does NOT list? A term found almost everywhere would make
test A vacuous for that row. Usage: python3 -I control.py REPO FASC7A_TXT OUT_TSV"""
import csv, importlib.util, sys
from pathlib import Path
here = Path(__file__).parent
sys.argv = [sys.argv[0], sys.argv[1], sys.argv[2], "/tmp/_ctl_unused"] + sys.argv[3:]
out = Path(sys.argv[4])
spec = importlib.util.spec_from_file_location("check", here / "check.py"); ck = importlib.util.module_from_spec(spec); spec.loader.exec_module(ck)
rows = []
for s in ck.sample:
    kind, ts = ck.terms[s["concept"]]
    listed = {int(p) for p in s["printed_pages"].split(",")}
    other = [p for p in range(1, 113) if p not in listed and p in ck.pages]
    hit = [p for p in other if any(ck.has(ck.pages[p], t) for t in ts)]
    rows.append((s["concept"], kind, len(other), len(hit), f"{len(hit)/len(other):.2f}"))
with open(out, "w", newline="") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow(["concept", "kind", "unlisted_text_pages", "unlisted_pages_with_term", "fraction"])
    w.writerows(rows)
for r in rows: print(*r, sep="\t")
