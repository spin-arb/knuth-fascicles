#!/usr/bin/env python3
"""Draw the seeded accuracy sample: 20 content items located on pf6a pp.1-26 by this investigation.
Usage (repository root): python3 -I research/inventory/pf6a-sat-applications/tools/sample.py [SEED]"""
import glob, random, sys, tomllib
items = []
for f in sorted(glob.glob("inventory/concepts/*.toml")):
    d = tomllib.load(open(f, "rb"))
    for i, c in enumerate(d.get("content", [])):
        at = c.get("at", "")
        if at.startswith("pf6a:p") and at[6:].isdigit() and int(at[6:]) <= 26:
            items.append((d["id"], i, at, c["kind"], c["text"]))
rnd = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 20261208)
for r in sorted(rnd.sample(items, 20), key=lambda x: (int(x[2][6:]), x[0])):
    print("\t".join(map(str, r)))
print("population", len(items), file=sys.stderr)
