"""Give Volume 1-3 unit records their title, parent and printed span from the contents scans.

Reads research/errata/v1-v3-contents-units/data/contents-v<n>.tsv. For each listed entry: an
existing record gets `title`, `parent` and `pages` only where they are "unknown", plus the scan in
`evidence` and one appended sentence in `notes`; a missing record is created. A span runs from the
entry's start page to the start page of the next entry that is not inside it; when that next entry
is a section (not a chapter, the Answers, an appendix or the index, which begin on a new page) the
end page is shared with it. Usage from the repository root: python3 -I <this file>
"""
import csv, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
DATA = ROOT / "research/errata/v1-v3-contents-units/data"
HARD = {"answers", "app-a", "app-b", "app-c", "index"}
EDITION = {"v1": "v1 3rd ed. (1997)", "v2": "v2 3rd ed. (1997)", "v3": "v3 2nd ed. (1998)"}
NOTE = ("Title, parent and printed span from the Volume {n} contents pages (scan pinned as "
        "{vol}-contents-scan, research/errata/v1-v3-contents-units); a span that ends on the start "
        "page of the next section shares that page with it. Items not listed by this source stay unknown.")


def hard(u):
    return u in HARD or "." not in u


def is_inside(a, b):  # a inside b
    return a.startswith(b + ".")


def spans(ents):
    out = {}
    for i, (u, s, t) in enumerate(ents):
        end = None
        for v, s2, _ in ents[i + 1:]:
            if is_inside(v, u) and not hard(v):
                continue
            end = s2 if not hard(v) else s2 - 1
            break
        out[u] = f"{s}-{end}" if end is not None else "unknown"
    return out


def parent(vol, u, units):
    if u in HARD or "." not in u:
        return vol
    p = u.rsplit(".", 1)[0]
    return f"{vol}:{p}" if p in units else vol


def toml_str(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


created, updated = [], []
for vol, n in (("v1", 1), ("v2", 2), ("v3", 3)):
    rows = list(csv.DictReader(open(DATA / f"contents-{vol}.tsv", newline=""), delimiter="\t"))
    ents = [(r["unit"], int(r["start"]), r["title"]) for r in rows]
    sp = spans(ents)
    units = {u for u, _, _ in ents}
    for u, s, t in ents:
        title = re.sub(r" \(chapter\)$", "", t)
        path = ROOT / f"inventory/units/{vol}/{u}.toml"
        par = parent(vol, u, units)
        ev = f"sources/registry.tsv:{vol}-contents-scan"
        note = NOTE.format(n=n, vol=vol)
        if sp[u] == "unknown":
            note += f" It starts on p.{s}; its last page is not given."
        if path.exists():
            text = path.read_text(encoding="utf-8")
            if ev in text:
                continue
            text = re.sub(r'^title = "unknown".*$', f"title = {toml_str(title)}", text, count=1, flags=re.M)
            text = re.sub(r'^parent = "unknown".*$', f"parent = {toml_str(par)}", text, count=1, flags=re.M)
            text = re.sub(r'^pages = "unknown".*$', f"pages = {toml_str(sp[u])}", text, count=1, flags=re.M)
            text = re.sub(r'^(evidence = \[.*)\]\s*$', lambda m: m.group(1).rstrip() + f", {toml_str(ev)}]", text, count=1, flags=re.M)
            text = re.sub(r'"""\s*$', " Update 8 December 2026: " + note + '"""\n', text.rstrip() + "\n", count=1)
            path.write_text(text, encoding="utf-8")
            updated.append(f"{vol}:{u}")
        else:
            path.write_text(f'''id = "{vol}:{u}"
work = "{vol}"
section = "{u}"
title = {toml_str(title)}
parent = "{par}"
pages = "{sp[u]}"
editions = ["{EDITION[vol]}, pagination as in the scanned contents"]
incorporated_into = ""
algorithms = []
programs = []
theorems = []
exercises = {{ count = "unknown", ranges = [] }}
defines = []
uses = []
cross_refs = []
standing = "observed"
evidence = ["{ev}"]
notes = """{note}"""
''', encoding="utf-8")
            created.append(f"{vol}:{u}")
print("created", len(created), "updated", len(updated))
print("created:", " ".join(created))
