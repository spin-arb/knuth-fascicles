"""Compare every err1/err2/err3 row's unit with the contents spans (reading aid and test T1)."""
import csv, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from spans import locate

ROOT = Path(__file__).resolve().parents[4]
for vol, src in (("v1", "err1"), ("v2", "err2"), ("v3", "err3")):
    for p in sorted((ROOT / f"inventory/errata/{src}.textxt").glob("*.tsv")):
        for r in csv.DictReader(open(p, newline=""), delimiter="\t"):
            if not r["page"].isdigit():
                print(vol, r["id"], r["page"], "roman", r["unit"], r["standing"], sep="\t")
                continue
            loc = locate(vol, int(r["page"]))
            cand = [f"{vol}:{u}" for u in loc[1:] if u]
            agree = r["unit"] in cand
            print(vol, r["id"], r["page"], loc[0], ",".join(cand), r["unit"], r["standing"], "agree" if agree else "DIFF", r["item"], sep="\t")
