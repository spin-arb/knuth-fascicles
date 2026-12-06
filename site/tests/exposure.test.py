"""Automatic exposure: every canonical record reaches the page that locates it, checked from the records.

    python3 site/tests/exposure.test.py      # after python3 site/build.py --all

The canonical records are the source of truth. Each file under inventory/ is read here directly
(TOML and TSV, not through the generator's model) and its rows counted; the generator's model is
used only for the URL scheme (unit slugs, item anchors). Then, in the built site:

- every unit record has its section page, every named item its anchor there, every located
  exercise its anchor on the exercises page;
- every exercise-semantics row has its `ex-N-about` block on the exercises page, whose Markdown
  copy carries the row's problem and result, and every concept the row links to links back to it;
- every structured errata row has its anchor on errata/ with its summary in the Markdown copy, and
  every concept the row names lists it;
- every concept record has its page, and every outgoing relation target and incoming source with a
  record is linked from it;
- every facet code that the pinned vocabulary labels shows that label on its concept page and its
  scheme page;
- every investigation directory research/<root>/<slug>/ has its page, every findings.tsv row its
  `#finding-N` anchor with the statement in the Markdown copy, every tool file a link, and every
  concept record that cites the investigation by path links to that page;
- the locator index (data/locators.json) has a record for every unit, item, concept, errata row and
  content statement, and an exercise's record carries its semantics' problem text;
- data/inventory.json carries every exercise-semantics and errata row.

Fails with a list of what is missing. Run by the site workflow.
"""

from __future__ import annotations

import csv
import html
import json
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "site"))
from kfsite.load import load  # noqa: E402
from kfsite.pages import erratum_anchor, semantic_links, split_list  # noqa: E402

INV = ROOT / "inventory"
PUBLIC = ROOT / "site/_build/public"


def tsv(path: Path) -> list[dict]:
    with path.open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh, delimiter="\t", quoting=csv.QUOTE_NONE))


def flat(s: str) -> str:
    """Text for comparison across the Markdown copy: whitespace collapsed, Markdown escapes dropped."""
    return " ".join(re.sub(r"\\([\\`*\[\]<>|])", r"\1", html.unescape(str(s))).split())


_cache: dict[Path, str] = {}


def read(rel: str) -> str:
    p = PUBLIC / rel
    if p not in _cache:
        _cache[p] = p.read_text(encoding="utf-8") if p.exists() else ""
    return _cache[p]


def has_id(page: str, anchor: str) -> bool:
    return f'id="{anchor}"' in read(page + "index.html")


def links_to(page: str, target: str) -> bool:
    """Does the page's HTML link to `target` (a site path with optional #anchor)? Links are relative."""
    body = read(page + "index.html")
    path, _, frag = target.partition("#")
    tail = path.rstrip("/").split("/")[-1]
    pat = re.compile(r'href="[^"]*' + re.escape(tail) + r'/' + (r"#" + re.escape(frag) if frag else r'(?:index\.html)?(?:#[^"]*)?') + r'"')
    return bool(pat.search(body))


