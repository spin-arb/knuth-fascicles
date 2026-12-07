"""List concept records at a git rev with no OEIS facet whose content quotes >=5 comma-separated integers."""
import re, subprocess, sys, tomllib
rev = sys.argv[1]
files = subprocess.run(["git", "ls-tree", "--name-only", f"{rev}:inventory/concepts/"], capture_output=True, text=True, check=True).stdout.split()
run = re.compile(r"(?<![\w.])-?\d[\d,]*?(?:\s*,\s*-?\d+){4,}")
num = re.compile(r"-?\d+")
# integers separated by ", " -- digits grouped with commas (12,345) are ambiguous; require ", " or "," followed by space-free digits handled below
run = re.compile(r"(?<![\w.^/])(-?\d+)((?:\s*,\s*-?\d+){4,})")
for f in sorted(files):
    if not f.endswith(".toml"): continue
    d = tomllib.loads(subprocess.run(["git", "show", f"{rev}:inventory/concepts/{f}"], capture_output=True, text=True, check=True).stdout)
    if any(x.get("scheme") == "oeis" for x in d.get("facets", [])): continue
    for i, c in enumerate(d.get("content", [])):
        for m in run.finditer(c["text"]):
            terms = num.findall(m.group(0))
            print(f"{d['id']}\t{i}\t{c.get('at','')}\t{','.join(terms)}\t{c['text'][max(0,m.start()-90):m.end()+60]!r}")
