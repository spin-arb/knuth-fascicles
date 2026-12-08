"""Compare and migrate the located exercise tables' knuth_lists and research_level columns.

usage: python3 -I migrate.py REPO DATA_DIR [--write]

knuth_lists: every existing value is mapped token by token through TOKEN_MAP (written to
DATA_DIR/token-map.tsv); the preface-derived set (DATA_DIR/preface-lists.tsv) is the authority.
Differences are written to DATA_DIR/knuth-lists-diff.tsv. research_level: true iff the rating's
number >= 46, project iff 40-45, false below 40, unknown if no number; an existing
placeholder (a dummy exercise such as 999) is kept.
Changes are written to DATA_DIR/research-level-changes.tsv. With --write the tables are rewritten
with only those two columns changed (row order, other cells and line endings untouched)."""
import csv, re, sys, pathlib, collections

ORDER = ["research-problem", "research-topic", "unsolved-unrated", "unsolved-in-answer",
         "historical-question-in-answer", "attribution-wanted", "credited-unpublished",
         "unpublished-cited-in-answer"]
SURNAME = {"Nikolai Beluhov": "Beluhov", "Ira Gessel": "Gessel", "Heule": "Heule"}

def map_old(v):
    """old knuth_lists value -> (set of (name, scope, people)), [unmapped fragments]"""
    out, bad = set(), []
    v = v.replace("(preface p.iv, part (m))", "(part m)")
    parts = [p.strip() for p in re.split(r";|,(?! ?[A-Z])(?=[a-z])", v) if p.strip()]
    for p in parts:
        q = p
        if q.startswith("preface:"):
            q = q[len("preface:"):]
        if q in ("attribution-wanted", "credit-wanted", "credit query (preface p.iv)"):
            out.add(("attribution-wanted", "", ""))
        elif q == "credit query for the answer (preface p.iv)":
            out.add(("attribution-wanted", "answer", ""))
        elif q in ("research-problem", "research-level", "research problem (preface p.iv)"):
            out.add(("research-problem", "", ""))
        elif q == "research-topic":
            out.add(("research-topic", "", ""))
        elif q in ("unsolved-question-in-answer", "unsolved-in-answer",
                   "unsolved question posed in the answer (preface p.iv)",
                   "unsolved question posed in the answer (preface p.iv"):
            out.add(("unsolved-in-answer", "", ""))
        elif q == "unsolved question posed in the answer (part m)":
            out.add(("unsolved-in-answer", "m", ""))
        elif q == "unresolved historical problems posed in the answer (preface p.iv)":
            out.add(("historical-question-in-answer", "", ""))
        elif q == "unsolved-not-research-rated":
            out.add(("unsolved-unrated", "", ""))
        elif q == "credited to unpublished work of Craige Schensted (preface p.iv)":
            out.add(("credited-unpublished", "", "Schensted"))
        elif q == "credited-unpublished":
            out.add(("credited-unpublished", "", ""))
        elif q.startswith("credited-unpublished:answers:"):
            out.add(("unpublished-cited-in-answer", "", q.split(":", 2)[2].replace("/", "+")))
        elif q.startswith("credited-unpublished:"):
            who = q.split(":", 1)[1]
            out.add(("credited-unpublished", "", SURNAME.get(who, who)))
        else:
            bad.append(p)
    return out, bad

def render(tokens):
    def key(t):
        return (ORDER.index(t[0]), t[1], t[2])
    s = []
    for name, scope, people in sorted(tokens, key=key):
        s.append(name + (f"({scope})" if scope else "") + (f":{people}" if people else ""))
    return ";".join(s)

def level(rating, old):
    if old == "placeholder":          # a dummy exercise (99, 999), kept as recorded
        return old
    m = re.search(r"\d+", rating or "")
    if not m:
        return "unknown"
    n = int(m.group())
    return "true" if n >= 46 else "project" if n >= 40 else "false"

def main():
    repo, data = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
    write = "--write" in sys.argv
    pref = collections.defaultdict(set)
    for r in csv.DictReader(open(data / "preface-lists.tsv"), delimiter="\t"):
        pref[(r["work"], r["section"], int(r["n"]))].add((r["list"], r["scope"], r["people"]))
    works_with_prefaces = {(k[0], k[1]) for k in pref}
    diffs, lvl, tmap = [], [], collections.Counter()
    seen = set()
    for path in sorted(repo.glob("inventory/units/*/*.exercises.tsv")):
        raw = path.read_bytes().decode()
        lines = raw.split("\n")
        header = lines[0].split("\t")
        if "research_level" not in header and "knuth_lists" not in header:
            continue
        work, sec = path.parent.name, path.name[:-len(".exercises.tsv")]
        ki = header.index("knuth_lists") if "knuth_lists" in header else None
        ri = header.index("research_level") if "research_level" in header else None
        rt = header.index("rating") if "rating" in header else None
        ni = header.index("n")
        changed = False
        for li in range(1, len(lines)):
            if not lines[li]:
                continue
            cells = lines[li].split("\t")
            n = int(cells[ni])
            if ri is not None:
                new = level(cells[rt], cells[ri])
                if new != cells[ri]:
                    lvl.append([str(path.relative_to(repo)), cells[0], cells[rt], cells[ri], new])
                    cells[ri] = new; changed = True
            if ki is not None:
                old = cells[ki]
                mapped, bad = map_old(old) if old else (set(), [])
                for p in re.split(r";", old):
                    if p.strip():
                        tmap[p.strip()] += 1
                key = (work, sec, n)
                seen.add(key)
                want = pref.get(key, set()) if (work, sec) in works_with_prefaces else mapped
                if bad or mapped != want:
                    diffs.append([str(path.relative_to(repo)), cells[0], old, render(mapped),
                                  "; ".join(bad), render(want)])
                new = render(want)
                if new != old:
                    cells[ki] = new; changed = True
            lines[li] = "\t".join(cells)
        if changed and write:
            path.write_bytes("\n".join(lines).encode())
    missing = sorted(k for k in pref if k not in seen)
    with open(data / "knuth-lists-diff.tsv", "w") as f:
        f.write("table\titem\told\told_mapped\tunmapped\tpreface_derived\n")
        for d in diffs:
            f.write("\t".join(d) + "\n")
        for k in missing:
            f.write(f"(no row)\t{k[0]}:{k[1]}:ex-{k[2]}\t\t\t\t{render(pref[k])}\n")
    with open(data / "token-map.tsv", "w") as f:
        f.write("old_token\trows\tnew_tokens\n")
        for t, c in sorted(tmap.items()):
            m, bad = map_old(t)
            f.write(f"{t}\t{c}\t{render(m) if not bad else 'UNMAPPED: ' + '; '.join(bad)}\n")
    with open(data / "research-level-changes.tsv", "w") as f:
        f.write("table\titem\trating\told\tnew\n")
        for d in lvl:
            f.write("\t".join(d) + "\n")
    print(f"knuth_lists rows differing from the preface derivation: {len(diffs)}; preface entries with no row: {len(missing)}")
    print(f"research_level cells changed: {len(lvl)}")

if __name__ == "__main__":
    main()
