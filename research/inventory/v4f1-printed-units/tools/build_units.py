#!/usr/bin/env python3
"""Write inventory/units/v4f1/ from the pf1a/pf1b draft records and the err4f1 alignment.

Every printed item is a draft item restated with its draft id as provenance; its printed page is
the draft page plus the zone's constant offset (data/page-zones.tsv), standing `provisional`.
Where an err4f1 head names the item on exactly the predicted printed page (data/errata-align-4f1.tsv,
verdict exact) the anchor is cited in the item's evidence. Items the errata add are listed as
divergences. Usage: build_units.py REPO_ROOT
"""
import csv
import re
import sys
import tomllib

INV = "research/inventory/v4f1-printed-units"
SEC = {"7.1.3": ("pf1a", 0, 78, "Bitwise tricks and techniques", "sources/registry.tsv:fasc1a.ps.gz"),
       "7.1.4": ("pf1b", 70, 108, "Binary decision diagrams", "sources/registry.tsv:fasc1b.ps.gz")}
ADDED = {"7.1.3": (218, "70", "err4f1.textxt:31"), "7.1.4": (265, "148", "err4f1.textxt:62")}
TQ = '"' * 3
EDITION = "v4f1 printed fascicle 2009 (err4f1 page keys; errata to 2010-11)"


def q(s):
    return '"' + str(s).replace("\\", "\\\\").replace('"', '\\"') + '"'


def shift(pages, off):
    """'34-35' + off, keeping the draft's form; non-numeric pages stay unknown."""
    if not re.fullmatch(r"\d+(-\d+)?", pages or ""):
        return "unknown"
    return "-".join(str(int(x) + off) for x in pages.split("-"))


def anchors(root):
    A = {}
    for r in csv.DictReader(open(f"{root}/{INV}/data/errata-align-4f1.tsv"), delimiter="\t"):
        if r["verdict"] == "exact" and r["draft_item"]:
            base = r["draft_item"].split(" ")[0]
            A.setdefault(base, []).append(f'{r["id"]} p.{r["printed_page"]}')
    return A


def item_line(d, sec, w, off_main, off_ans, A, src, extra=""):
    region = d.get("region", "main")
    off = off_ans if region == "answers" else off_main
    pid = d["id"].replace(f"{w}:", "v4f1:", 1)
    page = shift(d.get("page", ""), off)
    ev = [f"{d['id']} {src} p.{d.get('page', '?')} + zone offset {off}"] + A.get(d["id"], [])
    parts = [f"id = {q(pid)}"]
    if "label" in d:
        parts.append(f"label = {q(d['label'])}")
    parts.append(f"page = {q(page)}")
    if region != "main":
        parts.append(f"region = {q(region)}")
    for k in ("steps", "answer", "language"):
        if k in d:
            parts.append(f"{k} = {d[k] if isinstance(d[k], int) else q(d[k])}")
    parts.append(f"draft = {q(d['id'])}")
    parts.append('standing = "provisional"')
    parts.append(f"evidence = {q('; '.join(ev))}")
    return "  { " + ", ".join(parts) + " }"


def arr(name, lines):
    if not lines:
        return f"{name} = []"
    return f"{name} = [\n" + ",\n".join(lines) + "\n]"


