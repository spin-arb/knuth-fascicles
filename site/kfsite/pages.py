"""The site's pages, generated from the inventory model.

Three layers stay distinct, as the inventory keeps them: Knuth's textual organisation
(works, sections, named items), the concept inventory (concepts and typed relations), and
external classifications (facets with match strength and standing). Every assertion shown
carries its recorded standing and evidence; whatever a record leaves unknown is shown as
unknown.
"""

from __future__ import annotations

import math
import re
from collections import Counter, defaultdict

from .emit import REPO_URL, SITE_URL, STANDINGS, Inline, Page, esc, rel, work_family
from .mathtext import to_html as statement_html
from .load import Inventory, Item, Unit, Work, research_refs, section_key, work_sort_key
from .refs import (
    GITHUB_BLOB,
    compact_steps,
    evidence_md,
    item_name,
    item_url,
    norm_section,
    resolve_xref,
    sort_units,
    source_anchor,
    units_by_section,
)

# incorporated_into values that are not unit locators (inventory/README.md, Lineage)
LINEAGE_SENTINELS = {"unknown": "unknown", "none": "none (a hardcover volume)", "pending": "pending (announced, not yet published)"}
KIND_LABEL = {"volume": "Volume", "fascicle": "Fascicle", "pre-fascicle": "Pre-fascicle", "other": "Work"}

SCHEMES = {
    "msc2020": ("MSC2020", "Mathematics Subject Classification 2020, the subject classification of zbMATH Open and MathSciNet: a hierarchy of research subjects.", r"\d\d[A-Z-]\d\d|\d\d[A-Z]xx|\d\d-XX"),
    "acm-ccs-2012": ("ACM CCS 2012", "ACM Computing Classification System (2012): a poly-hierarchical SKOS thesaurus of computing topics.", r"\d+"),
    "oeis": ("OEIS", "On-Line Encyclopedia of Integer Sequences: an index of integer sequences, not of subjects.", r"A\d{6}"),
    "wikidata": ("Wikidata", "Wikidata: an entity graph; an item is a thing, not a category.", r"Q\d+"),
    "wikipedia": ("Wikipedia", "Wikipedia: an encyclopedia article that treats the concept.", r"[a-z]{2,3}:[^\s<>]+"),
    "nlab": ("nLab", "nLab: a wiki for category-theoretic mathematics.", r"\S+"),
    "mathworld": ("MathWorld", "Wolfram MathWorld: an encyclopedia of mathematics.", r"\S+"),
    "zbmath": ("zbMATH", "zbMATH Open: a bibliographic database of mathematics.", r"\S+"),
    "nist-dads": ("NIST DADS", "NIST Dictionary of Algorithms and Data Structures.", r"\S+"),
}

MATCH_LABEL = {
    "exactMatch": "exact match",
    "closeMatch": "close match",
    "broadMatch": "broader external class",
    "narrowMatch": "narrower external class",
    "relatedMatch": "related",
}

# The order in which a concept's content statements are read, grouped by what they answer.
# Kinds are the schema's (inventory/README.md, "Content"); an unlisted kind goes last, as written.
CONTENT_GROUPS = [
    ("What it is", "what", ["definition", "contract", "assumption"]),
    ("How it works", "how", ["method", "construction", "invariant"]),
    ("Results", "results", ["theorem", "formula", "proof"]),
    ("Cost and measurements", "cost", ["cost", "data"]),
    ("Examples", "examples", ["example"]),
    ("Limitations", "limitations", ["limitation"]),
    ("History", "history", ["history"]),
]
CONTENT_KINDS = {k for _, _, ks in CONTENT_GROUPS for k in ks}


def statement_anchors(content: list[dict]) -> list[str]:
    """Stable-per-record anchors for a concept's statements: `<kind>-<n>`, numbered within kind."""
    seen: Counter = Counter()
    out = []
    for e in content:
        k = re.sub(r"[^a-z0-9-]", "", str(e.get("kind", "statement")).lower()) or "statement"
        seen[k] += 1
        out.append(f"{k}-{seen[k]}")
    return out


EXERCISE_CHUNK = 150  # rows per table on an exercises page (search-index section cap)
ERRATA_CHUNK = 100  # rows per errata table on the errata page (search-index section cap, which shrinks as the index grows: 64 KiB past about 8,200 items)


def erratum_anchor(eid: str) -> str:
    """A structured erratum row's anchor on the errata page: `err4f2.textxt:114` -> `err4f2-textxt-114`."""
    return re.sub(r"[^a-z0-9]+", "-", str(eid).lower()).strip("-")


def split_list(v) -> list[str]:
    """A record's comma-separated list column, with `none`, `unknown` and blanks dropped."""
    return [x.strip() for x in str(v or "").split(",") if x.strip() and x.strip() not in ("none", "unknown")]


def semantic_links(v) -> list[tuple[str, str, bool]]:
    """An exercise-semantics `links` cell as (relation, target, provisional) triples: `rel:target`
    pairs separated by `; `, a leading `~` marking a reading judgement (inventory/README.md)."""
    out = []
    for part in str(v or "").split(";"):
        part = part.strip()
        if not part or part in ("none", "unknown"):
            continue
        prov = part.startswith("~")
        rel_, _, tgt = part.lstrip("~").partition(":")
        out.append((rel_.strip(), tgt.strip(), prov))
    return out


TASK_LABEL = {"open": "open problem"}


def investigation_title(t: str) -> str:
    """An investigation log's heading without its boilerplate (`Investigation log: programme--slug`)."""
    t = re.sub(r"^(Investigation log|Log)\s*:\s*", "", t.strip())
    t = re.sub(r":\s*investigation log( \(append-only\))?$", "", t)
    return re.sub(r"^[a-z]+(?:-[a-z]+)*--", "", t)


FINDING_KINDS_NOTE = "An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written."


def md_text(s: str) -> str:
    """A record's text for the Markdown copy: exact up to line breaks, with only the characters that
    Markdown would otherwise read as markup escaped."""
    return re.sub(r"([\\`*\[\]<>])", r"\\\1", " ".join(str(s).split()))


def page_in(span, page: int) -> bool:
    """Does a recorded page span ("1-60", "329-330,570") contain an arabic page number?"""
    for part in str(span or "").split(","):
        a, _, b = part.strip().partition("-")
        if a.isdigit() and int(a) <= page <= int(b if b.isdigit() else a):
            return True
    return False


REL_INVERSE = {
    "implements": "implemented by",
    "solves": "solved by",
    "applied-to": "approached by",
    "variant-of": "has variant",
    "generalises": "generalised by",
    "specialises": "specialised by",
    "requires": "required by",
    "reduces-to": "reduced from",
    "proves": "proved by",
    "analyses": "analysed by",
    "counts": "counted by",
    "exemplifies": "exemplified by",
    "attributed-to": "attribution of",
    "named-after": "eponym of",
}


def external_url(scheme: str, code: str, standing: str) -> str | None:
    """A link for a recorded external code, or None when the code is a placeholder."""
    if not code or "<" in code or standing == "unknown":
        return None
    pat = SCHEMES.get(scheme, (None, None, r"\S+"))[2]
    if not re.fullmatch(pat, code):
        return None
    if scheme == "msc2020":
        return f"https://zbmath.org/classification/?q=cc%3A{code}"
    if scheme == "wikipedia":
        lang, _, title = code.partition(":")
        return f"https://{lang}.wikipedia.org/wiki/{title}"
    if scheme == "wikidata":
        return f"https://www.wikidata.org/wiki/{code}"
    if scheme == "oeis":
        return f"https://oeis.org/{code}"
    return None


def clean_title(w: Work) -> str:
    """The work's title as recorded, without the coverage surface's parenthetical notes."""
    t = w.title or w.id
    if w.title_source == "frontier/surface.tsv":
        t = re.sub(r"\s*\((?:[^()]*\b(target|incorporates|MMIX material|alpha test|ridiculously|draft)[^()]*)\)\s*$", "", t)
        t = re.sub(r"\s*\(\d{4}\)\s*$", "", t)
    return t


def bare_title(w: Work) -> str:
    """The title without its series and work prefix, for places that show those already."""
    t = clean_title(w)
    t = re.sub(r"^The Art of Computer Programming,\s*", "", t)
    t = re.sub(r"^(Volume \d+[A-Z]?(,? Fascicle \d+)?|Pre-Fascicle \d+[a-z]?)\s*:\s*", "", t, flags=re.I)
    t = re.sub(r"^a draft of Sections? [\d.\-]+,\s*", "", t)
    return t[:1].upper() + t[1:] if t else w.id


def work_short(w: Work) -> str:
    n = w.number
    if w.kind == "volume":
        return f"Volume {n}"
    if w.kind == "fascicle":
        return f"Volume {w.volume}, Fascicle {n}"
    if w.kind == "pre-fascicle":
        return f"Pre-fascicle {n}"
    return w.id


def span_of(w: Work) -> tuple[str | None, str | None]:
    """The section span a work covers: the coverage surface's declared part, else its units,
    else the section named in its registry title."""
    part = w.part
    if part:
        a, _, b = part.partition("-")
        return a, b or a
    if w.units:
        secs = [u.section for u in w.units]
        return min(secs, key=section_key), max(secs, key=section_key)
    for s in w.sources:
        m = re.search(r"Sections? ([\d.]+)(?:-(\d+))?", s.get("title", ""))
        if m:
            a = m.group(1)
            b = a if not m.group(2) else a.rsplit(".", 1)[0] + "." + m.group(2)
            return a, b
    return None, None


