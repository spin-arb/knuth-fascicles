"""Machine-readable outputs: the locator index, JSON and JSON-LD exports, llms.txt.

All are derived from the same model and pages as the HTML, at each build.
"""

from __future__ import annotations

import json
import re

from .emit import SITE_URL
from .load import Inventory, work_sort_key
from .pages import KIND_LABEL, SCHEMES, Site, clean_title, erratum_anchor, split_list, statement_anchors, work_short
from .refs import item_name, item_url


def locator_index(site: Site) -> dict:
    inv = site.inv
    recs = []
    for wid in site.work_order:
        w = inv.works[wid]
        keys = [wid, wid.replace("v", "", 1) if wid.startswith("v") else wid]
        m = re.fullmatch(r"v(\d+)f(\d+)", wid)
        if m:
            keys += [f"volume {m.group(1)} fascicle {m.group(2)}", f"fascicle {m.group(2)}", f"{m.group(1)}f{m.group(2)}"]
        m = re.fullmatch(r"pf(\d+)([a-z]?)", wid)
        if m:
            keys += [f"pre-fascicle {m.group(1)}{m.group(2)}", f"prefascicle {m.group(1)}{m.group(2)}", f"fasc{m.group(1)}{m.group(2)}"]
        m = re.fullmatch(r"v(\d+)([a-z]?)", wid)
        if m:
            keys += [f"volume {m.group(1)}{m.group(2)}", f"vol {m.group(1)}{m.group(2)}"]
        recs.append({"t": "work", "id": wid, "w": wid, "l": f"{work_short(w)}: {clean_title(w)}", "u": w.url, "k": keys, "x": ("inventoried" if w.inventoried else "not yet inventoried") + (f" · {w.year}" if w.year else "")})
    for u in sorted(inv.units.values(), key=lambda u: (work_sort_key(u.work), u.sort_key)):
        recs.append({"t": "section", "id": u.id, "w": u.work, "s": u.section, "l": f"§{u.section} " + (u.title if u.title != "unknown" else ""), "u": u.url, "k": [u.id, u.section], "p": u.get("pages", ""), "x": "; ".join(s.get("title", "").lstrip("*") for s in (u.get("subsections") or []))[:400]})
        for s in u.get("subsections") or []:
            recs.append({"t": "subsection", "id": f"{u.id}@{s.get('page')}", "w": u.work, "s": u.section, "l": s.get("title", "").lstrip("*"), "u": u.url + "#subsections", "k": [], "p": s.get("page", "")})
        for it in u.items:
            d = it.data
            pre, _, letter = it.suffix.partition("-")
            rec = {"t": {"algorithm": "algorithm", "program": "program", "theorem": "theorem", "figure": "figure", "table": "table", "exercise": "exercise"}[it.kind], "id": it.id, "w": u.work, "s": u.section, "l": f"{item_name(it)}" + (f": {it.label}" if it.label and it.kind != "exercise" else ""), "u": item_url(it), "p": str(d.get("page", ""))}
            if it.kind == "exercise":
                rec["n"] = str(d.get("n", letter))
                rec["k"] = [it.id]
                rec["x"] = f"rating {d.get('rating', '?')}, answer p.{d.get('answer_page') or '?'}"
                sem = u.semantics.get(it.id)
                if sem:  # what the exercise asks and establishes is searchable with it
                    rec["x"] += " · " + ", ".join(split_list(sem.get("task"))) + ": " + " ".join(" ".join(str(sem.get(k, "")).split()) for k in ("problem", "result"))
            else:
                rec["c"] = pre  # alg, prog, thm, lemma, cor, fig, table, def ...
                rec["n"] = letter
                rec["k"] = [it.id]
                if it.label:
                    rec["x"] = it.label
            recs.append(rec)
    for c in inv.concepts.values():
        recs.append({"t": "concept", "id": c.id, "l": c.label, "u": c.url, "k": [c.id, c.label] + list(c.get("aliases") or []), "x": (c.get("summary") or "").strip()[:300], "c": c.get("type", "")})
        # each content statement is searchable in full; its words also find the concept (find-core.js)
        content = c.get("content") or []
        for e, a in zip(content, statement_anchors(content)):
            work, _, pg = str(e.get("at", "")).partition(":")
            recs.append({"t": "statement", "id": f"{c.id}#{a}", "cid": c.id, "w": work, "l": f"{c.label}: {e.get('kind', '')}", "u": f"{c.url}#{a}", "p": pg[1:] if pg.startswith("p") else "", "k": [], "c": e.get("kind", ""), "x": " ".join(str(e.get("text", "")).split())})
    for i in inv.investigations.values():
        for n, f in enumerate(i.findings, 1):
            recs.append({"t": "finding", "id": f"{i.path}#finding-{n}", "l": f"{i.slug}: {f.get('kind', '')}", "u": f"{i.url}#finding-{n}", "k": [], "c": f.get("kind", ""), "x": " ".join(str(f.get("statement", "")).split())})
    for al in inv.alignments:
        for r in al["rows"]:
            page = r.get("printed_page") or r.get("page") or ""
            recs.append({"t": "erratum", "id": r.get("id", ""), "w": al["printed"], "l": f"{r.get('id', '')}: {r.get('printed_key', '')}", "u": f"lineage/{al['printed']}/", "p": page, "k": [r.get("id", "")], "x": f"{('draft ' + r['draft'] + ', ') if r.get('draft') else ''}verdict {r.get('verdict', '')}"})
    for r in inv.errata_rows:
        recs.append({"t": "erratum", "id": r.get("id", ""), "w": r.get("work", ""), "l": f"{r.get('id')}: {r.get('printed_key', '')}", "u": f"errata/#{erratum_anchor(r.get('id', ''))}", "p": r.get("page", ""), "k": [r.get("id", "")], "x": r.get("summary", "")})
    return {"generated_from": inv.master_sha, "records": recs}


