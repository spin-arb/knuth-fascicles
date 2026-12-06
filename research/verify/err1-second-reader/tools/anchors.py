"""Check unit pages against Appendix C anchors (frozen rule point 2).

Sections are ordered numerically; Volume 1 pages run monotonically through sections, so a row placed
in section S on page p contradicts the anchors if some earlier section has an anchor page > p or a
later section has an anchor page < p. Text anchors are pages <= 464, answer anchors pages >= 465
(the answers zone starts at 465); the zone follows the row's page. An answers-zone row is tested on
the answer anchors of the section its item names (`:ans-`) or, failing that, its unit section.
"""
import csv, sys
sys.path.insert(0, "research/verify/err1-second-reader/tools")
from sample import rows

def key(s):
    return tuple(int(x) for x in s.split("."))

def anchors():
    a = {}
    with open("research/inventory/initial-research-surface/data/appc-index.tsv", newline="") as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            if r["work"] != "v1":
                continue
            for part in r["pages"].split(","):
                lo, _, hi = part.partition("-")
                for p in (int(lo), int(hi or lo)):
                    a.setdefault(r["section"], []).append(p)
    return a

def check(sec, p, zone, A):
    pages = {s: [q for q in v if (q >= 465) == (zone == "ans")] for s, v in A.items()}
    before = [q for s, v in pages.items() if key(s) < key(sec) for q in v]
    after = [q for s, v in pages.items() if key(s) > key(sec) for q in v]
    lo, hi = (max(before) if before else 0), (min(after) if after else 10**6)
    return lo <= p <= hi, lo, hi

if __name__ == "__main__":
    A = anchors()
    ids = set(sys.argv[1:])
    for r in rows():
        n = r["id"].split(":")[1]
        if ids and n not in ids:
            continue
        unit, item, p = r["unit"], r["item"], int(r["page"]) if r["page"].isdigit() else None
        if p is None:
            print(n, "nopage", unit, item); continue
        zone = "ans" if p >= 465 else "text"
        if ":ans-" in item:
            sec = item.split(":")[1]
        elif unit.startswith("v1:") and unit[3:4].isdigit():
            sec = unit[3:]
        else:
            print(n, "skip", unit, item, r["standing"]); continue
        ok, lo, hi = check(sec, p, zone, A)
        print(n, "ok" if ok else "CONTRADICTS", f"p{p}", sec, zone, f"[{lo},{hi}]", r["standing"])