class Site:
    def __init__(self, inv: Inventory):
        self.inv = inv
        self.pages: list[Page] = []
        self.by_section = units_by_section(inv)
        self.work_order = sorted(inv.works, key=work_sort_key)
        # reverse indexes, all computed from the records
        self.concept_units = defaultdict(list)  # concept -> [(unit, 'defines'|'uses')]
        for u in inv.units.values():
            for c in u.get("defines", []) or []:
                self.concept_units[c].append((u, "defines"))
            for c in u.get("uses", []) or []:
                self.concept_units[c].append((u, "uses"))
        self.incoming = defaultdict(list)  # concept -> [(source concept, relation dict)]
        for c in inv.concepts.values():
            for r in c.get("relations", []) or []:
                self.incoming[r.get("to")].append((c, r))
        self.errata_by_concept = defaultdict(list)  # concept -> [errata row]
        self.errata_by_id = {}
        for r in inv.errata_rows:
            self.errata_by_id[r.get("id", "")] = r
            for cid in split_list(r.get("concepts")):
                self.errata_by_concept[cid].append(r)
        self.exercises_by_concept = defaultdict(list)  # concept -> [(exercise item, relation, provisional, semantics row)]
        for u in inv.units.values():
            for iid, row in u.semantics.items():
                it = inv.items.get(iid)
                if not it:
                    continue
                for rel_, tgt, prov in semantic_links(row.get("links")):
                    if tgt in inv.concepts:
                        self.exercises_by_concept[tgt].append((it, rel_, prov, row))
        self.research_concepts = defaultdict(list)  # investigation key -> [concept citing it]
        self.concept_research = defaultdict(list)  # concept -> [investigation key]
        for c in inv.concepts.values():
            for k in sorted(research_refs(c.path.read_text(encoding="utf-8"))):
                if k in inv.investigations:
                    self.research_concepts[k].append(c)
                    self.concept_research[c.id].append(k)
        self.research_units = defaultdict(list)  # investigation key -> [unit citing it]
        for u in inv.units.values():
            text = u.path.read_text(encoding="utf-8")
            for side in (".exercises.tsv", ".exercise-semantics.tsv"):
                sp = u.path.with_name(u.path.stem + side)
                if sp.exists():
                    text += sp.read_text(encoding="utf-8")
            for k in sorted(research_refs(text)):
                if k in inv.investigations:
                    self.research_units[k].append(u)
        self.cited_by = defaultdict(list)  # normalised section -> [(unit, ref)]
        for u in inv.units.values():
            for ref in u.get("cross_refs", []) or []:
                m = re.match(r"^\w+\s+([\d.]+['´′]?)", ref)
                if m:
                    sec = m.group(1)
                    if ref.lower().startswith(("exercise", "equation")):
                        sec = sec
                    self.cited_by[norm_section(sec.split("-")[0])].append((u, ref))
        self.incorporated_from = defaultdict(list)
        for u in inv.units.values():
            t = (u.get("incorporated_into") or "").strip()
            if t and t not in LINEAGE_SENTINELS:
                self.incorporated_from[t].append(u)

    def page(self, *a, **k) -> Page:
        p = Page(*a, works=self.inv.works, **k)
        self.pages.append(p)
        return p

    # ------------------------------------------------------------------ small renderers

    def wlink(self, wid: str) -> str:
        if wid in self.inv.works:
            return f"[{{w:{wid}}}](@works/{wid}/)"
        return f"{{w:{wid}}}"

    def ulink(self, u: Unit, with_work=False) -> str:
        t = u.title if u.title and u.title != "unknown" else ""
        lab = f"§{u.section}" + (f" {t}" if t else "")
        return (f"{{w:{u.work}}} " if with_work else "") + f"[{lab}](@{u.url})"

    def unit_ref(self, uid: str, exclude: str | None = None) -> str:
        """A unit id as a link if it exists, else plainly marked as not yet recorded."""
        u = self.inv.units.get(uid)
        if u:
            return self.ulink(u, with_work=True)
        work, _, sec = uid.partition(":")
        others = [x for x in self.by_section.get(norm_section(sec), []) if x.work != work and x.id != exclude]
        note = f"`{uid}` (no unit record yet)"
        if others:
            note += "; same section number recorded in " + ", ".join(f"[{{w:{o.work}}} §{o.section}](@{o.url})" for o in sort_units(others))
        return note

    def ilink(self, it: Item, with_work=True) -> str:
        nm = item_name(it)
        pre = f"{{w:{it.unit.work}}} " if with_work else ""
        return f"{pre}[{nm}](@{item_url(it)}) in §{it.unit.section}"

    def concept_link(self, cid: str) -> str:
        c = self.inv.concepts.get(cid)
        if c:
            return f"[{c.label}](@{c.url})"
        return f"`{cid}` (no concept record yet)"

    def standing(self, s) -> str:
        s = (s or "unknown").strip() or "unknown"
        return f"{{st:{s}}}"

    def standing_of(self, u: Unit, key: str) -> str:
        """An assertion's standing where the record gives it only in a trailing comment."""
        c = u.comments.get(key, "")
        m = re.match(r"(observed|provisional|conjecture|unknown)\b", c)
        return m.group(1) if m else ""

    # ------------------------------------------------------------------ build everything

    def build(self):
        self.home()
        for wid in self.work_order:
            self.work_page(self.inv.works[wid])
        for u in sort_units(self.inv.units.values()):
            self.section_page(u)
            if u.exercises:
                self.exercises_page(u)
        self.concepts_index()
        for c in sorted(self.inv.concepts.values(), key=lambda c: c.label.lower()):
            self.concept_page(c)
        self.classifications()
        self.errata()
        self.research()
        self.lineage()
        self.coverage()
        self.sources()
        self.find()
        self.about()
        self.data_page()
        return self.pages

    # ------------------------------------------------------------------ home

    def shelf_groups(self):
        groups = defaultdict(list)
        for wid in self.work_order:
            w = self.inv.works[wid]
            groups[w.volume or "?"].append(w)
        return groups

    def cover_tile(self, p: Page, w: Work) -> str:
        fam = work_family(w.id)
        draft = w.kind == "pre-fascicle"
        n = len(w.units)
        if w.inventoried:
            items = sum(len(u.items) for u in w.units)
            state = f"{n} section record{'s' if n != 1 else ''} · {items} named items"
        else:
            state = "not yet inventoried"
        yr = w.year or ""
        return (
            f'<a class="kf-tile kf-fam-{fam} kf-kind-{w.kind}{" kf-tile--empty" if not w.inventoried else ""}" href="{esc(rel(p.path, w.url))}">'
            f'<span class="kf-tile__kind">{esc(KIND_LABEL[w.kind])}</span>'
            f'<span class="kf-tile__num{" kf-tile__num--draft" if draft else ""}" aria-hidden="true">{esc(w.number)}</span>'
            f'<span class="kf-tile__title">{esc(bare_title(w))}</span>'
            f'<span class="kf-tile__foot"><span class="kf-tile__id">{esc(w.id)}</span>{f" · {esc(yr)}" if yr else ""}</span>'
            f'<span class="kf-tile__state">{esc(state)}</span>'
            "</a>"
        )

    def home(self):
        inv = self.inv
        nunits = len(inv.units)
        nitems = sum(1 for i in inv.items.values() if i.kind != "exercise")
        nex = sum(1 for i in inv.items.values() if i.kind == "exercise")
        p = self.page("", "The Art of Computer Programming: an inventory", "An independent, evidenced inventory of Donald Knuth's The Art of Computer Programming: its volumes, fascicles and pre-fascicles, their sections and named items, concepts, classifications and errata.", kind="home", hide_toc=True, nav_title="Library", extra_meta={"hide_nav": "1"})
        p.raw('<div class="kf-home-head">', None)
        p.h(1, "The Art of Computer Programming: an inventory")
        p.raw(
            '<p class="kf-lede">An independent reference to Donald Knuth\'s volumes, fascicles and drafts: where each section is, what it names, which concepts it treats and how its editions correspond, each entry with its evidence and standing.</p>'
            f'<form class="kf-quickfind" action="{esc(rel(p.path, "find/"))}" method="get" role="search"><label for="kf-q">Find a locator</label><input id="kf-q" name="q" type="search" placeholder="7.2.2.1X, exercise 7.2.2-11, pf5c p.36, dancing links" autocomplete="off"><button type="submit">Find</button></form>'
            f'<p class="kf-counts">{len([w for w in inv.works.values() if w.inventoried])} works with records · {nunits} section records · {nitems} algorithms, programs, theorems, figures and tables · {nex} exercises · {len(inv.concepts)} concepts</p>'
            "</div>",
            "An independent reference to Donald Knuth's volumes, fascicles and preliminary drafts, generated from the inventory's records with evidence and standing.",
        )
        names = {"1": "Volume 1", "2": "Volume 2", "3": "Volume 3", "4": "Volume 4"}
        subj = {"1": "Fundamental Algorithms", "2": "Seminumerical Algorithms", "3": "Sorting and Searching", "4": "Combinatorial Algorithms"}
        groups = self.shelf_groups()
        html = ['<div class="kf-library">']
        md = []
        for vol, ws in sorted(groups.items()):
            wide = len(ws) > 3
            html.append(f'<section class="kf-shelfgroup kf-fam-v{vol}{" kf-shelfgroup--wide" if wide else ""}" aria-labelledby="volume-{vol}"><h2 class="kf-shelfgroup__h" id="volume-{vol}">{esc(names[vol])} <span>{esc(subj.get(vol, ""))}</span></h2>')
            md.append(f"## {names[vol]}: {subj.get(vol, '')}")
            rows = [("volume", "Hardcover"), ("fascicle", "Fascicles"), ("pre-fascicle", "Pre-fascicles · drafts in their own pagination")] if wide else [(None, None)]
            for kind, label in rows:
                sub = [w for w in ws if kind is None or w.kind == kind]
                if not sub:
                    continue
                if label:
                    html.append(f'<p class="kf-shelf-label">{esc(label)}</p>')
                html.append('<div class="kf-shelf">' + "".join(self.cover_tile(p, w) for w in sub) + "</div>")
                md.append("\n".join(f"- [{work_short(w)}: {bare_title(w)}]({SITE_URL}{w.url}) ({w.id}{', ' + w.year if w.year else ''}; {'inventoried' if w.inventoried else 'not yet inventoried'})" for w in sub))
            html.append("</section>")
        html.append("</div>")
        p.raw("".join(html), "\n\n".join(md))
        p.h(2, "Other routes through the material", anchor="routes")
        p.ul([
            "[Concepts](@concepts/): the inventory's own semantic layer, with typed relations and their evidence.",
            "[Classifications](@classifications/): external facets (MSC2020, Wikipedia and others), each with its match strength and standing.",
            "[Lineage](@lineage/): how drafts, fascicles and hardcover volumes correspond, where the records establish it.",
            "[Errata](@errata/): Knuth's published corrections per work, and how far they have been located.",
            "[Coverage](@coverage/): what is inventoried, partly inventoried or not yet started.",
            "[Find](@find/): direct lookup by section, algorithm letter, exercise or page.",
        ], cls="kf-routes")

    # ------------------------------------------------------------------ works

    def work_header(self, p: Page, w: Work, h1: str, sub: str | None = None):
        fam = work_family(w.id)
        series = "The Art of Computer Programming"
        kind = KIND_LABEL[w.kind]
        p.raw(
            f'<div class="kf-masthead kf-fam-{fam} kf-kind-{w.kind}">'
            f'<div class="kf-masthead__num{" kf-masthead__num--draft" if w.kind == "pre-fascicle" else ""}" aria-hidden="true">{esc(w.number)}</div>'
            f'<div class="kf-masthead__text"><p class="kf-masthead__series">{esc(series)} · {esc(kind)} <span class="kf-wid kf-fam-{fam}{" kf-wid--draft" if w.kind == "pre-fascicle" else ""}">{esc(w.id)}</span></p>',
            None,
        )
        p.h(1, h1)
        p.raw((f'<p class="kf-masthead__sub">{p.inline.html(sub)}</p>' if sub else "") + "</div></div>", None)

    def work_page(self, w: Work):
        title = bare_title(w)
        desc = f"{work_short(w)} of The Art of Computer Programming ({w.id}): {title}. " + (f"{len(w.units)} section records with their named items, exercises and sources." if w.inventoried else "Bibliographic record and sources; its sections are not yet inventoried.")
        p = self.page(w.url, f"{work_short(w)}: {title}", desc, kind="work", nav_title=f"{w.id} · {title}", family=work_family(w.id))
        a, b = span_of(w)
        self.work_header(p, w, title, f"{work_short(w)}" + (f" · {w.year}" if w.year else "") + (f" · Sections {a}–{b}" if a and b and a != b else (f" · Section {a}" if a else "")))
        rec = w.record or {}
        pairs = [("Identifier", f"`{w.id}`"), ("Kind", KIND_LABEL[w.kind])]
        if a:
            pairs.append(("Section span", f"{a}–{b}" if b and b != a else a))
        pairs.append(("Title source", f"[`{w.title_source}`]({GITHUB_BLOB}{w.title_source})" if w.title_source else "unknown"))
        for key, label in (("edition_recorded", "Edition read"), ("printed_edition", "Printed edition"), ("front_matter", "Front matter"), ("body_pages", "Body pages"), ("answers_pages", "Answer pages"), ("index_pages", "Index pages"), ("exercises_total", "Exercises (total)"), ("pagination_vs_2005_printing", "Draft vs printed pagination"), ("incorporated_into", "Incorporated into")):
            if key in rec:
                v = str(rec[key])
                if key == "pagination_vs_2005_printing":
                    v = evidence_md(v)
                if w.record_comments.get(key):
                    v += f" — {w.record_comments[key]}"
                pairs.append((label, v))
        if w.kind == "pre-fascicle":
            pairs.append(("Pagination", "this draft's own pages; they are not the published fascicle's or volume's pages"))
        p.meta(pairs)
        if rec.get("notes"):
            p.p(rec["notes"], cls="kf-notes")

        p.h(2, "Contents", anchor="contents")
        if w.units:
            rows = []
            for u in w.units:
                cnt = Counter(i.kind for i in u.items)
                ex = u.get("exercises") or {}
                exc = ex.get("count", "unknown") if isinstance(ex, dict) else "unknown"
                depth = max(0, u.section.count("."))
                title = u.title if u.title != "unknown" else "*title unknown*"
                rows.append([
                    f"[§{u.section}](@{u.url})",
                    f"[{title}](@{u.url})" if u.title != "unknown" else "title not recorded",
                    u.get("pages", "unknown"),
                    str(cnt.get("algorithm", 0) or "–"),
                    str(cnt.get("theorem", 0) or "–"),
                    str(exc),
                    self.standing(u.get("standing")),
                ])
            p.table(["§", "Title", "Pages", "Alg.", "Thm.", "Exercises", "Standing"], rows, cls="kf-table kf-toc", col_cls=["kf-num", "", "kf-num", "kf-num", "kf-num", "kf-num", ""])
            if w.kind == "volume" and all(u.title == "unknown" for u in w.units):
                p.p("These records list the algorithms, programs and theorems that Knuth's *Index to Algorithms and Theorems* names for each section; the sections' titles, page spans and remaining contents are not yet recorded.", cls="kf-caveat")
        else:
            p.p("No section records yet. This page lists what is known about the work from the source register and the coverage surface; its contents will appear here when an inventory investigation records them.", cls="kf-caveat")

        # lineage
        rel_rows = self.work_relations(w)
        if rel_rows:
            p.h(2, "Other editions and drafts", anchor="lineage")
            p.table(["Relation", "Work", "Basis", "Standing"], rel_rows)
            p.p("See the [lineage map](@lineage/) for the whole series.", cls="kf-aside")

        # concepts treated
        cids = []
        for u in w.units:
            for c in (u.get("defines") or []) + (u.get("uses") or []):
                if c not in cids:
                    cids.append(c)
        for c in self.inv.concepts.values():
            for loc in (c.get("defined_in") or []) + (c.get("occurs_in") or []):
                if loc.split(":")[0] == w.id and c.id not in cids:
                    cids.append(c.id)
        if cids:
            p.h(2, "Concepts recorded here", anchor="concepts")
            p.ul([self.concept_link(c) for c in sorted(cids)])

        # errata sources
        errs = [s for s in w.sources if s.get("kind") in ("errata", "errata-tex")]
        if errs:
            p.h(2, "Errata", anchor="errata")
            self.errata_block(p, w)
        # sources
        srcs = [s for s in w.sources if s.get("kind") not in ("errata", "errata-tex")]
        if srcs:
            p.h(2, "Sources", anchor="sources")
            p.table(["Source", "Kind", "Title"], [[f"[{s['id']}](@sources/#{source_anchor(s['id'])})", s["kind"], f"[{s['title']}]({s['url']})"] for s in srcs])
        if w.surface:
            p.h(2, "Declared coverage", anchor="coverage")
            p.meta([("Inventoried", w.surface.get("inventoried")), ("Errata resolved", w.surface.get("errata_resolved")), ("State", w.surface.get("state"))])
            p.p(f"As declared on the project's coverage surface ([`frontier/surface.tsv`]({GITHUB_BLOB}frontier/surface.tsv)); see [coverage](@coverage/).", cls="kf-aside")

    def work_relations(self, w: Work) -> list[list[str]]:
        """Work-level relations, each with its basis; nothing inferred beyond the records."""
        rows = []
        seen = set()
        for u in w.units:
            t = (u.get("incorporated_into") or "").strip()
            if t and t not in LINEAGE_SENTINELS:
                tw = t.split(":")[0]
                key = ("into", tw)
                if key in seen:
                    continue
                seen.add(key)
                rows.append(["incorporated into", self.wlink(tw), f"unit records' `incorporated_into` (e.g. {self.unit_ref(t)})", self.standing(self.standing_of(u, "incorporated_into") or "observed")])
        for tgt, srcs in self.incorporated_from.items():
            if tgt.split(":")[0] == w.id:
                for s in srcs:
                    key = ("from", s.work)
                    if key in seen:
                        continue
                    seen.add(key)
                    rows.append(["incorporates (from draft)", self.wlink(s.work), f"{self.ulink(s, True)} records `incorporated_into = {tgt}`", self.standing(self.standing_of(s, "incorporated_into") or "observed")])
        for e in self.surface_edges():
            if w.id in (e["from"], e["to"]):
                other = e["to"] if e["from"] == w.id else e["from"]
                rows.append([e["rel"] if e["from"] == w.id else e["inv"], self.wlink(other), e["basis"], self.standing(e["standing"])])
        for al in self.inv.alignments:
            if al["kind"] != "draft-alignment":
                continue
            drafts = sorted({r.get("draft") for r in al["rows"] if r.get("draft")})
            if w.id == al["printed"] or w.id in drafts:
                stats = Counter(r.get("verdict") for r in al["rows"])
                basis = f"[errata alignment]({'@lineage/' + al['printed'] + '/'}): {stats.get('exact', 0)} of {len(al['rows'])} printed errata locators found exactly in the drafts"
                if w.id == al["printed"]:
                    for d in drafts:
                        rows.append(["draft material in", self.wlink(d), basis, self.standing("provisional")])
                else:
                    rows.append(["draft of material printed in", self.wlink(al["printed"]), basis, self.standing("provisional")])
        for u in w.units:
            for loc in u.get("toc_locates") or []:
                at = str(loc.get("at", ""))
                m = re.fullmatch(r"(\d[A-Z]?)\.(\d+)", at)
                if m:
                    tw = "v" + m.group(1).lower()
                    key = ("toc", tw)
                    if key in seen:
                        continue
                    seen.add(key)
                    rows.append(["contents page cites pages of", self.wlink(tw), f"{self.ulink(u, True)} `toc_locates` (e.g. §{loc['section']} at {at})", self.standing(u.get("standing"))])
        return rows

    def surface_edges(self):
        """`incorporates fascicles a-b` as declared on the coverage surface."""
        out = []
        for w in self.inv.works.values():
            what = (w.surface or {}).get("what", "")
            m = re.search(r"incorporates fascicles (\d+)\s*-\s*(\d+)", what)
            if m:
                vol = w.volume
                for f in range(int(m.group(1)), int(m.group(2)) + 1):
                    out.append({"from": f"v{vol}f{f}", "to": w.id, "rel": "incorporated into", "inv": "incorporates", "basis": f"coverage surface: “{what}” ([`frontier/surface.tsv`]({GITHUB_BLOB}frontier/surface.tsv))", "standing": "provisional"})
        return out

    # ------------------------------------------------------------------ sections

    def section_page(self, u: Unit):
        inv = self.inv
        w = inv.works[u.work]
        title = u.title if u.title != "unknown" else "(title not recorded)"
        h1 = f"§{u.section} {title}" if u.title != "unknown" else f"§{u.section}"
        cnt = Counter(i.kind for i in u.items)
        bits = [f"{v} {k}{'s' if v != 1 else ''}" for k, v in cnt.items()]
        desc = f"Section {u.section}" + (f", {u.title}," if u.title != "unknown" else "") + f" in {work_short(w)} ({u.work}) of The Art of Computer Programming: " + (", ".join(bits) if bits else "its recorded locators") + ", with sources and standing."
        p = self.page(u.url, f"§{u.section} {u.title if u.title != 'unknown' else ''} · {u.work}".replace("  ", " "), desc, kind="section", nav_title=f"§{u.section} {u.title if u.title != 'unknown' else ''}".strip(), family=work_family(u.work))
        self.work_header(p, w, h1, f"[{work_short(w)}: {bare_title(w)}](@{w.url})" + (f" · {w.year}" if w.year else ""))
        cite = self.citation(u)
        p.raw(f'<p class="kf-cite"><button type="button" class="kf-copy" data-copy="{esc(cite)}">Copy citation</button> <span class="kf-cite__text">{esc(cite)}</span></p>', f"Citation: {cite}")

        pairs = [("Record", f"`{u.id}` ([TOML]({GITHUB_BLOB}{u.path.relative_to(u.path.parents[3])}))"), ("Pages", self.pages_md(u, u.get("pages")))]
        if u.get("exercise_pages"):
            pairs.append(("Exercises", self.pages_md(u, u.get("exercise_pages"))))
        if u.get("answer_pages"):
            pairs.append(("Answers", self.pages_md(u, u.get("answer_pages"))))
        eds = u.get("editions") or []
        if eds:
            pairs.append(("Edition", "; ".join(str(e) for e in eds)))
        pi = u.get("parent", "")
        if pi and pi != u.work:
            pairs.append(("Parent", self.unit_ref(pi, exclude=u.id)))
        inc = (u.get("incorporated_into") or "").strip()
        if inc:
            v = self.unit_ref(inc, exclude=u.id) if inc not in LINEAGE_SENTINELS else LINEAGE_SENTINELS[inc]
            if u.comments.get("incorporated_into"):
                v += f" — {u.comments['incorporated_into']}"
            pairs.append(("Incorporated into", v))
        froms = self.incorporated_from.get(u.id, [])
        if froms:
            pairs.append(("Drafted in", "; ".join(f"{self.ulink(s, True)} {self.standing(self.standing_of(s, 'incorporated_into'))}" for s in froms)))
        if u.comments.get("title"):
            pairs.append(("Title note", u.comments["title"]))
        pairs.append(("Standing", self.standing(u.get("standing"))))
        pairs.append(("Evidence", "; ".join(evidence_md(e) for e in u.get("evidence") or []) or "none recorded"))
        p.meta(pairs)
        if u.get("notes"):
            p.p(u.get("notes"), cls="kf-notes")

        # same section elsewhere
        others = [x for x in self.by_section.get(norm_section(u.section), []) if x.id != u.id]
        if others:
            p.p("Same section number in other works: " + ", ".join(self.ulink(o, True) for o in sort_units(others)) + ". A shared number is a navigation aid, not an established correspondence of pages or items.", cls="kf-aside")

        subs = u.get("subsections") or []
        if subs:
            p.h(2, "Subsections", anchor="subsections")
            rows, ids = [], []
            for s in subs:
                star = s.get("title", "").startswith("*")
                t = s.get("title", "").lstrip("*")
                rows.append([s.get("page", "unknown"), ("‡ " if star else "") + t + (" " if s.get("level", 1) else ""), evidence_md(s.get("evidence", "")) or "–"])
                ids.append(None)
            row_attrs = [f'class="kf-lvl-{s.get("level", 1)}"' for s in subs]
            p.table(["Page", "Heading", "Evidence"], rows, cls="kf-table kf-subs", col_cls=["kf-num", "", "kf-ev"], row_attrs=row_attrs)
            if any(s.get("title", "").startswith("*") for s in subs):
                p.p("‡ marks a heading Knuth stars (material that can be skipped on a first reading).", cls="kf-aside")

        for kind, heading, anchor in (("algorithm", "Algorithms", "algorithms"), ("program", "Programs", "programs"), ("theorem", "Theorems, lemmas and corollaries", "theorems"), ("figure", "Figures", "figures"), ("table", "Tables", "tables")):
            its = [i for i in u.items if i.kind == kind]
            if not its:
                continue
            p.h(2, heading, anchor=anchor)
            rows, ids = [], []
            for it in its:
                d = it.data
                lab = it.label or ""
                nm = item_name(it)
                m = re.match(r"^\S+\s+\S+\s*\((.*)\)$", lab)
                if m and lab.split()[0] == nm.split()[0]:
                    lab = m.group(1)  # "Algorithm X (Exact cover ...)" -> Knuth's title alone
                elif lab.replace("′", "'") == nm.replace("′", "'") or re.fullmatch(r"(Algorithm|Program|Theorem|Lemma|Corollary) [\d.]+\S*", lab):
                    lab = ""
                lab = lab or "–"
                extra = []
                if d.get("region"):
                    extra.append(f"in the {d['region']}")
                if d.get("note"):
                    extra.append(d["note"])
                if d.get("placeholder"):
                    extra.append("placeholder")
                if d.get("program"):
                    extra.append(f"program {d['program']}")
                if d.get("implements"):
                    extra.append(f"implements {d['implements']}")
                cite = self.citation(u, it)
                name = f"[{item_name(it)}](@{item_url(it)})"
                row = [name, lab + (f" ({'; '.join(extra)})" if extra else ""), str(d.get("page", "unknown")).replace("-", "–")]
                if kind == "algorithm":
                    row.append(compact_steps(d.get("steps", "")) or "–")
                row += [self.standing(d.get("standing")) if d.get("standing") else "–", evidence_md(d.get("evidence", "")) or "–"]
                rows.append(row)
                ids.append(it.anchor)
            hdr = ["Item", "Label", "Page"] + (["Steps"] if kind == "algorithm" else []) + ["Standing", "Evidence"]
            cc = ["kf-id", "", "kf-num"] + ([""] if kind == "algorithm" else []) + ["", "kf-ev"]
            attrs = [f'data-cite="{esc(self.citation(u, it))}"' for it in its]
            p.table(hdr, rows, cls="kf-table kf-items", ids=ids, col_cls=cc, row_attrs=attrs)

        ex = u.get("exercises") or {}
        if isinstance(ex, dict) and (ex.get("count") not in (None, "unknown", 0) or u.exercises):
            p.h(2, "Exercises", anchor="exercises")
            pairs = [("Count", str(ex.get("count", "unknown"))), ("Ranges", ", ".join(ex.get("ranges") or []) or None)]
            if ex.get("recommended") is not None:
                pairs.append(("Recommended (Knuth's ▸ marks)", str(ex["recommended"])))
            if ex.get("numbering_gaps") is not None:
                pairs.append(("Numbering gaps", str(ex["numbering_gaps"])))
            if ex.get("research_level"):
                rl = []
                for s in ex["research_level"]:
                    m = re.match(r"(\d+)\s*\[(.*)\]", s)
                    if m:
                        it = inv.items.get(f"{u.id}:ex-{m.group(1)}")
                        rl.append(f"[{m.group(1)}](@{item_url(it)}) [{m.group(2)}]" if it else s)
                    else:
                        rl.append(s)
                pairs.append(("Research-level (rated 40+)", ", ".join(rl)))
            if ex.get("dummies_not_counted") is not None:
                pairs.append(("Dummy exercises not counted", str(ex["dummies_not_counted"])))
            p.meta(pairs)
            if u.exercises:
                p.p(f"Every exercise is listed with its page, rating and answer page on [the exercises page](@{u.url}exercises/).")

        # concepts
        defs, uses = u.get("defines") or [], u.get("uses") or []
        cref = [c for c in self.inv.concepts.values() if u.id in (c.get("defined_in") or []) + (c.get("occurs_in") or [])]
        if defs or uses or cref:
            p.h(2, "Concepts", anchor="concepts")
            pairs = []
            if defs:
                pairs.append(("Defines", ", ".join(self.concept_link(c) for c in defs)))
            if uses:
                pairs.append(("Uses", ", ".join(self.concept_link(c) for c in uses)))
            extra = [c for c in cref if c.id not in defs + uses]
            if extra:
                pairs.append(("Concept records locating it here", ", ".join(self.concept_link(c.id) for c in extra)))
            p.meta(pairs)
            if u.comments.get("defines"):
                p.p(f"Basis of the list: {u.comments['defines']}", cls="kf-aside")

        # cross references
        xr = u.get("cross_refs") or []
        if xr:
            p.h(2, "Knuth's cross-references", anchor="cross-references")
            rows = []
            for r in xr:
                c = resolve_xref(inv, self.by_section, r)
                targets = ", ".join((self.ilink(t) if isinstance(t, Item) else self.ulink(t, True)) for t in c) if c else "not inventoried"
                rows.append([r, targets])
            p.table(["Reference as printed", "Inventoried candidates (by edition)"], rows, cls="kf-table kf-xref")
            p.p("Knuth cites by section number, not by edition; every inventoried edition carrying the number is offered.", cls="kf-aside")

        # backlinks
        back = [(src, ref) for src, ref in self.cited_by.get(norm_section(u.section), []) if src.id != u.id]
        if back:
            p.h(2, "Cited from", anchor="cited-from")
            rows = [[self.ulink(src, True), ref] for src, ref in sorted(back, key=lambda x: (section_key(x[0].section), x[0].work, x[1]))]
            p.table(["Section", "Reference as printed"], rows)

        self.errata_for_unit(p, u)

        # prev / next
        sib = w.units
        i = sib.index(u)
        nav = []
        if i > 0:
            nav.append(f"← [{self.short_unit(sib[i - 1])}](@{sib[i - 1].url})")
        nav.append(f"[{w.id} contents](@{w.url}#contents)")
        if i < len(sib) - 1:
            nav.append(f"[{self.short_unit(sib[i + 1])}](@{sib[i + 1].url}) →")
        p.raw('<nav class="kf-prevnext" aria-label="Sections of this work">' + " ".join(f"<span>{p.inline.html(n)}</span>" for n in nav) + "</nav>", " · ".join(nav))

    def short_unit(self, u: Unit) -> str:
        return f"§{u.section}" + (f" {u.title}" if u.title != "unknown" else "")

    def pages_md(self, u: Unit, pages) -> str:
        if pages in (None, ""):
            return "unknown"
        s = str(pages)
        note = " (draft pagination)" if u.work.startswith("pf") or u.work == "v1f1" else ""
        return ("pp. " if re.search(r"[-–,]", s) else "p. ") + s.replace("-", "–") + note if s != "unknown" else "unknown"

    def citation(self, u: Unit, it: Item | None = None) -> str:
        w = self.inv.works[u.work]
        parts = ["Donald E. Knuth, The Art of Computer Programming", work_short(w)]
        if w.kind == "pre-fascicle":
            parts[-1] += " (draft)"
        parts.append(f"§{u.section}")
        if it is not None:
            parts.append(item_name(it))
            pg = it.data.get("page")
            if pg and pg != "unknown":
                parts.append(f"p. {pg}")
        elif u.get("pages") and u.get("pages") != "unknown":
            parts.append(f"pp. {u.get('pages')}")
        rid = it.id if it else u.id
        url = SITE_URL + (item_url(it) if it else u.url)
        return ", ".join(parts) + f". Inventory record {rid}: {url}"

    def exercises_page(self, u: Unit):
        w = self.inv.works[u.work]
        n = len(u.exercises)
        p = self.page(u.url + "exercises/", f"Exercises of §{u.section} · {u.work}", f"The {n} exercises of Section {u.section} in {work_short(w)} ({u.work}): page, Knuth's rating, recommended marks and answer page for each, as located in the source.", kind="exercises", nav_title="Exercises", family=work_family(u.work))
        self.work_header(p, w, f"Exercises of §{u.section}", self.ulink(u) + f" · {work_short(w)}")
        p.p(f"Locators only: page, rating and answer page. The exercises' text and answers are Knuth's and are not reproduced; read them in [the source](@{u.url}#exercises) cited below. Ratings are Knuth's: the number is difficulty (00 immediate to 50 unsolved research), M marks mathematical and HM higher-mathematical exercises. ▸ marks Knuth's recommended exercises.")
        cols = u.exercise_columns
        has_set = "set" in cols
        rows, ids, attrs = [], [], []
        for it in [i for i in u.items if i.kind == "exercise"]:
            d = it.data
            rec = "▸" if str(d.get("recommended", "")).lower() == "true" else ""
            res = "research" if str(d.get("research_level", "")).lower() == "true" else ""
            lists = ", ".join(x for x in [d.get("knuth_lists", ""), d.get("open_markers", "")] if x)
            row = [f"{rec} [{d.get('n')}](@{item_url(it)})".strip()]
            if has_set:
                row.append(d.get("set", ""))
            row += [d.get("page", "unknown"), f"`{d.get('rating')}`" if d.get("rating") else "–", d.get("answer_page") or "–", " ".join(x for x in [res, lists] if x) or "", self.standing(d.get("standing")), evidence_md(d.get("evidence", ""))]
            rows.append(row)
            ids.append(it.anchor)
            attrs.append(f'data-cite="{esc(self.citation(u, it))}"')
        hdr = ["No."] + (["Set"] if has_set else []) + ["Page", "Rating", "Answer p.", "Marks", "Standing", "Evidence"]
        cc = ["kf-id"] + (["kf-num"] if has_set else []) + ["kf-num", "kf-num", "kf-num", "", "", "kf-ev"]
        if u.semantics:
            exs = [i for i in u.items if i.kind == "exercise"]
            for row, it in zip(rows, exs):
                sem = u.semantics.get(it.id)
                row.insert(1, f"[{', '.join(TASK_LABEL.get(t, t) for t in split_list(sem.get('task'))) or 'unknown'}](#{it.anchor}-about)" if sem else "–")
            hdr.insert(1, "Asks")
            cc.insert(1, "")
        # The search index caps one section's text (64 KiB once the site passes 8,192 search
        # items), so a long exercise list is split under headings of at most EXERCISE_CHUNK rows.
        if len(rows) <= EXERCISE_CHUNK:
            p.table(hdr, rows, cls="kf-table kf-ex", ids=ids, col_cls=cc, row_attrs=attrs)
        else:
            exs = [i for i in u.items if i.kind == "exercise"]
            for k in range(0, len(rows), EXERCISE_CHUNK):
                a, b = exs[k].data.get("n"), exs[min(k + EXERCISE_CHUNK, len(rows)) - 1].data.get("n")
                p.h(2, f"Exercises {a}–{b}", anchor=f"exercises-{k // EXERCISE_CHUNK + 1}")
                p.table(hdr, rows[k:k + EXERCISE_CHUNK], cls="kf-table kf-ex", ids=ids[k:k + EXERCISE_CHUNK], col_cls=cc, row_attrs=attrs[k:k + EXERCISE_CHUNK])
        p.p(f"Sidecar record: [`{u.get('exercises', {}).get('sidecar', '')}`]({GITHUB_BLOB}{u.get('exercises', {}).get('sidecar', '')}).", cls="kf-aside")
        self.exercise_semantics(p, u)

    def exercise_semantics(self, p: Page, u: Unit):
        """What each exercise asks and establishes, from the unit's exercise-semantics sidecar: the
        problem and result in the inventory's own words, typed links to concepts and items, credits
        and errata, each with the row's standing and evidence."""
        if not u.semantics:
            return
        p.h(2, "What the exercises are about", anchor="about")
        p.p(f"From the exercise-semantics record [`{u.semantics_path}`]({GITHUB_BLOB}{u.semantics_path}): what each exercise asks and what its answer establishes, summarised in the inventory's own words with formulas and values stated exactly; the exercises and answers themselves are Knuth's and are not reproduced. A link marked provisional is a reading judgement.", cls="kf-aside")
        site, md = [], []
        for it in [i for i in u.items if i.kind == "exercise"]:
            row = u.semantics.get(it.id)
            if not row:
                continue
            aid = f"{it.anchor}-about"
            task = ", ".join(TASK_LABEL.get(t, t) for t in split_list(row.get("task"))) or "unknown"
            links = [f"{rel_} {self.semantic_target_md(tgt)}" + (" (provisional)" if prov else "") for rel_, tgt, prov in semantic_links(row.get("links"))]
            errs = [self.erratum_ref(e) for e in split_list(row.get("errata"))]
            att = row.get("attribution", "")
            st = (row.get("standing") or "unknown").strip() or "unknown"
            ev = evidence_md(row.get("evidence", ""))
            at = row.get("at", "")
            parts_site = [f'<p class="kf-stmt__text"><a class="kf-stmt__kind" href="#{aid}" title="Link to this exercise\'s summary">exercise {esc(str(it.data.get("n", "")))}</a> <span class="kf-stmt__task">{esc(task)}</span></p>',
                          f'<p class="kf-stmt__text"><strong>Problem.</strong> {statement_html(row.get("problem", "") or "unknown")}</p>',
                          f'<p class="kf-stmt__text"><strong>Result.</strong> {statement_html(row.get("result", "") or "unknown")}</p>']
            meta = []
            if links:
                meta.append("Links: " + "; ".join(links))
            if att and att not in ("none", "unknown"):
                meta.append("Credits: " + att)
            if errs:
                meta.append("Errata: " + ", ".join(errs))
            if at:
                meta.append(f"At `{at}`")
            parts_site.append(f'<p class="kf-stmt__src">{p.inline.html(" · ".join(meta + [self.standing(st)]))}' + (f'<span class="kf-stmt__ev"><span class="kf-detail__label">Evidence:</span> {p.inline.html(ev)}</span>' if ev else "") + "</p>")
            site.append(f'<div class="kf-stmt kf-stmt--exercise" id="{aid}">' + "".join(parts_site) + "</div>")
            md.append(f"- **Exercise {it.data.get('n')}** ({task}; {st}): Problem: {md_text(row.get('problem', '') or 'unknown')} Result: {md_text(row.get('result', '') or 'unknown')}" + "".join(f"\n  {Inline.md(m)}" for m in meta) + (f"\n  Evidence: {Inline.md(ev)}" if ev else ""))
        p.raw('<div class="kf-stmts">' + "".join(site) + "</div>", "\n".join(md))

    # ------------------------------------------------------------------ errata

    def errata_block(self, p: Page, w: Work):
        heads = self.inv.errata_heads
        rows = []
        for s in w.sources:
            if s.get("kind") not in ("errata", "errata-tex"):
                continue
            fn = s["id"]
            h = heads.get(fn)
            cnt = f"{h['total']} entries ({h['counts']['bug']} bugs, {h['counts']['amendment']} amendments, {h['counts']['improvement']} improvements, {h['counts']['plan']} plans); dated {h['first']}–{h['last']}" if h else ("PostScript, not counted" if fn.endswith(".ps.gz") else "")
            vend = f"; vendored copy [`{s['vendored']}`]({GITHUB_BLOB}{s['vendored']})" if s.get("vendored") else ""
            rows.append([f"[{fn}](@sources/#{source_anchor(fn)})", f"[{s['title']}]({s['url']}){vend}", cnt])
        p.table(["Source", "Title", "Entries (heads counted)"], rows)
        mine = [r for r in self.inv.errata_rows if r.get("work") == w.id]
        if mine:
            p.p(f"{len(mine)} structured errata rows are recorded for this work; see [the errata index](@errata/#{w.id}).")
        else:
            p.p("No structured errata rows yet: Knuth's corrections to this work are not yet located, classified and summarised in the inventory. This does not mean the work has no corrections.", cls="kf-caveat")

    def errata_for_unit(self, p: Page, u: Unit):
        rows = [r for r in self.inv.errata_rows if r.get("unit") == u.id]
        al_rows = []
        for al in self.inv.alignments:
            if al["kind"] != "draft-alignment":
                continue
            for r in al["rows"]:
                if r.get("draft") == u.work and norm_section((r.get("zone") or "").split(" ")[0]) == norm_section(u.section):
                    al_rows.append((al, r))
        if not rows and not al_rows:
            return
        p.h(2, "Errata", anchor="errata")
        if rows:
            p.table(["Erratum", "Kind", "Date", "Item", "Nature", "Summary", "Standing"], [[f"{self.erratum_ref(r.get('id', ''))} {r.get('printed_key', '')}", r.get("kind", ""), r.get("date", ""), r.get("item", ""), r.get("nature", ""), r.get("summary", ""), self.standing(r.get("standing"))] for r in rows])
        if al_rows:
            al = al_rows[0][0]
            n_exact = sum(1 for _, r in al_rows if r.get("verdict") == "exact")
            p.p(f"Errata to the printed {self.wlink(al['printed'])} whose locators fall in this section, as matched against this draft by an inventory investigation ({n_exact} of {len(al_rows)} exact). These are heads only (locator and date); the corrections themselves are in Knuth's errata file. Investigation evidence: [`{al['path']}`]({GITHUB_BLOB}{al['path']}).", cls="kf-aside")
            rows = []
            for _, r in al_rows:
                tgt = ""
                if r.get("locator") == "exercise" and r.get("number"):
                    it = self.inv.items.get(f"{u.id}:ex-{r['number']}")
                    if it:
                        tgt = f"[Exercise {r['number']}](@{item_url(it)})"
                rows.append([f"`{r.get('id')}`", r.get("printed_key", ""), r.get("locator", "") + (f" {r.get('number')}" if r.get("number") else ""), tgt or "–", r.get("offset", ""), r.get("verdict", "")])
            p.table(["Erratum", "Printed head", "Locator", "In this draft", "Page offset", "Verdict"], rows, cls="kf-table kf-align")

    def errata(self):
        p = self.page("errata/", "Errata", "Knuth's published errata for each work of The Art of Computer Programming: the sources, how many entries each holds, and how far the inventory has located and resolved them.", kind="errata", nav_title="Errata")
        p.h(1, "Errata")
        p.p("Knuth publishes dated corrections and amendments for every volume and fascicle. The inventory records each as a structured row once it is located in a section and item, classified and summarised in our own words; until then the sources below are pinned but unresolved. Entry counts are of the heads in Knuth's TeX errata files (vendored unmodified), by his four macros; the worked example on page 0.666 that opens each file is excluded.")
        total = sum(h["total"] for h in self.inv.errata_heads.values())
        p.meta([("Structured errata rows", str(len(self.inv.errata_rows)) + (" (none yet)" if not self.inv.errata_rows else "")), ("Entries in the vendored TeX errata files", str(total)), ("Located by investigations (draft alignment and page checks)", str(sum(len(a["rows"]) for a in self.inv.alignments)) + " heads examined; provisional")])
        for wid in self.work_order:
            w = self.inv.works[wid]
            if not any(s.get("kind") in ("errata", "errata-tex") for s in w.sources):
                continue
            p.h(2, f"{work_short(w)}: {clean_title(w)}", anchor=wid)
            self.errata_block(p, w)
            als = [a for a in self.inv.alignments if a["printed"] == wid]
            for a in als:
                stats = Counter(r.get("verdict") for r in a["rows"])
                p.p(f"Located by an investigation: [{len(a['rows'])} heads examined]({'@lineage/' + wid + '/'}) — " + ", ".join(f"{v} {k}" for k, v in stats.most_common()) + ".", cls="kf-aside")
        if self.inv.errata_rows:
            p.h(2, "All structured rows", anchor="rows")
            p.p("Each row locates one of Knuth's errata heads in a section and item, classifies it and summarises it in the inventory's own words, and says which later printing incorporates it; the correction itself is in his errata file. Where is the item the head names, as recorded (a work without section records yet shows the record's locator). Concepts are those the row names. Each row has a permalink (`errata/#err4f2-textxt-114`).", cls="kf-aside")
            # one table per work and errata source, in chunks of at most ERRATA_CHUNK rows, each
            # under its own heading: the search index caps a section's text size (128 KiB)
            groups = {}
            for r in self.inv.errata_rows:
                src = str(r.get('id', '')).rsplit(':', 1)[0]
                groups.setdefault(r.get('work', 'unknown'), {}).setdefault(src, []).append(r)
            chunks = []
            for wid in sorted(groups, key=work_sort_key):
                for src, rs in groups[wid].items():
                    for k in range(0, len(rs), ERRATA_CHUNK):
                        part = f" (rows {k + 1}-{min(k + ERRATA_CHUNK, len(rs))})" if len(rs) > ERRATA_CHUNK else ""
                        anchor = f"rows-{wid}" if not chunks or chunks[-1][0] != wid else erratum_anchor(f"rows-{wid}-{src}-{k // ERRATA_CHUNK + 1}")
                        chunks.append((wid, f"Rows for {wid}: {src}{part}", anchor, rs[k:k + ERRATA_CHUNK]))
            for wid, title, anchor, chunk in chunks:
              trows, ids = [], []
              p.h(3, title, anchor=anchor)
              for r in chunk:
                it = self.inv.items.get(r.get("item", ""))
                u = self.inv.units.get(r.get("unit", ""))
                where = f"[{item_name(it)}](@{item_url(it)})" if it else f"[§{u.section}](@{u.url}) `{r.get('item')}`" if u else (f"`{r.get('item')}`" if r.get("item") not in (None, "", "unknown") else (f"`{r.get('unit')}`" if r.get("unit") not in (None, "", "unknown") else "unknown"))
                inc = r.get("incorporated", "") or "unknown"
                trows.append([f"[`{r.get('id')}`](#{erratum_anchor(r.get('id', ''))}) {r.get('printed_key', '')}", where, f"{r.get('kind', '')}, {r.get('nature', '')}", r.get("date", ""), ", ".join(self.concept_link(x) for x in split_list(r.get("concepts"))) or "–", self.standing(r.get("standing")), f"{r.get('summary', '') or 'unknown'} Incorporated: {inc}."])
                ids.append(erratum_anchor(r.get("id", "")))
              p.table(["Erratum", "Where", "Kind", "Date", "Concepts", "Standing", "Summary"], trows, ids=ids, cls="kf-table kf-errata", detail_col=6)

    # ------------------------------------------------------------------ concepts

    def concepts_index(self):
        cs = sorted(self.inv.concepts.values(), key=lambda c: c.label.lower())
        p = self.page("concepts/", "Concepts", f"The inventory's {len(cs)} concept records: algorithms, data structures, problems, techniques and mathematical objects that the volumes and fascicles define or use, with typed relations and external classifications.", kind="concepts", nav_title="Concepts")
        p.h(1, "Concepts")
        p.p("The inventory's own semantic layer: one record per algorithm, data structure, problem, technique or mathematical object, located in the sections that define or use it and related to other concepts by typed, individually evidenced relations. A concept is not a section: one concept can occur in many works, and a section can treat many concepts.")
        types = Counter(c.get("type", "unknown") for c in cs)
        schemes = Counter(f.get("scheme") for c in cs for f in c.get("facets") or [])
        filt = ['<div class="kf-filter" data-target="kf-concepts" hidden><span class="kf-filter__label">Type</span>']
        filt += [f'<button type="button" data-k="type" data-v="{esc(t)}" aria-pressed="false">{esc(t)} <small>{n}</small></button>' for t, n in sorted(types.items())]
        filt += ['<span class="kf-filter__label">Facet</span>']
        filt += [f'<button type="button" data-k="scheme" data-v="{esc(s)}" aria-pressed="false">{esc(SCHEMES.get(s, (s,))[0])} <small>{n}</small></button>' for s, n in sorted(schemes.items())]
        filt += ['<button type="button" data-k="scheme" data-v="none" aria-pressed="false">no facet</button></div>']
        p.raw("".join(filt))
        rows, attrs = [], []
        for c in cs:
            locs = (c.get("defined_in") or []) + (c.get("occurs_in") or [])
            works = sorted({l.split(":")[0] for l in locs}, key=work_sort_key)
            fac = c.get("facets") or []
            rows.append([f"[{c.label}](@{c.url})", f"{{k:{c.get('type', 'unknown')}}}", " ".join(f"{{w:{x}}}" for x in works) or "–", str(len(c.get("relations") or []) + len(self.incoming.get(c.id, []))), ", ".join(sorted({SCHEMES.get(f.get('scheme'), (f.get('scheme'),))[0] for f in fac})) or "–"])
            attrs.append(f'data-type="{esc(c.get("type", ""))}" data-scheme="{esc(" ".join(sorted({f.get("scheme", "") for f in fac})) or "none")}"')
        p.raw('<div id="kf-concepts">', None)
        p.table(["Concept", "Type", "Located in", "Relations", "Facets"], rows, cls="kf-table kf-concepts", row_attrs=attrs, col_cls=["", "", "", "kf-num", ""])
        p.raw("</div>", None)

    def concept_page(self, c):
        inv = self.inv
        typ = c.get("type", "unknown")
        p = self.page(c.url, c.label, (c.get("summary") or f"Concept record {c.id}.").strip().replace("\n", " ")[:300], kind="concept", nav_title=c.label)
        p.raw(f'<p class="kf-eyebrow">{p.inline.html("{k:" + typ + "}")} concept <code>{esc(c.id)}</code></p>', f"Concept `{c.id}`, type {typ}.")
        p.h(1, c.label)
        if c.get("summary"):
            p.p(c.get("summary").strip(), cls="kf-summary")
        url = SITE_URL + c.url
        cite = f"{c.label}. knuth-fascicles inventory concept {c.id}: {url}"
        p.raw(f'<p class="kf-cite"><button type="button" class="kf-copy" data-copy="{esc(cite)}">Copy citation</button></p>', None)
        pairs = [("Record", f"`{c.id}` ([TOML]({GITHUB_BLOB}inventory/concepts/{c.path.name}))"), ("Type", typ)]
        if c.get("aliases"):
            pairs.append(("Aliases", ", ".join(c.get("aliases"))))
        if c.get("merged_into"):
            pairs.append(("Merged into", self.concept_link(c.get("merged_into"))))
        p.meta(pairs)
        self.content_section(p, c)

        p.h(2, "Where it is treated", anchor="locations")
        rows = []
        for key, label in (("defined_in", "defined"), ("occurs_in", "occurs")):
            for loc in c.get(key) or []:
                rows.append([label, self.unit_ref(loc)])
        for u, how in self.concept_units.get(c.id, []):
            if u.id not in (c.get("defined_in") or []) + (c.get("occurs_in") or []):
                rows.append([f"{how} (unit record)", self.ulink(u, True)])
        if rows:
            p.table(["How", "Section"], rows)
        else:
            p.p("No locations recorded yet.", cls="kf-caveat")

        rels_out = c.get("relations") or []
        rels_in = self.incoming.get(c.id, [])
        if rels_out or rels_in or rows:
            p.h(2, "Neighbourhood", anchor="neighbourhood")
            svg = self.neighbourhood_svg(p, c, rels_out, rels_in)
            p.raw(svg, None)
            trows = []
            for r in rels_out:
                trows.append(["→ " + r.get("rel", ""), self.concept_link(r.get("to", "")), self.standing(r.get("standing")), evidence_md(r.get("evidence", ""))])
            for src, r in rels_in:
                trows.append(["← " + REL_INVERSE.get(r.get("rel", ""), r.get("rel", "") + " (from)"), self.concept_link(src.id), self.standing(r.get("standing")), evidence_md(r.get("evidence", ""))])
            if trows:
                p.table(["Relation", "Concept", "Standing", "Evidence"], trows, cls="kf-table kf-rels", detail_col=3)
                p.p("Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.", cls="kf-aside")

        self.concept_exercises(p, c)
        self.concept_errata(p, c)
        self.concept_research_section(p, c)

        fac = c.get("facets") or []
        p.h(2, "Classifications", anchor="classifications")
        if fac:
            rows = []
            for f in fac:
                sc = f.get("scheme", "")
                code = f.get("code", "")
                u = external_url(sc, code, f.get("standing", ""))
                code_md = f"[`{code}`]({u})" if u else f"`{code}`"
                lab = self.code_label(sc, code)
                if lab:
                    code_md += f" {lab}"
                rows.append([f"[{SCHEMES.get(sc, (sc,))[0]}](@classifications/{sc}/)", code_md, MATCH_LABEL.get(f.get("match", ""), f.get("match", "")), self.standing(f.get("standing")), evidence_md(f.get("evidence", ""))])
            p.table(["Scheme", "Code", "Match", "Standing", "Evidence"], rows, cls="kf-table kf-facets", col_cls=["kf-id", "kf-id", "", "", "kf-ev"], detail_col=4)
            if any(f.get("standing") != "observed" for f in fac):
                p.p("A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.", cls="kf-aside")
        else:
            p.p("No external classifications recorded yet.", cls="kf-caveat")

    def code_label(self, scheme: str, code: str) -> str:
        """The pinned vocabulary's label for a code (inventory/vocabularies/<scheme>/codes.tsv), or ''."""
        return (self.inv.vocabularies.get(scheme) or {}).get(code, "")

    def semantic_target_md(self, tgt: str) -> str:
        """An exercise-semantics link target: a concept, an item of a unit, a named notion with no
        concept record yet (`term:`), or a reference as printed."""
        if tgt in self.inv.concepts:
            return self.concept_link(tgt)
        if tgt.startswith("term:"):
            return f"{tgt[5:].replace('-', ' ')} (no concept record yet)"
        if tgt.startswith("printed:"):
            return f"“{tgt[8:]}” (as printed)"
        it = self.inv.items.get(tgt)
        if it:
            return f"[{item_name(it)}](@{item_url(it)})"
        return f"`{tgt}` (no record yet)"

    def erratum_ref(self, eid: str) -> str:
        if eid in self.errata_by_id:
            return f"[`{eid}`](@errata/#{erratum_anchor(eid)})"
        return f"`{eid}` (no structured row yet)"

    def concept_exercises(self, p: Page, c):
        """Exercises whose semantic sidecar rows link to this concept."""
        rows = self.exercises_by_concept.get(c.id, [])
        if not rows:
            return
        p.h(2, "Exercises", anchor="exercises")
        p.p("Exercises that the inventory's exercise-semantics records link to this concept, with what each asks. Problems and results are summarised on the exercise pages, in the inventory's own words.", cls="kf-aside")
        trows = []
        for it, rel_, prov, row in sorted(rows, key=lambda x: (work_sort_key(x[0].unit.work), x[0].unit.sort_key, int(x[0].data.get("n") or 0) if str(x[0].data.get("n") or "").isdigit() else 0)):
            st = "provisional" if prov else row.get("standing")
            trows.append([f"{{w:{it.unit.work}}} [§{it.unit.section} exercise {it.data.get('n')}](@{it.unit.url}exercises/#{it.anchor}-about)", rel_, ", ".join(TASK_LABEL.get(t, t) for t in split_list(row.get("task"))) or "unknown", self.standing(st)])
        p.table(["Exercise", "Link", "Task", "Standing"], trows)

    def concept_errata(self, p: Page, c):
        """Structured errata rows whose `concepts` name this concept."""
        rows = self.errata_by_concept.get(c.id, [])
        if not rows:
            return
        p.h(2, "Errata", anchor="errata")
        p.p("Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.", cls="kf-aside")
        p.table(["Erratum", "Work", "Where", "Nature", "Summary", "Standing"], [[self.erratum_ref(r.get("id", "")), self.wlink(r.get("work", "")), f"p. {r.get('page', '?')}, {r.get('location', '')}", r.get("nature", ""), r.get("summary", ""), self.standing(r.get("standing"))] for r in rows], detail_col=4)

    def concept_research_section(self, p: Page, c):
        keys = self.concept_research.get(c.id, [])
        if not keys:
            return
        p.h(2, "Research", anchor="research")
        p.p("Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.", cls="kf-aside")
        rows = []
        for k in keys:
            i = self.inv.investigations[k]
            kinds = Counter(f.get("kind", "") for f in i.findings)
            rows.append([f"[{investigation_title(i.title)}](@{i.url})", f"`{i.path}`", ", ".join(f"{n} {kd}" for kd, n in kinds.most_common()) or "–", str(len(i.tools)) if i.tools else "–"])
        p.table(["Investigation", "Record", "Findings", "Tools"], rows)

    def research(self):
        invs = sorted(self.inv.investigations.values(), key=lambda i: (i.programme or "~", i.slug))
        nf = sum(len(i.findings) for i in invs)
        p = self.page("research/", "Research", f"The inventory's {len(invs)} investigations: their recorded findings ({nf}), executed checks and tools, and the records that cite them. Independent research, kept apart from Knuth's text and the canonical records.", kind="research", nav_title="Research")
        p.h(1, "Research")
        p.p("The canonical records cite the investigations that established them. Each investigation keeps an append-only log, a findings table and, often, executable tools that recompute or check what the records state. Those working records are shown here as they are: independent research with their own kinds of finding, not records of Knuth's text and not classifications. A finding is not a canonical assertion until a record adopts it with a standing.")
        p.meta([("Investigations", str(len(invs))), ("Recorded findings", str(nf)), ("Tool files", str(sum(len(i.tools) for i in invs))), ("Cited by concept records", str(sum(1 for i in invs if self.research_concepts.get(i.key))))])
        for prog in sorted({i.programme for i in invs}, key=lambda x: (x == "", x)):
            group = [i for i in invs if i.programme == prog]
            root = group[0].root
            p.h(2, prog or f"research/{root}/", anchor=f"programme-{prog or root}")
            rows = []
            for i in group:
                kinds = Counter(f.get("kind", "") for f in i.findings)
                rows.append([f"[{investigation_title(i.title)}](@{i.url})", ", ".join(f"{n} {kd}" for kd, n in kinds.most_common()) or "–", str(len(i.tools)) if i.tools else "–", str(len(self.research_concepts.get(i.key, []))) if self.research_concepts.get(i.key) else "–"])
            p.table(["Investigation", "Findings", "Tools", "Concepts citing"], rows, col_cls=["", "", "kf-num", "kf-num"])
        for i in invs:
            self.investigation_page(i)

    def investigation_page(self, i):
        title = investigation_title(i.title)
        p = self.page(i.url, title, f"Investigation {i.path} of the knuth-fascicles inventory: {len(i.findings)} recorded findings, {len(i.tools)} tool files, and the records that cite it. Independent research, not a canonical record.", kind="investigation", nav_title=title)
        p.raw(f'<p class="kf-eyebrow">investigation <code>{esc(i.path)}</code></p>', f"Investigation `{i.path}`.")
        p.h(1, title)
        pairs = [("Record", f"[`{i.path}`]({REPO_URL}/tree/master/{i.path})"), ("Programme", f"`{i.programme}`" if i.programme else "unknown")]
        if i.log:
            pairs.append(("Log", f"[`{i.log}`]({GITHUB_BLOB}{i.log})"))
        pairs.append(("Data files", str(i.data_files)))
        p.meta(pairs)
        p.p("An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.", cls="kf-caveat")
        cs = self.research_concepts.get(i.key, [])
        us = self.research_units.get(i.key, [])
        if cs or us:
            p.h(2, "Records that cite it", anchor="cited-by")
            if cs:
                p.p("Concepts: " + ", ".join(f"[{c.label}](@{c.url})" for c in sorted(cs, key=lambda c: c.label.lower())) + ".")
            if us:
                p.p("Sections: " + ", ".join(self.ulink(u, True) for u in sort_units(us)) + ".")
        if i.findings:
            p.h(2, "Findings", anchor="findings")
            p.p(FINDING_KINDS_NOTE + f" From [`{i.path}findings.tsv`]({GITHUB_BLOB}{i.path}findings.tsv); each row has a permalink (`#finding-1`).", cls="kf-aside")
            rows, ids = [], []
            for n, f in enumerate(i.findings, 1):
                ass = (f.get("assumptions") or "").strip()
                rows.append([f"[{n}](#finding-{n})", f.get("kind", "") or "unknown", f.get("statement", "") or "unknown", evidence_md(f.get("evidence", "")) + (f" — Assumes: {ass}" if ass and ass not in ("none", "-") else "")])
                ids.append(f"finding-{n}")
            p.table(["No.", "Kind", "Finding", "Evidence"], rows, ids=ids, cls="kf-table kf-findings", col_cls=["kf-num", "", "", "kf-ev"], detail_col=3)
        if i.tools:
            p.h(2, "Tools", anchor="tools")
            p.p("Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.", cls="kf-aside")
            p.raw("<ul>" + "".join(f'<li><a href="{GITHUB_BLOB}{esc(t)}" rel="noopener"><code>{esc(t[len(i.path):])}</code></a></li>' for t in i.tools) + "</ul>", "\n".join(f"- [`{t[len(i.path):]}`]({GITHUB_BLOB}{t})" for t in i.tools))

    def at_md(self, at: str) -> str:
        """A statement's page locator (`pf5c:p37`) in inline notation: the work, the section whose
        recorded pages contain it (text, exercises or answers) and the page, with draft
        pagination labelled. A locator the records cannot place stays as written."""
        work, _, pg = str(at or "").partition(":")
        m = re.fullmatch(r"p(\d+)", pg)
        if not work or not m:
            return f"`{at}`" if at else "unknown"
        page = int(m.group(1))
        draft = " (draft pagination)" if work.startswith("pf") or work == "v1f1" else ""
        wpart = f"[{{w:{work}}}](@works/{work}/)" if work in self.inv.works else f"{{w:{work}}}"
        for u in sort_units([u for u in self.inv.units.values() if u.work == work]):
            for key, part in (("pages", ""), ("exercise_pages", ", exercises"), ("answer_pages", ", answers")):
                if page_in(u.get(key), page):
                    target = u.url + ("exercises/" if key != "pages" and u.exercises else "")
                    return f"{wpart} [§{u.section}{part}](@{target}), p. {page}{draft}"
        return f"{wpart} p. {page}{draft}"

    def content_section(self, p: Page, c):
        """The concept's content statements, grouped by what they answer, each with its locator,
        standing and evidence. The HTML typesets the notation; the Markdown copy keeps the record's
        text exactly."""
        content = c.get("content") or []
        if not content:
            return
        anchors = statement_anchors(content)
        p.h(2, "Content", anchor="content")
        p.p("Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.", cls="kf-aside")
        groups = [(t, a, ks) for t, a, ks in CONTENT_GROUPS]
        extra = sorted({e.get("kind", "") for e in content} - CONTENT_KINDS)
        if extra:
            groups.append(("Other statements", "other", extra))
        for title, anchor, kinds in groups:
            idx = [i for i, e in enumerate(content) if e.get("kind") in kinds]
            idx.sort(key=lambda i: (kinds.index(content[i].get("kind")), i))
            if not idx:
                continue
            p.h(3, title, anchor=f"content-{anchor}")
            site, md = [], []
            for i in idx:
                e = content[i]
                kind = e.get("kind", "")
                loc = self.at_md(e.get("at", ""))
                st = (e.get("standing") or "unknown").strip() or "unknown"
                ev = evidence_md(e.get("evidence", ""))
                site.append(
                    f'<div class="kf-stmt kf-stmt--{esc(kind)}" id="{anchors[i]}">'
                    f'<p class="kf-stmt__text"><a class="kf-stmt__kind" href="#{anchors[i]}" title="Link to this statement">{esc(kind)}</a> {statement_html(e.get("text", ""))}</p>'
                    f'<p class="kf-stmt__src">{p.inline.html(loc)} · {p.inline.html(self.standing(st))}'
                    + (f'<span class="kf-stmt__ev"><span class="kf-detail__label">Evidence:</span> {p.inline.html(ev)}</span>' if ev else "")
                    + "</p></div>"
                )
                md.append(f"- **{kind}** ({Inline.md(loc)}; {st}): {md_text(e.get('text', ''))}" + (f"\n  Evidence: {Inline.md(ev)}" if ev else ""))
            p.raw('<div class="kf-stmts">' + "".join(site) + "</div>", "\n".join(md))

    def neighbourhood_svg(self, p: Page, c, rels_out, rels_in) -> str:
        nodes = []  # (label, href, rel label, direction, standing, shape)
        for r in rels_out:
            t = self.inv.concepts.get(r.get("to"))
            nodes.append((t.label if t else r.get("to"), (t.url if t else None), r.get("rel", ""), "out", r.get("standing", ""), "concept"))
        for src, r in rels_in:
            nodes.append((src.label, src.url, r.get("rel", ""), "in", r.get("standing", ""), "concept"))
        for key in ("defined_in", "occurs_in"):
            for loc in c.get(key) or []:
                u = self.inv.units.get(loc)
                nodes.append((f"{loc.split(':')[0]} §{loc.split(':', 1)[1] if ':' in loc else loc}", u.url if u else None, "defined in" if key == "defined_in" else "occurs in", "out", "observed" if u else "unknown", "section"))
        nodes = nodes[:14]
        W, H = 760, (420 if len(nodes) > 8 else 360 if len(nodes) > 5 else 280)
        cx, cy = W / 2, H / 2
        rx, ry = W / 2 - 80, H / 2 - 28
        parts = [f'<figure class="kf-atlas"><svg viewBox="0 0 {W} {H}" role="img" aria-labelledby="atlas-t atlas-d" xmlns="http://www.w3.org/2000/svg">']
        parts.append(f'<title id="atlas-t">Local neighbourhood of {esc(c.label)}</title><desc id="atlas-d">{len(nodes)} recorded relations and locations around {esc(c.label)}; the same relations are listed in the table below.</desc>')
        parts.append('<defs><marker id="kf-arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" class="kf-atlas__arrow"/></marker></defs>')
        n = max(1, len(nodes))
        for i, (lab, href, rl, d, st, shape) in enumerate(nodes):
            ang = -math.pi / 2 + 2 * math.pi * i / n
            x, y = cx + rx * math.cos(ang), cy + ry * math.sin(ang)
            # edge from centre box boundary to node
            sx, sy = cx + 70 * math.cos(ang), cy + 18 * math.sin(ang)
            ex, ey = x - 60 * math.cos(ang), y - 14 * math.sin(ang)
            dash = "" if st == "observed" else ' stroke-dasharray="5 4"'
            if d == "out":
                parts.append(f'<line x1="{sx:.0f}" y1="{sy:.0f}" x2="{ex:.0f}" y2="{ey:.0f}" class="kf-atlas__edge kf-atlas__edge--{esc(st or "unknown")}"{dash} marker-end="url(#kf-arr)"/>')
            else:
                parts.append(f'<line x1="{ex:.0f}" y1="{ey:.0f}" x2="{sx:.0f}" y2="{sy:.0f}" class="kf-atlas__edge kf-atlas__edge--{esc(st or "unknown")}"{dash} marker-end="url(#kf-arr)"/>')
            mx, my = (sx + ex) / 2, (sy + ey) / 2
            parts.append(f'<text x="{mx:.0f}" y="{my - 4:.0f}" class="kf-atlas__rel" text-anchor="middle">{esc(rl)}</text>')
            short = re.sub(r"\s*\(.*\)$", "", lab) if lab.startswith(("Algorithm", "Program")) else lab
            short = short if len(short) <= 24 else short[:22] + "…"
            cls = "kf-atlas__node kf-atlas__node--" + shape
            label = f'<text x="{x:.0f}" y="{y + 4:.0f}" text-anchor="middle" class="kf-atlas__label">{esc(short)}</text>'
            box = f'<rect x="{x - 64:.0f}" y="{y - 13:.0f}" width="128" height="26" rx="{2 if shape == "section" else 13}" class="{cls}"/>'
            if href:
                parts.append(f'<a href="{esc(rel(p.path, href))}"><title>{esc(lab)} ({esc(rl)}, {esc(st or "unknown")})</title>{box}{label}</a>')
            else:
                parts.append(f'<g class="kf-atlas__missing"><title>{esc(lab)}: no record yet</title>{box}{label}</g>')
        clab = c.label if len(c.label) <= 34 else c.label[:32] + "…"
        parts.append(f'<rect x="{cx - 80:.0f}" y="{cy - 18:.0f}" width="160" height="36" rx="18" class="kf-atlas__centre"/><text x="{cx:.0f}" y="{cy + 5:.0f}" text-anchor="middle" class="kf-atlas__clabel">{esc(clab)}</text>')
        parts.append("</svg><figcaption>Recorded relations only, labelled by type; arrows point from subject to object; dashed edges are provisional; square nodes are sections. Select a node to go to its record.</figcaption></figure>")
        return "".join(parts)

    # ------------------------------------------------------------------ classifications

    def classifications(self):
        by = defaultdict(list)
        for c in self.inv.concepts.values():
            for f in c.get("facets") or []:
                by[f.get("scheme", "")].append((c, f))
        p = self.page("classifications/", "Classifications", "External classifications of the inventory's concepts, by scheme: MSC2020, ACM CCS, OEIS, Wikidata, Wikipedia and others, each mapping with its match strength and standing.", kind="classifications", nav_title="Classifications")
        p.h(1, "Classifications")
        p.p("External vocabularies give overlapping views of the same concepts. They are not interchangeable: a subject classification, a sequence index, an entity graph and an encyclopedia each say something different. Every mapping records a SKOS match strength (an MSC class is usually *broader* than a Knuth concept, never identical to it) and a standing. Knuth's own organisation stays the primary structure: these facets are routes back into it.")
        rows = []
        for key, (name, what, _) in SCHEMES.items():
            maps = by.get(key, [])
            st = Counter(f.get("standing") for _, f in maps)
            rows.append([f"[{name}](@classifications/{key}/)" if maps else name, what, str(len(maps)), str(len({f.get('code') for _, f in maps})), ", ".join(f"{v} {k}" for k, v in st.items()) or "–"])
        p.table(["Scheme", "What it is", "Mappings", "Codes", "Standing"], rows)
        for key, maps in by.items():
            name, what, _ = SCHEMES.get(key, (key, "", r"\S+"))
            q = self.page(f"classifications/{key}/", f"{name}", f"The inventory's concepts mapped to {name}, grouped by code, with match strength, standing and evidence for each mapping.", kind="scheme", nav_title=name)
            q.h(1, name)
            q.p(what)
            codes = defaultdict(list)
            for c, f in maps:
                codes[f.get("code", "")].append((c, f))
            for code in sorted(codes):
                u = external_url(key, code, "provisional")
                anchor = "code-" + re.sub(r"[^A-Za-z0-9]+", "-", code).strip("-").lower()
                lab = self.code_label(key, code)
                q.h(2, f"{code} {lab}" if lab else code, anchor=anchor)
                if u:
                    q.p(f"Authority entry: [{u}]({u})" + (f"; label from the pinned vocabulary [`inventory/vocabularies/{key}/codes.tsv`]({GITHUB_BLOB}inventory/vocabularies/{key}/codes.tsv)" if lab else ""), cls="kf-aside")
                q.table(["Concept", "Type", "Match", "Standing", "Evidence"], [[f"[{c.label}](@{c.url})", f"{{k:{c.get('type', '')}}}", MATCH_LABEL.get(f.get("match", ""), f.get("match", "")), self.standing(f.get("standing")), evidence_md(f.get("evidence", ""))] for c, f in sorted(codes[code], key=lambda x: x[0].label.lower())], detail_col=4)
            q.p("No label is shown for a code unless the inventory records one from the authority's pinned file" + (f" ([`inventory/vocabularies/{key}/`]({GITHUB_BLOB}inventory/vocabularies/{key}/README.md)); a code without a label there is not in that file's list of codes the inventory uses." if key in self.inv.vocabularies else "; none is pinned yet for this scheme."), cls="kf-aside")

    # ------------------------------------------------------------------ lineage

    def lineage(self):
        p = self.page("lineage/", "Lineage", "How Knuth's preliminary drafts, published fascicles and hardcover volumes correspond: a map of the series generated from the inventory's recorded relations, with the evidence and standing of each.", kind="lineage", nav_title="Lineage", hide_toc=True)
        p.h(1, "Lineage of the texts")
        p.p("Knuth publishes Volume 4 in stages: drafts on his website (pre-fascicles), paperback fascicles, then hardcover volumes that incorporate them. Pages, exercise numbers and wording change between stages, so the inventory keeps each as its own work and records correspondences separately, each with its basis. The map arranges works by Knuth's section numbering; vertical alignment shows only that works share section numbers. Lines are drawn only where a record states a relation.")
        p.raw(self.lineage_svg(p), None)
        p.h(2, "Recorded relations", anchor="relations")
        rows = []
        for e in self.lineage_edges():
            rows.append([self.wlink(e["from"]), e["rel"], self.wlink(e["to"]), e["basis"], self.standing(e["standing"])])
        p.table(["From", "Relation", "To", "Basis", "Standing"], rows, detail_col=3)
        p.h(2, "Works by section span", anchor="spans")
        rows = []
        for wid in self.work_order:
            w = self.inv.works[wid]
            a, b = span_of(w)
            rows.append([self.wlink(wid), KIND_LABEL[w.kind], clean_title(w), (f"{a}–{b}" if a and b and a != b else (a or "unknown")), w.year or "unknown", "inventoried" if w.inventoried else "not yet"])
        p.table(["Work", "Kind", "Title", "Sections", "Year", "Records"], rows)
        for al in self.inv.alignments:
            self.alignment_page(al)

    def lineage_edges(self):
        edges = []
        seen = set()
        for u in self.inv.units.values():
            t = (u.get("incorporated_into") or "").strip()
            if t and t not in LINEAGE_SENTINELS:
                k = (u.work, t.split(":")[0], "inc")
                st = self.standing_of(u, "incorporated_into") or "observed"
                edges.append({"from": u.work, "to": t.split(":")[0], "rel": f"§{u.section} incorporated into §{t.split(':', 1)[1]}", "basis": f"{self.ulink(u, True)}: {u.comments.get('incorporated_into', 'unit record')}", "standing": st, "kind": "incorporated"})
        for e in self.surface_edges():
            edges.append({**e, "kind": "surface"})
        for al in self.inv.alignments:
            if al["kind"] == "draft-alignment":
                drafts = Counter(r.get("draft") for r in al["rows"] if r.get("draft"))
                for d, n in drafts.items():
                    ex = sum(1 for r in al["rows"] if r.get("draft") == d and r.get("verdict") == "exact")
                    edges.append({"from": d, "to": al["printed"], "rel": "draft of material printed in", "basis": f"[errata alignment](@lineage/{al['printed']}/): {ex} of {n} printed errata locators in this draft's zone found exactly", "standing": "provisional", "kind": "alignment"})
        for u in self.inv.units.values():
            locs = [l for l in u.get("toc_locates") or [] if re.fullmatch(r"\d[A-Z]?\.\d+", str(l.get("at", "")))]
            for tw in sorted({"v" + str(l["at"]).split(".")[0].lower() for l in locs}):
                k = (u.work, tw)
                if k in seen:
                    continue
                seen.add(k)
                mine = [l for l in locs if "v" + str(l["at"]).split(".")[0].lower() == tw]
                edges.append({"from": u.work, "to": tw, "rel": "contents page cites its pages", "basis": f"{self.ulink(u, True)} `toc_locates`: " + ", ".join(f"§{l['section']} at {l['at']}" for l in mine), "standing": u.get("standing", "observed"), "kind": "toc"})
        return edges

    def lineage_svg(self, p: Page) -> str:
        works = [self.inv.works[w] for w in self.work_order if self.inv.works[w].volume == "4"]

        def key(sec):
            # the unnumbered Mathematical Preliminaries Redux opens Volume 4B's material
            # (pf5a's records); placed just before 7.2.2 on the map, an arrangement only
            return section_key("7.2.2")[:-1] + ((-1, 0),) if not sec[:1].isdigit() else section_key(sec)

        spans = {w.id: span_of(w) for w in works}
        cols = sorted({a for a, _ in spans.values() if a}, key=key)
        col = {s: i for i, s in enumerate(cols)}

        def cover(w, a, b):
            c0 = col[a]
            c1 = c0
            for s, i in col.items():
                inside = key(a) <= key(s) <= key(b or a)
                # a hardcover or fascicle span "7-7.2.1" covers 7.2.1's subsections too
                if w.kind != "pre-fascicle" and b and norm_section(s).startswith(norm_section(b) + "."):
                    inside = True
                if inside:
                    c1 = max(c1, i)
            return c0, c1

        CW, X0, BOX, GAP = 42, 92, 26, 6
        lanes = {"pre-fascicle": [], "fascicle": [], "volume": []}
        place = {}
        for w in works:
            a, b = spans[w.id]
            if a not in col:
                continue
            c0, c1 = cover(w, a, b)
            ls = lanes[w.kind]
            lane = next((i for i, occ in enumerate(ls) if all(c1 < o0 or c0 > o1 for o0, o1 in occ)), None)
            if lane is None:
                ls.append([])
                lane = len(ls) - 1
            ls[lane].append((c0, c1))
            place[w.id] = (w, c0, c1, lane)
        bands, y = {}, 44
        for kind, label in (("pre-fascicle", "Drafts"), ("fascicle", "Fascicles"), ("volume", "Volumes")):
            n = max(1, len(lanes[kind]))
            bands[kind] = (label, y, n)
            y += n * (BOX + GAP) + 46
        W, H = X0 + CW * len(cols) + 12, y - 30
        parts = [f'<figure class="kf-map"><div class="kf-map__scroll" tabindex="0" role="region" aria-label="Lineage map, scrollable"><svg viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="map-t map-d" xmlns="http://www.w3.org/2000/svg"><title id="map-t">Lineage of Volume 4: drafts, fascicles and volumes by section</title><desc id="map-d">Works placed by their section numbers; lines show recorded relations only. The relations table below lists the same information.</desc>']
        parts.append('<defs><marker id="kf-arr2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" class="kf-atlas__arrow"/></marker></defs>')
        for s_, i in col.items():
            x = X0 + CW * i + CW / 2
            parts.append(f'<text x="{x:.0f}" y="24" class="kf-map__axis" text-anchor="middle">{esc(s_.upper() if not s_[:1].isdigit() else s_)}</text>')
        for kind, (label, by, n) in bands.items():
            parts.append(f'<text x="6" y="{by + 17}" class="kf-map__band">{esc(label)}</text><line x1="{X0 - 6}" x2="{W - 6}" y1="{by + n * (BOX + GAP) + 8}" y2="{by + n * (BOX + GAP) + 8}" class="kf-map__rule"/>')
        pos = {}
        for wid, (w, c0, c1, lane) in place.items():
            _, by, _ = bands[w.kind]
            x = X0 + CW * c0 + 3
            wd = CW * (c1 - c0 + 1) - 6
            yy = by + lane * (BOX + GAP)
            fam = work_family(w.id)
            cls = f"kf-map__work kf-fam-{fam} kf-kind-{w.kind}" + (" kf-map__work--empty" if not w.inventoried else "")
            pos[wid] = (x + wd / 2, yy, yy + BOX)
            parts.append(f'<a href="{esc(rel(p.path, w.url))}"><title>{esc(work_short(w))}: {esc(bare_title(w))}{"" if w.inventoried else " (not yet inventoried)"}</title><rect x="{x:.0f}" y="{yy}" width="{wd:.0f}" height="{BOX}" rx="1" class="{cls}"/><text x="{x + wd / 2:.0f}" y="{yy + 18}" text-anchor="middle" class="kf-map__label kf-fam-{fam}{" kf-map__label--empty" if not w.inventoried else ""}">{esc(w.number)}</text></a>')
        drawn = set()
        for e in self.lineage_edges():
            if e["from"] in pos and e["to"] in pos and (e["from"], e["to"]) not in drawn:
                drawn.add((e["from"], e["to"]))
                x1, _, y1 = pos[e["from"]]
                x2, y2, _ = pos[e["to"]]
                dash = "" if e["standing"] == "observed" else ' stroke-dasharray="4 3"'
                parts.append(f'<path d="M{x1:.0f},{y1} C{x1:.0f},{(y1 + y2) / 2:.0f} {x2:.0f},{(y1 + y2) / 2:.0f} {x2:.0f},{y2 - 2}" class="kf-map__edge kf-map__edge--{e["kind"]}"{dash} marker-end="url(#kf-arr2)"><title>{esc(e["from"])} → {esc(e["to"])}: {esc(re.sub(r"[\[\]`*{}]|\(@?[^)]*\)", "", e["rel"]))} ({esc(e["standing"])})</title></path>')
        parts.append('</svg></div><figcaption>Volume 4 and its drafts, placed by section number (an arrangement, not a relation; MPR, the unnumbered opening of Volume 4B, sits before 7.2.2). Filled boxes are printed fascicles and volumes, unfilled dashed boxes are drafts; faint boxes have no section records yet. Lines are recorded relations, dashed where provisional: <span class="kf-key kf-key--inc">a draft\'s stated destination</span>, <span class="kf-key kf-key--surface">fascicles a volume incorporates (coverage surface)</span>, <span class="kf-key kf-key--align">errata alignments</span> and <span class="kf-key kf-key--toc">contents pages citing a volume\'s pages</span>. Volumes 1–3 and Volume 1 Fascicle 1 are in the tables below.</figcaption></figure>')
        return "".join(parts)

    def alignment_page(self, al):
        wid = al["printed"]
        w = self.inv.works.get(wid)
        name = work_short(w) if w else wid
        if al["kind"] == "draft-alignment":
            title = f"Errata of {name} located in its drafts"
            desc = f"Each errata head of the printed {name} ({wid}) matched against the freely available drafts: printed page, locator, draft, page offset and verdict, from an inventory investigation."
        else:
            title = f"Errata of {name} checked against the draft's pages"
            desc = f"Each errata head of {name} ({wid}) checked against the pages of the freely available draft: whether the printed locator falls at the same page and item."
        p = self.page(f"lineage/{wid}/", title, desc, kind="alignment", nav_title=f"{wid} errata alignment")
        p.h(1, title)
        stats = Counter(r.get("verdict") for r in al["rows"])
        p.p(f"An inventory investigation's working table ([`{al['path']}`]({GITHUB_BLOB}{al['path']})), shown as evidence with provisional standing: it tests whether locators in Knuth's errata for the printed work fall at the same place in the draft. A verdict of `exact` is evidence that the draft's pagination agrees at that locator; it does not establish agreement elsewhere. Heads only: Knuth's corrections are in his errata file.")
        p.meta([("Rows", str(len(al["rows"]))), ("Verdicts", ", ".join(f"{v} `{k}`" for k, v in stats.most_common()))])
        cols = [c for c in al["columns"]]
        rows = []
        for r in al["rows"]:
            row = []
            for ccol in cols:
                v = r.get(ccol, "")
                if ccol == "draft" and v in self.inv.works:
                    v = self.wlink(v)
                elif ccol == "id":
                    v = f"`{v}`"
                row.append(v)
            rows.append(row)
        p.table(cols, rows, cls="kf-table kf-align")

    # ------------------------------------------------------------------ coverage

    def coverage(self):
        p = self.page("coverage/", "Coverage", "What the inventory covers so far, work by work: section records, named items, exercises, concept links and errata, with the declared coverage of each work and what is not yet started.", kind="coverage", nav_title="Coverage", hide_toc=True)
        p.h(1, "Coverage")
        p.p("Counts of records actually present, per work, beside each work's declared coverage. A count is not a completion percentage: only the declared coverage states a denominator, and only where the source gives one. Volumes 1–3 have item lists from Knuth's indexes, without section titles or spans; drafts are inventoried in their own pagination.")
        rows, attrs = [], []
        for wid in self.work_order:
            w = self.inv.works[wid]
            cnt = Counter(i.kind for u in w.units for i in u.items)
            titled = sum(1 for u in w.units if u.title != "unknown")
            linked = sum(1 for u in w.units if (u.get("defines") or u.get("uses")))
            err = sum(1 for r in self.inv.errata_rows if r.get("work") == wid)
            state = "records" if w.inventoried else "not started"
            rows.append([
                self.wlink(wid),
                KIND_LABEL[w.kind],
                f"{len(w.units)}" + (f" ({titled} titled)" if w.units and titled != len(w.units) else ""),
                str(cnt.get("algorithm", 0) + cnt.get("program", 0) + cnt.get("theorem", 0)),
                str(cnt.get("figure", 0) + cnt.get("table", 0)),
                str(cnt.get("exercise", 0)),
                str(linked),
                str(err),
                (w.surface or {}).get("inventoried", "–") or "–",
            ])
            attrs.append(f'class="kf-cov-{state.replace(" ", "-")}"')
        p.table(["Work", "Kind", "Section records", "Alg./prog./thm.", "Figs./tables", "Exercises listed", "Sections with concept links", "Errata rows", "Declared coverage"], rows, cls="kf-table kf-coverage", row_attrs=attrs, col_cls=["", "", "kf-num", "kf-num", "kf-num", "kf-num", "kf-num", "kf-num", "kf-ev"], detail_col=8)
        p.h(2, "Concepts and classifications", anchor="concepts")
        cs = list(self.inv.concepts.values())
        fac = [f for c in cs for f in c.get("facets") or []]
        rels = [r for c in cs for r in c.get("relations") or []]
        p.meta([
            ("Concept records", str(len(cs))),
            ("Typed relations", f"{len(rels)} (" + ", ".join(f"{v} {k}" for k, v in Counter(r.get('standing') for r in rels).most_common()) + ")"),
            ("Relation targets without a record", str(sum(1 for r in rels if r.get("to") not in self.inv.concepts))),
            ("External mappings", f"{len(fac)} (" + ", ".join(f"{v} {k}" for k, v in Counter(f.get('standing') for f in fac).most_common()) + ")"),
            ("Concepts with no external mapping", str(sum(1 for c in cs if not c.get("facets")))),
            ("Section records with concept links", f"{sum(1 for u in self.inv.units.values() if u.get('defines') or u.get('uses'))} of {len(self.inv.units)}"),
        ])
        p.p(f"Declared coverage is quoted from [`frontier/surface.tsv`]({GITHUB_BLOB}frontier/surface.tsv), which inventory investigations maintain.", cls="kf-aside")

    # ------------------------------------------------------------------ sources, find, about, data

    def sources(self):
        p = self.page("sources/", "Sources", "The primary sources the inventory reads, each pinned by URL, size, SHA-256 digest and retrieval date: Knuth's drafts, errata lists, indexes and catalogue pages.", kind="sources", nav_title="Sources")
        p.h(1, "Sources")
        p.p("Every primary source is pinned in [`sources/registry.tsv`](" + GITHUB_BLOB + "sources/registry.tsv) by URL, byte size, SHA-256 and the server's Last-Modified date. Only Knuth's TeX errata files are vendored, unmodified, as their headers permit; the drafts are fetched and checked against their digests, never redistributed. Records cite a source as `sources/registry.tsv:<id>` and a page or locator within it.")
        rows, ids = [], []
        for s in self.inv.registry:
            rows.append([f"`{s['id']}`", s.get("kind", ""), self.wlink(s.get("work", "")) if s.get("work") in self.inv.works else s.get("work", ""), f"[{s.get('title', '')}]({s.get('url', '')})", s.get("last_modified", ""), f"`{s.get('sha256', '')[:12]}…`", f"[vendored]({GITHUB_BLOB}{s['vendored']})" if s.get("vendored") else "–"])
            ids.append(source_anchor(s["id"]))
        p.table(["Id", "Kind", "Work", "Title", "Last-Modified", "SHA-256", "Copy"], rows, ids=ids, cls="kf-table kf-sources")

    def find(self):
        p = self.page("find/", "Find", "Look up any locator in the inventory: section numbers, algorithm letters, exercise identifiers, theorem labels, page references in a given work, concepts and their aliases.", kind="find", nav_title="Find", hide_toc=True)
        p.h(1, "Find")
        p.raw(
            '<div class="kf-find" data-index="../data/locators.json">'
            '<form class="kf-find__form" role="search" onsubmit="return false"><label for="kf-find-q">Locator or words</label>'
            '<input id="kf-find-q" type="search" autocomplete="off" spellcheck="false" placeholder="7.2.2.1X · Algorithm 7.2.2.2D · exercise 7.2.2-11 · pf5c p.36 · 1.3.1´ · 4f2.28 · dancing links">'
            '</form><p class="kf-find__status" aria-live="polite"></p><ol class="kf-find__results"></ol>'
            '<noscript><p>Locator search needs JavaScript. Every record is also reachable from the <a href="../">library</a>, and the theme\'s search box (top of the page) searches the text of every page.</p></noscript></div>',
            "Locator search runs in the browser over the generated index at /data/locators.json.",
        )
        p.h(2, "What you can type", anchor="syntax")
        p.table(["Query", "Finds"], [
            ["`7.2.2.1`", "Section 7.2.2.1 in every work that records it (draft, fascicle, volume)"],
            ["`7.2.2.1X`, `Algorithm 7.2.2.1X`, `alg 7.2.2.1 X`", "Algorithm X of Section 7.2.2.1, in each edition"],
            ["`Algorithm X`", "every Algorithm X, by section"],
            ["`Theorem 7.2.2.2A`, `Lemma 2.3.1P`", "theorems, lemmas and corollaries the same way"],
            ["`exercise 7.2.2.1-12`, `ex 7.2.2.1.12`, `7.2.2.1-12`", "an exercise, by section and number"],
            ["`pf5c 7.2.2.1X`, `pf5c:7.2.2.1:alg-X`", "a work-qualified locator, or a record id"],
            ["`pf5c p.36`, `v1 p. 329`", "named items printed on that page of that work"],
            ["`4f2.28`", "Knuth's errata notation: page 28 of Volume 4 Fascicle 2, with any draft locations"],
            ["`1.3.1'`, `1.3.1´`", "primed MMIX sections (any prime mark)"],
            ["`DLX`, `dancing links`", "concepts by label or alias, and words in titles and labels"],
        ], cls="kf-table kf-syntax")

    def about(self):
        p = self.page("about/", "About this inventory", "What this site is, how it relates to Knuth's books, how to read its identifiers and standing marks, where its data and colours come from, and what it does not reproduce.", kind="about", nav_title="About")
        p.h(1, "About this inventory")
        p.p("This is an independent reference to Donald E. Knuth's *The Art of Computer Programming*. It is not affiliated with Knuth, Stanford University or the publisher, and it does not reproduce the books: it records where things are (sections, pages, named algorithms, theorems, exercises), what concepts they treat, how editions correspond and where Knuth's corrections fall, with links to the sources. To read the text, use [Knuth's own pages](https://www-cs-faculty.stanford.edu/~knuth/taocp.html) and the published volumes.")
        p.h(2, "Three layers, kept apart", anchor="layers")
        p.ul([
            "**Knuth's organisation**: works, sections, pages and named items, exactly as printed in each edition. A draft section and its published counterpart are different records.",
            "**Concepts**: the inventory's own semantic layer, with typed relations (`solves`, `implements`, `variant-of`, …), each carrying its evidence.",
            "**External classifications**: mappings to MSC2020, ACM CCS, OEIS, Wikidata, Wikipedia and others, with a SKOS match strength. They never replace Knuth's structure.",
        ])
        p.h(2, "Standing", anchor="standing")
        p.p("Every record, relation and mapping says what kind of assertion it is:")
        p.table(["Mark", "Meaning"], [[f"{{st:{k}}}", v] for k, v in STANDINGS.items()])
        p.p("Unknown is never “none”: an empty list of exercises with count `unknown` means the count is not established, not that there are no exercises.")
        p.h(2, "Reading identifiers", anchor="identifiers")
        p.table(["Form", "Example", "Meaning"], [
            ["work", "`v4f5`, `v4b`, `pf5c`", "Volume 4 Fascicle 5; Volume 4B; Pre-fascicle 5c"],
            ["section", "`pf5c:7.2.2.1`", "Section 7.2.2.1 as it appears in Pre-fascicle 5c"],
            ["item", "`pf5c:7.2.2.1:alg-X`, `…:ex-12`", "Algorithm X; exercise 12 of that section"],
            ["page", "`pf5c p.36`", "a page in that work's own pagination"],
            ["concept", "`dancing-links`", "a concept record"],
            ["erratum", "`err4f2.textxt:31`", "the 31st entry of Knuth's errata file for Volume 4 Fascicle 2"],
        ])
        p.p("Pages of a pre-fascicle are the draft's own and differ from the published fascicle's. Where an investigation has tested a correspondence (for example by locating the printed errata in the draft), the [lineage](@lineage/) pages show its evidence and its range of validity.")
        p.h(2, "Mathematics", anchor="mathematics")
        p.p("Mathematical notation in a record is written in TeX between `\\(` and `\\)` and typeset here with KaTeX; for example, a record writing `\\(\\binom{n}{k}\\)` shows \\(\\binom{n}{k}\\), and `\\(O(n \\log n)\\)` shows \\(O(n \\log n)\\). A dollar sign in a record stays text, because Knuth's own names use it (Algorithm X$). The Markdown copies keep the TeX source.")
        p.h(2, "Colour and type", anchor="design")
        p.p(f"The colours follow the physical books, verified from publisher cover images and Knuth's photograph of the series: cream and pale-yellow grounds; one accent per volume (Volume 1 slate, Volume 2 maroon, Volume 3 terracotta, Volume 4 green) carried into its fascicles, sections and items; navy for Volume 1 Fascicle 1's numeral; the boxed sets' navy and gold for the dark theme. Pre-fascicles have no printed covers and are drawn in outline. The values are approximations adjusted for contrast, not reproductions; the sources and samples are recorded in [`site/design/cover-colours.md`]({GITHUB_BLOB}site/design/cover-colours.md). No cover artwork or publisher mark is used.")
        p.h(2, "How the site is made", anchor="generation")
        p.p(f"Every page is generated from the inventory's TOML and TSV records on the repository's master branch by [`site/build.py`]({GITHUB_BLOB}site/build.py) and built with Zensical; nothing is maintained by hand except this page's explanations. When new records are merged, the site is rebuilt and published automatically. Machine-readable copies: [llms.txt]({SITE_URL}llms.txt), a Markdown copy of each page (`index.md` beside it), and [JSON exports](@data/).")
        p.h(2, "Copyright", anchor="copyright")
        p.p("The books, drafts and errata are Knuth's. The inventory publishes factual locators, identifiers, short labels and its own one-sentence descriptions, with links to the sources; it does not transcribe text, exercises or answers. Knuth's TeX errata files are vendored unmodified, as their headers permit, and only their entry heads (locator and date) are shown here. No licence for the inventory's own records has been chosen yet.")

    def data_page(self):
        p = self.page("data/", "Data", "Machine-readable exports of the inventory generated with each build: JSON of every work, section, item, exercise, concept and relation, a SKOS/JSON-LD view of the concepts, the locator index, llms.txt and per-page Markdown.", kind="data", nav_title="Data")
        p.h(1, "Data")
        p.p("Every export is regenerated from the records on each deployment, so it matches the pages. Standing and evidence travel with every assertion; a provisional mapping stays provisional in every format.")
        p.table(["File", "Contents"], [
            [f"[`data/inventory.json`]({SITE_URL}data/inventory.json)", "works, sections (with named items and exercises), concepts and errata rows, as recorded"],
            [f"[`data/concepts.jsonld`]({SITE_URL}data/concepts.jsonld)", "concepts as SKOS concepts in JSON-LD; mappings and relations as reified statements that keep their standing and evidence"],
            [f"[`data/locators.json`]({SITE_URL}data/locators.json)", "the locator index used by [Find](@find/)"],
            [f"[`llms.txt`]({SITE_URL}llms.txt)", "an index of the site's pages for language models, linking the Markdown copies"],
            [f"[`llms-full.txt`]({SITE_URL}llms-full.txt)", "every page's Markdown copy in one file"],
            ["`<page>/index.md`", "the Markdown copy of any page, beside its HTML"],
        ])
        p.p(f"The canonical records themselves are in the repository: [`inventory/`]({REPO_URL}/tree/master/inventory) (schema in [`inventory/README.md`]({GITHUB_BLOB}inventory/README.md)).")