def inventory_json(site: Site) -> dict:
    inv = site.inv

    def unit(u):
        d = dict(u.data)
        d["_url"] = SITE_URL + u.url
        d["_comments"] = u.comments
        if u.exercises:
            d["exercise_rows"] = u.exercises
        if u.semantics:
            d["exercise_semantics"] = list(u.semantics.values())
        return d

    return {
        "about": "knuth-fascicles inventory export: generated from the canonical TOML/TSV records; every assertion keeps its standing and evidence.",
        "generated_from": inv.master_sha,
        "schema": "https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/README.md",
        "works": [{"id": w.id, "kind": w.kind, "title": w.title, "title_source": w.title_source, "part": w.part, "record": w.record, "_url": SITE_URL + w.url, "sections": [u.id for u in w.units]} for w in (inv.works[x] for x in site.work_order)],
        "units": [unit(u) for u in sorted(inv.units.values(), key=lambda u: (work_sort_key(u.work), u.sort_key))],
        "concepts": [{**c.data, "_url": SITE_URL + c.url} for c in inv.concepts.values()],
        "errata": inv.errata_rows,
        "investigations": [{"path": i.path, "programme": i.programme, "title": i.title, "log": i.log, "findings": i.findings, "tools": i.tools, "_url": SITE_URL + i.url} for i in inv.investigations.values()],
    }


def concepts_jsonld(site: Site) -> dict:
    """SKOS concepts. Mappings are reified (kf:Mapping) so match strength, standing and
    evidence survive; a bare skos:*Match triple is emitted only for observed mappings."""
    inv = site.inv
    base = SITE_URL + "concepts/"
    graph = [{"@id": base, "@type": "skos:ConceptScheme", "skos:prefLabel": "knuth-fascicles concepts"}]
    for c in inv.concepts.values():
        node = {"@id": base + c.id + "/", "@type": "skos:Concept", "skos:inScheme": {"@id": base}, "skos:notation": c.id, "skos:prefLabel": c.label, "kf:type": c.get("type")}
        if c.get("aliases"):
            node["skos:altLabel"] = list(c.get("aliases"))
        if c.get("summary"):
            node["skos:scopeNote"] = c.get("summary").strip()
        node["kf:definedIn"] = [SITE_URL + "works/" + loc.split(":")[0] + "/" if loc not in inv.units else SITE_URL + inv.units[loc].url for loc in c.get("defined_in") or []]
        node["kf:definedInRecord"] = list(c.get("defined_in") or [])
        node["kf:occursInRecord"] = list(c.get("occurs_in") or [])
        maps = []
        for f in c.get("facets") or []:
            maps.append({"@type": "kf:Mapping", "kf:scheme": f.get("scheme"), "kf:code": f.get("code"), **({"kf:label": lab} if (lab := (inv.vocabularies.get(f.get("scheme")) or {}).get(f.get("code"))) else {}), "kf:match": "skos:" + f.get("match", ""), "kf:standing": f.get("standing"), "kf:evidence": f.get("evidence")})
            if f.get("standing") == "observed":
                node.setdefault("skos:" + f.get("match", "relatedMatch"), []).append(f"{f.get('scheme')}:{f.get('code')}")
        if maps:
            node["kf:mapping"] = maps
        stmts = [{"@id": base + c.id + "/#" + a, "@type": "kf:Statement", "kf:kind": e.get("kind"), "kf:text": e.get("text"), "kf:at": e.get("at"), "kf:standing": e.get("standing"), "kf:evidence": e.get("evidence")} for e, a in zip(c.get("content") or [], statement_anchors(c.get("content") or []))]
        if stmts:
            node["kf:statement"] = stmts
        rels = [{"@type": "kf:Relation", "kf:relation": r.get("rel"), "kf:target": {"@id": base + r.get("to", "") + "/"}, "kf:standing": r.get("standing"), "kf:evidence": r.get("evidence")} for r in c.get("relations") or []]
        if rels:
            node["kf:relation"] = rels
        graph.append(node)
    return {"@context": {"skos": "http://www.w3.org/2004/02/skos/core#", "kf": SITE_URL + "data/vocab#"}, "@graph": graph}


def llms_txt(site: Site, pages) -> tuple[str, str]:
    groups = {"Library": [], "Sections": [], "Concepts": [], "Reference": [], "Exercises": []}
    for p in pages:
        g = {"home": "Library", "work": "Library", "section": "Sections", "exercises": "Exercises", "concept": "Concepts"}.get(p.kind, "Reference")
        groups[g].append(p)
    lines = [
        "# The Art of Computer Programming: an inventory",
        "",
        "> An independent, evidenced inventory of Donald Knuth's The Art of Computer Programming: volumes, fascicles and pre-fascicles; their sections, named algorithms, theorems and exercises (locators only, never the text); concepts with typed relations; external classifications; errata status; and draft-to-print correspondences. Every assertion carries a standing (observed, provisional, conjecture, unknown) and evidence. Each link below is the Markdown copy of a page of " + SITE_URL + ".",
        "",
        "Not affiliated with Knuth or his publisher. JSON exports: " + SITE_URL + "data/inventory.json and " + SITE_URL + "data/concepts.jsonld.",
    ]
    for g, ps in groups.items():
        if not ps:
            continue
        lines += ["", f"## {'Optional' if g == 'Exercises' else g}", ""]
        for p in ps:
            lines.append(f"- [{p.title}]({SITE_URL}{p.path}index.md): {p.description}")
    full = "\n\n---\n\n".join(p.machine_markdown() for p in pages)
    return "\n".join(lines) + "\n", full
