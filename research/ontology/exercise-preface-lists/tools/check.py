"""Check the migrated tables against the documented vocabulary and the preface curation.

usage: python3 -I check.py REPO DATA_DIR   (exit 1 on any problem)"""
import csv, re, sys, pathlib, collections

NAMES = {"research-problem", "research-topic", "unsolved-unrated", "unsolved-in-answer",
         "historical-question-in-answer", "attribution-wanted", "credited-unpublished",
         "unpublished-cited-in-answer"}
TOKEN = re.compile(r"([a-z-]+)(?:\(([a-z0-9,-]+)\))?(?::([A-Za-z+-]+))?")

def level(rating, old):
    if old == "placeholder":
        return old
    m = re.search(r"\d+", rating or "")
    return "unknown" if not m else "true" if int(m.group()) >= 46 else "project" if int(m.group()) >= 40 else "false"

repo, data = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
pref = collections.defaultdict(set)
for r in csv.DictReader(open(data / "preface-lists.tsv"), delimiter="\t"):
    pref[(r["work"], r["section"], int(r["n"]))].add((r["list"], r["scope"], r["people"]))
curated = {(k[0], k[1]) for k in pref}
problems, tables, rows, tokens = [], 0, 0, 0
for path in sorted(repo.glob("inventory/units/*/*.exercises.tsv")):
    tab = list(csv.DictReader(open(path), delimiter="\t"))
    if not tab or ("knuth_lists" not in tab[0] and "research_level" not in tab[0]):
        continue
    tables += 1
    work, sec = path.parent.name, path.name[:-len(".exercises.tsv")]
    for r in tab:
        rows += 1
        if "research_level" in r and r["research_level"] != level(r.get("rating"), r["research_level"]):
            problems.append(f"{r['item']}: research_level {r['research_level']} for rating {r.get('rating')}")
        if "knuth_lists" not in r:
            continue
        got = set()
        for t in filter(None, r["knuth_lists"].split(";")):
            m = TOKEN.fullmatch(t)
            if not m or m.group(1) not in NAMES:
                problems.append(f"{r['item']}: bad token {t!r}"); continue
            tokens += 1
            got.add((m.group(1), m.group(2) or "", m.group(3) or ""))
        if (work, sec) in curated and got != pref.get((work, sec, int(r["n"])), set()):
            problems.append(f"{r['item']}: {sorted(got)} != preface {sorted(pref.get((work, sec, int(r['n'])), set()))}")
print(f"{tables} tables, {rows} rows, {tokens} tokens, {len(problems)} problem(s)")
for p in problems[:50]:
    print(" ", p)
sys.exit(1 if problems else 0)