def main() -> int:
    if not (PUBLIC / "index.html").exists():
        print("no build at site/_build/public: run python3 site/build.py --all first")
        return 2
    inv = load()
    fails: list[str] = []
    counts = {k: 0 for k in ("units", "items", "exercises", "semantics", "errata", "concepts", "relations", "labels", "investigations", "findings", "locators")}

    # ---------------------------------------------------------------- units, items, exercises
    raw_units = {}
    for path in sorted((INV / "units").glob("*/*.toml")):
        if path.name == "_work.toml":
            continue
        d = tomllib.loads(path.read_text(encoding="utf-8"))
        raw_units[d["id"]] = (path, d)
    if set(raw_units) != set(inv.units):
        fails.append(f"generator's units differ from the records: {sorted(set(raw_units) ^ set(inv.units))[:10]}")
    for uid, (path, d) in raw_units.items():
        u = inv.units.get(uid)
        if not u:
            continue
        counts["units"] += 1
        if not read(u.url + "index.html"):
            fails.append(f"{uid}: no section page {u.url}")
            continue
        for key in ("algorithms", "programs", "theorems", "figures", "tables"):
            for it in d.get(key) or []:
                if not isinstance(it, dict) or not it.get("id"):
                    continue
                counts["items"] += 1
                mi = inv.items.get(it["id"])
                if not mi or not has_id(u.url, mi.anchor):
                    fails.append(f"{it['id']}: no anchor on {u.url}")
        side = path.with_name(path.stem + ".exercises.tsv")
        if side.exists():
            rows = tsv(side)
            if len(rows) != len(u.exercises):
                fails.append(f"{side.relative_to(ROOT)}: {len(rows)} rows, generator read {len(u.exercises)}")
            for it in [i for i in u.items if i.kind == "exercise"]:
                counts["exercises"] += 1
                if not has_id(u.url + "exercises/", it.anchor):
                    fails.append(f"{it.id}: no anchor on {u.url}exercises/")
        sem = path.with_name(path.stem + ".exercise-semantics.tsv")
        if sem.exists():
            md = flat(read(u.url + "exercises/index.md"))
            for r in tsv(sem):
                counts["semantics"] += 1
                it = inv.items.get(r.get("item", ""))
                if not it:
                    fails.append(f"{sem.relative_to(ROOT)}: row {r.get('item')} names no located exercise")
                    continue
                aid = f"{it.anchor}-about"
                if not has_id(u.url + "exercises/", aid):
                    fails.append(f"{it.id}: no #{aid} on {u.url}exercises/")
                for col in ("problem", "result"):
                    if r.get(col) and flat(r[col]) not in md:
                        fails.append(f"{it.id}: {col} missing from {u.url}exercises/index.md")
                for _, tgt, _ in semantic_links(r.get("links")):
                    c = inv.concepts.get(tgt)
                    if c and not links_to(c.url, f"{u.url}exercises/#{aid}"):
                        fails.append(f"{c.url}: no link to {it.id}'s semantics")

    # ---------------------------------------------------------------- errata rows
    raw_errata = [r for p in sorted((INV / "errata").rglob("*.tsv")) for r in tsv(p)] if (INV / "errata").exists() else []
    if len(raw_errata) != len(inv.errata_rows):
        fails.append(f"errata: {len(raw_errata)} rows in the records, generator read {len(inv.errata_rows)}")
    errata_md = flat(read("errata/index.md"))
    for r in raw_errata:
        counts["errata"] += 1
        eid = r.get("id", "")
        a = erratum_anchor(eid)
        if not has_id("errata/", a):
            fails.append(f"{eid}: no #{a} on errata/")
        if r.get("summary") and flat(r["summary"]) not in errata_md:
            fails.append(f"{eid}: summary missing from errata/index.md")
        for cid in split_list(r.get("concepts")):
            c = inv.concepts.get(cid)
            if c and not links_to(c.url, f"errata/#{a}"):
                fails.append(f"{c.url}: does not list {eid}")

    # ---------------------------------------------------------------- concepts, relations, labels
    vocab = {}
    for p in sorted((INV / "vocabularies").glob("*/codes.tsv")):
        vocab[p.parent.name] = {r["code"]: r["text"] for r in tsv(p) if r.get("code") and r.get("text")}
    incoming: dict[str, list[str]] = {}
    raw_concepts = {}
    for p in sorted((INV / "concepts").glob("*.toml")):
        d = tomllib.loads(p.read_text(encoding="utf-8"))
        raw_concepts[d["id"]] = d
        for r in d.get("relations") or []:
            incoming.setdefault(r.get("to", ""), []).append(d["id"])
    for cid, d in raw_concepts.items():
        counts["concepts"] += 1
        page = f"concepts/{cid}/"
        if not read(page + "index.html"):
            fails.append(f"{cid}: no concept page")
            continue
        for r in d.get("relations") or []:
            if r.get("to") in raw_concepts:
                counts["relations"] += 1
                if not links_to(page, f"concepts/{r['to']}/"):
                    fails.append(f"{cid}: relation {r.get('rel')} to {r['to']} not linked")
        for src in incoming.get(cid, []):
            if not links_to(page, f"concepts/{src}/"):
                fails.append(f"{cid}: incoming relation from {src} not linked")
        md = flat(read(page + "index.md"))
        for f in d.get("facets") or []:
            lab = vocab.get(f.get("scheme"), {}).get(f.get("code"))
            if not lab:
                continue
            counts["labels"] += 1
            if not re.search(re.escape(f["code"]) + r"`(?:\]\([^)]*\))? " + re.escape(flat(lab)), md):
                fails.append(f"{cid}: {f['scheme']} {f['code']} shown without its label '{lab}'")
            if flat(lab) not in flat(read(f"classifications/{f['scheme']}/index.md")):
                fails.append(f"classifications/{f['scheme']}/: label of {f['code']} missing")

    # ---------------------------------------------------------------- investigations
    research_ref = re.compile(r"\bresearch/([a-z0-9-]+)/([A-Za-z0-9._-]+)/")
    dirs = [d for d in sorted((ROOT / "research").glob("*/*/")) if d.is_dir()]
    finding_ids = []
    for d in dirs:
        counts["investigations"] += 1
        page = f"research/{d.parent.name}/{d.name}/"
        if not read(page + "index.html"):
            fails.append(f"{page}: no investigation page")
            continue
        md = flat(read(page + "index.md"))
        if (d / "findings.tsv").exists():
            for n, r in enumerate(tsv(d / "findings.tsv"), 1):
                counts["findings"] += 1
                finding_ids.append(f"{page}#finding-{n}")
                if not has_id(page, f"finding-{n}"):
                    fails.append(f"{page}: no #finding-{n}")
                if r.get("statement") and flat(r["statement"]) not in md:
                    fails.append(f"{page}: finding {n}'s statement missing from the Markdown copy")
        for sub in ("tools", "code"):
            for t in sorted((d / sub).rglob("*")) if (d / sub).is_dir() else []:
                if t.is_file() and "__pycache__" not in t.parts and str(t.relative_to(ROOT)) not in read(page + "index.html"):
                    fails.append(f"{page}: tool {t.relative_to(ROOT)} not linked")
    for cid in raw_concepts:
        text = (INV / "concepts" / f"{cid}.toml").read_text(encoding="utf-8")
        for a, b in sorted(set(research_ref.findall(text))):
            if (ROOT / "research" / a / b).is_dir() and not links_to(f"concepts/{cid}/", f"research/{a}/{b}/"):
                fails.append(f"{cid}: cites research/{a}/{b}/ but does not link its page")

    # ---------------------------------------------------------------- search index and exports
    loc = json.loads(read("data/locators.json") or "{}")
    by_id: dict[str, list[dict]] = {}
    for rec in loc.get("records", []):
        by_id.setdefault(rec.get("id", ""), []).append(rec)
    want = finding_ids + list(raw_units) + [it.id for it in inv.items.values()] + list(raw_concepts) + [r.get("id", "") for r in raw_errata]
    for cid, d in raw_concepts.items():
        seen: dict[str, int] = {}
        for e in d.get("content") or []:
            k = re.sub(r"[^a-z0-9-]", "", str(e.get("kind", "statement")).lower()) or "statement"
            seen[k] = seen.get(k, 0) + 1
            want.append(f"{cid}#{k}-{seen[k]}")
    for rid in want:
        counts["locators"] += 1
        if rid not in by_id:
            fails.append(f"locators.json: no record for {rid}")
    for u in inv.units.values():
        for iid, r in u.semantics.items():
            recs = by_id.get(iid, [])
            if r.get("problem") and not any(flat(r["problem"]) in flat(x.get("x", "")) for x in recs):
                fails.append(f"locators.json: {iid} does not carry its semantics' problem")
    data = json.loads(read("data/inventory.json") or "{}")
    exported_sem = {r.get("item") for u in data.get("units", []) for r in u.get("exercise_semantics", [])}
    for u in inv.units.values():
        for iid in u.semantics:
            if iid not in exported_sem:
                fails.append(f"inventory.json: no exercise_semantics row {iid}")
    if len(data.get("errata", [])) != len(raw_errata):
        fails.append(f"inventory.json: {len(data.get('errata', []))} errata rows, records have {len(raw_errata)}")

    print(", ".join(f"{v} {k}" for k, v in counts.items()) + f": {len(fails)} problems")
    for f in fails[:60]:
        print("  " + f)
    if len(fails) > 60:
        print(f"  ... and {len(fails) - 60} more")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
