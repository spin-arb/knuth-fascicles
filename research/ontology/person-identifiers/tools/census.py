"""Census of prefixed (non-concept) relation targets in inventory/concepts/. Read-only."""
import collections, glob, os, sys, tomllib
root = sys.argv[1] if len(sys.argv) > 1 else "."
ids = {os.path.basename(f)[:-5] for f in glob.glob(f"{root}/inventory/concepts/*.toml")}
rows = []
for f in sorted(glob.glob(f"{root}/inventory/concepts/*.toml")):
    d = tomllib.load(open(f, "rb"))
    for r in d.get("relations", []):
        t = r["to"]
        if ":" in t and t not in ids:
            rows.append((t, d["id"], r["rel"], r["standing"], r.get("evidence", "")))
print("target\tconcept\trel\tstanding\tevidence")
for r in rows:
    print("\t".join(x.replace("\t", " ") for x in r))
c = collections.Counter(t.split(":")[0] for t, *_ in rows)
print(f"# {len(rows)} prefixed targets; schemes {dict(c)}; distinct persons "
      f"{len({t for t, *_ in rows if t.startswith('person:')})}", file=sys.stderr)