def unit(root, sec, A):
    w, om, oa, title, src = SEC[sec]
    d = tomllib.load(open(f"{root}/inventory/units/{w}/{sec}.toml", "rb"))
    n_added, p_added, e_added = ADDED[sec]
    subs = [f"  {{ title = {q(s['title'])}, page = {q(shift(s['page'], om))}, level = {s.get('level', 1)}, "
            f"draft = {q(w + ':' + sec)}, standing = \"provisional\", "
            f"evidence = {q(src + ' p.' + s['page'] + ' + zone offset ' + str(om))} }}"
            for s in d.get("subsections", [])]
    ex = d["exercises"]
    out = [
        f"id = {q('v4f1:' + sec)}", 'work = "v4f1"', f"section = {q(sec)}", f"title = {q(title)}",
        'parent = "v4f1"',
        f"pages = {q(shift(d['pages'], om))}  # provisional: draft {d['pages']} + {om}; {INV}/data/page-zones.tsv",
        f"exercise_pages = {q(shift(d['exercise_pages'], om))}",
        f"answer_pages = {q(shift(d['answer_pages'], oa))}",
        f"editions = [{q(EDITION)}]",
        f"incorporated_into = {q('v4a:' + sec)}  # provisional; section-number match and err4f1's note on Volume 4A",
        arr("subsections", subs),
        arr("algorithms", [item_line(a, sec, w, om, oa, A, src) for a in d.get("algorithms", [])]),
        arr("programs", [item_line(a, sec, w, om, oa, A, src) for a in d.get("programs", [])]),
        arr("theorems", [item_line(a, sec, w, om, oa, A, src) for a in d.get("theorems", [])]),
        arr("figures", [item_line(a, sec, w, om, oa, A, src) for a in d.get("figures", [])]),
        arr("tables", [item_line(a, sec, w, om, oa, A, src) for a in d.get("tables", [])]),
        f"exercises = {{ count = {ex['count']}, ranges = [{q(ex['ranges'][0])}], "
        f"added_by_errata = [{n_added}], sidecar = {q('inventory/units/v4f1/' + sec + '.exercises.tsv')} }}",
        f"defines = [{', '.join(q(x) for x in d.get('defines', []))}]",
        f"uses = [{', '.join(q(x) for x in d.get('uses', []))}]",
        f"cross_refs = [{q(w + ':' + sec)}]",
        'standing = "provisional"',
        f"evidence = [\"sources/registry.tsv:err4f1.textxt\", \"{src}\", "
        f"\"{INV}/data/errata-align-4f1.tsv\", \"{INV}/data/page-zones.tsv\"]",
        'notes = ' + TQ + f"Printed counterpart of the draft {w}:{sec}. Every item is the draft item (field `draft`) at the draft page plus the zone offset; "
        f"err4f1 heads name {sum(1 for k in A if k.startswith(w + ':'))} of the draft items on exactly the predicted printed page (cited in their evidence). "
        f"Divergences recorded by the errata: exercise {n_added} added on p.{p_added} ({e_added}); replacement text and exercises listed in "
        f"inventory/errata/err4f1.textxt/. Exercise count is the draft's, matching every exercise and answer number the errata name; "
        f"concepts are the draft's (defines/uses), not re-read in print. The printed text was not read." + TQ,
    ]
    open(f"{root}/inventory/units/v4f1/{sec}.toml", "w").write("\n".join(out) + "\n")

    # exercise sidecar
    rows = list(csv.DictReader(open(f"{root}/inventory/units/{w}/{sec}.exercises.tsv"), delimiter="\t"))
    hdr = list(rows[0].keys())
    with open(f"{root}/inventory/units/v4f1/{sec}.exercises.tsv", "w") as f:
        wr = csv.writer(f, delimiter="\t", lineterminator="\n")
        wr.writerow(hdr)
        for r in rows:
            n = r["n"]
            dr, da = r["item"], r["item"].replace(":ex-", ":ans-")
            ev = [f"{dr} {src} p.{r['page']} + {om}"]
            if r["answer_page"]:
                ev.append(f"answer p.{r['answer_page']} + {oa}")
            ev += A.get(dr, []) + [f"answer {x}" for x in A.get(da, [])]
            r = dict(r, item=f"v4f1:{sec}:ex-{n}", page=shift(r["page"], om),
                     answer_page=shift(r["answer_page"], oa) if r["answer_page"] else "",
                     standing="provisional", evidence="; ".join(ev))
            wr.writerow([r[h] for h in hdr])
        blank = {h: "" for h in hdr}
        wr.writerow([dict(blank, item=f"v4f1:{sec}:ex-{n_added}", n=str(n_added), page=p_added,
                          rating="unknown", level="unknown", recommended="unknown", answer_page="unknown",
                          research_level="unknown", standing="observed",
                          evidence=f"sources/registry.tsv:err4f1.textxt ({e_added}: new exercise keyed to p.{p_added}; "
                                   f"added after the first printing, no draft counterpart)")[h] for h in hdr])


def main(root):
    A = anchors(root)
    for sec in SEC:
        unit(root, sec, A)


if __name__ == "__main__":
    main(sys.argv[1])
