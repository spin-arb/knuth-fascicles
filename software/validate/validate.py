#!/usr/bin/env python3
"""Mechanical check of inventory/ records against the schema in inventory/README.md.

Standard library only. Every problem is reported as one line

    <path>: <rule>: <detail>

and the exit status is 1 iff some problem is not listed in the baseline (baseline.tsv beside this
file): a ratchet, so known debt in integrated records is visible and shrinks, while new drift
fails. Baseline entries that no longer occur are reported as stale (exit 0, but remove them).

    python3 software/validate/validate.py                    # check the repository's inventory/
    python3 software/validate/validate.py --root DIR         # check DIR/inventory/
    python3 software/validate/validate.py --no-baseline      # every problem fails
    python3 software/validate/validate.py --write-baseline   # rewrite baseline.tsv from now

The rules (each fixture in test_validate.py breaks exactly one):

parse         a TOML file does not parse, or a TSV has no header or a row of the wrong width
required      a required field or column is missing (or empty, where emptiness is meaningless)
field-type    a field has the wrong TOML type (string, list, table)
id            an id disagrees with its file's path, or is not of its schema form
duplicate-id  two records, or two rows, carry the same id
vocabulary    a closed-vocabulary value is unknown: concept type, relation, SKOS match, content
              kind, standing, errata kind or nature
date          an errata date is not an ISO yyyy-mm-dd date
locator       a unit, item or page locator is not of the schema's form, or an erratum's work
              is not its unit's work
unit-ref      a concept's defined_in/occurs_in or an erratum's unit names a section of an
              inventoried work (one with a units/<work>/ directory) that has no record
concept-ref   a relation target, unit defines/uses, merged_into or errata concepts entry names a
              concept with no record, or is written scheme:value with a scheme other than
              person: and oeis:A000000 (the only external targets the schema defines)
person        a person registry row (inventory/vocabularies/people/people.tsv) is malformed (id
              form, Wikidata QID form, unknown QID without standing unknown, a QID used twice), or
              a relation misuses a person (attributed-to/named-after must target person:, and only
              they may)
person-ref    a person: relation target has no row in the person registry
lineage       a unit's incorporated_into breaks the lineage rule (inventory/README.md, Lineage):
              'none' on a hardcover volume's unit and only there, otherwise 'pending', 'unknown'
              or a unit locator with a record if its work is inventoried; a draft_predecessor or
              fascicle_predecessor whose unit does not name this one back; an aligned_from that
              is not a recorded pre-fascicle unit
inverse       a unit's defines/uses and the concepts' defined_in/occurs_in disagree: a concept
              whose defined_in names the unit belongs in its defines, one whose occurs_in (only)
              names it in its uses, and every entry naming a concept record must be so backed
              (fix: research/inventory/unit-concept-backfill/tools/backfill.py --write)
"""
from __future__ import annotations

import argparse
import csv
import re
import sys
import tomllib
from pathlib import Path

HERE = Path(__file__).resolve().parent
HARDCOVER_WORKS = {"v1", "v2", "v3", "v4a", "v4b"}
LINEAGE_SENTINELS = {"none", "pending", "unknown"}
REPO = HERE.parent.parent

STANDINGS = {"observed", "provisional", "conjecture", "unknown"}
CONCEPT_TYPES = {
    "algorithm", "data-structure", "problem", "mathematical-object", "theorem", "technique",
    "notation", "sequence", "machine", "program", "puzzle", "historical-note",
}
RELATIONS = {
    "defines", "uses", "requires", "generalises", "specialises", "variant-of", "implements",
    "solves", "applied-to", "reduces-to", "proves", "analyses", "counts", "exemplifies",
    "attributed-to", "named-after", "incorporated-into", "corrects",
}
MATCHES = {"exactMatch", "closeMatch", "broadMatch", "narrowMatch", "relatedMatch"}
CONTENT_KINDS = {
    "definition", "contract", "method", "invariant", "formula", "theorem", "proof", "assumption",
    "cost", "data", "construction", "example", "limitation", "history",
}
ERRATA_KINDS = {"bug", "amendment", "improvement", "plan"}
NATURES = {
    "typo", "math", "algorithm", "program", "exercise", "answer", "new-exercise", "history",
    "bibliography", "index", "cross-ref", "notation", "wording", "figure", "table", "new-text",
}
# Knuth's lettered items. def/law/sub/corout (Definitions, Laws, Subroutines, Coroutines) are in
# integrated records and added to the README's item row alongside this validator.
ITEM_KINDS = (
    "alg", "prog", "thm", "lemma", "cor", "ex", "ans", "fig", "table", "eq",
    "def", "law", "sub", "corout",
)
# cross_refs hold Knuth's own "see ..." references; integrated records write them as printed
# ("section 7.2.1.6", "exercise 4.1-31", "eq. 7.1.1-(10)") because the target edition is often
# not determined. Either such a printed reference or a locator is accepted.
PRINTED_REF_KINDS = (
    "section", "chapter", "algorithm", "program", "exercise", "answer", "theorem", "lemma",
    "corollary", "eq.", "equation", "table", "figure",
)
ERRATA_COLUMNS = [
    "id", "printed_key", "kind", "date", "work", "page", "location", "unit", "item", "nature",
    "concepts", "incorporated", "standing", "summary",
]
EXERCISE_REQUIRED = ["item", "n", "page", "standing", "evidence"]

CONCEPT_REQUIRED = {
    "id": str, "label": str, "aliases": list, "type": str, "summary": str, "defined_in": list,
    "occurs_in": list, "relations": list, "facets": list, "merged_into": str,
}
UNIT_REQUIRED = {"id": str, "work": str, "title": str, "standing": str, "evidence": list}
SECTION_REQUIRED = {
    "section": str, "parent": str, "pages": str, "editions": list, "incorporated_into": str,
    "algorithms": list, "programs": list, "theorems": list, "defines": list, "uses": list,
    "cross_refs": list,
}

WORK = r"[a-z0-9]+"
SECTION = r"[^:\s]+"
ITEM = r"(?:%s)-[^:\s]+" % "|".join(ITEM_KINDS)
PAGE = r"p(?:[0-9]+|[ivxlcdm]+)(?::l-?[0-9]+)?"
RE_WORK = re.compile(rf"^{WORK}$")
RE_UNIT = re.compile(rf"^{WORK}:{SECTION}$")
RE_ITEM = re.compile(rf"^{WORK}:{SECTION}:{ITEM}$")
RE_PAGE = re.compile(rf"^{WORK}:{PAGE}$")
RE_CONCEPT = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
RE_EXTERNAL = re.compile(r"^[a-z][a-z0-9-]*:\S+$")
RE_PERSON = re.compile(r"^person:[a-z0-9]+(?:-[a-z0-9]+)*$")
RE_OEIS = re.compile(r"^oeis:A[0-9]{6}$")
RE_QID = re.compile(r"^Q[1-9][0-9]*$")
PEOPLE_COLUMNS = ["id", "label", "wikidata", "standing", "evidence"]
PERSON_RELATIONS = {"attributed-to", "named-after"}
RE_PRINTED_REF = re.compile(r"^(?:%s) \S.*$" % "|".join(re.escape(k) for k in PRINTED_REF_KINDS))
RE_DATE = re.compile(r"^[0-9]{4}-[0-9]{2}-[0-9]{2}$")


class Report:
    def __init__(self, root: Path):
        self.root = root
        self.problems: list[tuple[str, str, str]] = []

    def add(self, path: Path, rule: str, detail: str) -> None:
        try:
            rel = path.relative_to(self.root).as_posix()
        except ValueError:
            rel = path.as_posix()
        self.problems.append((rel, rule, detail))


def is_page_locator(v: str) -> bool:
    return bool(RE_PAGE.match(v))


def locator_kind(v: str) -> str | None:
    """'work', 'unit', 'item', 'page' or None for a malformed locator."""
    if RE_WORK.match(v):
        return "work"
    if RE_PAGE.match(v):
        return "page"
    if RE_ITEM.match(v):
        return "item"
    parts = v.split(":")
    if len(parts) == 2 and RE_UNIT.match(v):
        return "unit"
    return None


def unit_of(v: str) -> str:
    return ":".join(v.split(":")[:2])


def load_toml(path: Path, rep: Report):
    try:
        with path.open("rb") as fh:
            return tomllib.load(fh)
    except (tomllib.TOMLDecodeError, UnicodeDecodeError) as exc:
        rep.add(path, "parse", str(exc))
        return None


def load_tsv(path: Path, rep: Report):
    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeDecodeError as exc:
        rep.add(path, "parse", str(exc))
        return None, []
    rows = list(csv.reader(text.splitlines(), delimiter="\t", quoting=csv.QUOTE_NONE))
    if not rows or not any(rows[0]):
        rep.add(path, "parse", "no header row")
        return None, []
    header, out = rows[0], []
    for n, row in enumerate(rows[1:], start=2):
        if not row:
            continue
        if len(row) != len(header):
            rep.add(path, "parse", f"line {n}: {len(row)} fields, header has {len(header)}")
            continue
        out.append((n, dict(zip(header, row))))
    return header, out


def check_fields(path: Path, d: dict, spec: dict, rep: Report, what: str) -> bool:
    ok = True
    for key, typ in spec.items():
        if key not in d:
            rep.add(path, "required", f"{what} lacks '{key}'")
            ok = False
        elif not isinstance(d[key], typ):
            rep.add(path, "field-type", f"{what} '{key}' should be {typ.__name__}")
            ok = False
    return ok


def check_standing(path: Path, value, where: str, rep: Report) -> None:
    if value not in STANDINGS:
        rep.add(path, "vocabulary", f"{where} standing '{value}' not in {sorted(STANDINGS)}")


def check_locator(path: Path, value, where: str, rep: Report, allow=("work", "unit", "item", "page")):
    if not isinstance(value, str):
        rep.add(path, "field-type", f"{where} should be a string")
        return None
    if value in ("", "unknown"):
        return None
    kind = locator_kind(value)
    if kind is None or kind not in allow:
        rep.add(path, "locator", f"{where} '{value}' is not a {'/'.join(allow)} locator")
        return None
    return kind


class Inventory:
    def __init__(self, root: Path):
        self.root = root
        self.inv = root / "inventory"
        self.rep = Report(root)
        self.units: dict[str, Path] = {}
        self.concepts: dict[str, Path] = {}
        self.unit_records: list[tuple[Path, dict]] = []
        self.concept_records: list[tuple[Path, dict]] = []
        self.errata_rows: list[tuple[Path, int, dict]] = []
        self.inventoried_works: set[str] = set()
        self.people: dict[str, Path] = {}

    # ---- loading and per-record rules -------------------------------------------------------
    def run(self) -> list[tuple[str, str, str]]:
        units_dir = self.inv / "units"
        if units_dir.is_dir():
            self.inventoried_works = {p.name for p in units_dir.iterdir() if p.is_dir()}
            for path in sorted(units_dir.rglob("*.toml")):
                self.unit(path)
            for path in sorted(units_dir.rglob("*.exercises.tsv")):
                self.exercises(path)
        for path in sorted((self.inv / "concepts").glob("*.toml")):
            self.concept(path)
        for path in sorted((self.inv / "errata").glob("*/*.tsv")):
            self.errata(path)
        people = self.inv / "vocabularies" / "people" / "people.tsv"
        if people.exists():
            self.people_registry(people)
        self.references()
        return self.rep.problems

    def register(self, table: dict, rid: str, path: Path) -> None:
        if rid in table:
            self.rep.add(path, "duplicate-id", f"'{rid}' also in {table[rid].relative_to(self.root).as_posix()}")
        else:
            table[rid] = path

    def unit(self, path: Path) -> None:
        rep = self.rep
        d = load_toml(path, rep)
        if d is None:
            return
        if not check_fields(path, d, UNIT_REQUIRED, rep, "unit"):
            return
        work = path.parent.name
        if d["work"] != work:
            rep.add(path, "id", f"work '{d['work']}' but file is under units/{work}/")
        check_standing(path, d["standing"], "unit", rep)
        if path.name == "_work.toml":
            if d["id"] != work:
                rep.add(path, "id", f"work record id '{d['id']}' should be '{work}'")
            self.register(self.units, d["id"], path)
            return
        if not check_fields(path, d, SECTION_REQUIRED, rep, "unit"):
            return
        if path.stem != d["section"]:
            rep.add(path, "id", f"section '{d['section']}' but file is {path.name}")
        if d["id"] != f"{d['work']}:{d['section']}":
            rep.add(path, "id", f"id '{d['id']}' should be '{d['work']}:{d['section']}'")
        self.register(self.units, d["id"], path)
        check_locator(path, d["parent"], "parent", rep, ("work", "unit"))
        if d["incorporated_into"] not in LINEAGE_SENTINELS:
            if d["incorporated_into"] == "":
                rep.add(path, "lineage", "incorporated_into '' is retired: 'none', 'pending', 'unknown' or a unit")
            else:
                check_locator(path, d["incorporated_into"], "incorporated_into", rep, ("unit",))
        for x in d["cross_refs"]:
            if not (isinstance(x, str) and RE_PRINTED_REF.match(x)):
                check_locator(path, x, "cross_refs entry", rep)
        for group in ("algorithms", "programs", "theorems"):
            for entry in d[group]:
                if group == "programs" and isinstance(entry, dict) and "id" not in entry and "program" in entry:
                    continue  # a program on Knuth's site, named, with no in-text letter
                if not isinstance(entry, dict) or "id" not in entry:
                    rep.add(path, "required", f"{group} entry lacks 'id'")
                    continue
                if check_locator(path, entry["id"], f"{group} id", rep, ("item",)) and unit_of(entry["id"]) != d["id"]:
                    rep.add(path, "id", f"{group} id '{entry['id']}' is not inside {d['id']}")
        self.unit_records.append((path, d))

    def exercises(self, path: Path) -> None:
        rep = self.rep
        header, rows = load_tsv(path, rep)
        if header is None:
            return
        missing = [c for c in EXERCISE_REQUIRED if c not in header]
        if missing:
            rep.add(path, "required", f"exercise table lacks column(s) {', '.join(missing)}")
            return
        unit = f"{path.parent.name}:{path.name[: -len('.exercises.tsv')]}"
        seen: dict[str, int] = {}
        for n, row in rows:
            item = row["item"]
            if check_locator(path, item, f"line {n} item", rep, ("item",)) and unit_of(item) != unit:
                rep.add(path, "id", f"line {n} item '{item}' is not inside {unit}")
            if item in seen:
                rep.add(path, "duplicate-id", f"line {n} item '{item}' repeats line {seen[item]}")
            seen.setdefault(item, n)
            check_standing(path, row["standing"], f"line {n}", rep)

    def concept(self, path: Path) -> None:
        rep = self.rep
        d = load_toml(path, rep)
        if d is None:
            return
        if not check_fields(path, d, CONCEPT_REQUIRED, rep, "concept"):
            return
        cid = d["id"]
        if not RE_CONCEPT.match(cid):
            rep.add(path, "id", f"concept id '{cid}' is not kebab-case")
        if path.stem != cid:
            rep.add(path, "id", f"concept id '{cid}' but file is {path.name}")
        self.register(self.concepts, cid, path)
        if d["type"] not in CONCEPT_TYPES:
            rep.add(path, "vocabulary", f"type '{d['type']}' not in the concept types")
        if "standing" in d:
            check_standing(path, d["standing"], "concept", rep)
        for key in ("defined_in", "occurs_in"):
            for loc in d[key]:
                check_locator(path, loc, f"{key} entry", rep)
        for i, r in enumerate(d["relations"]):
            where = f"relations[{i}]"
            if not isinstance(r, dict) or any(k not in r for k in ("rel", "to", "standing")):
                rep.add(path, "required", f"{where} needs rel, to and standing")
                continue
            if r["rel"] not in RELATIONS:
                rep.add(path, "vocabulary", f"{where} rel '{r['rel']}' not in the relation vocabulary")
            is_person = isinstance(r["to"], str) and r["to"].startswith("person:")
            if r["rel"] in PERSON_RELATIONS and not is_person:
                rep.add(path, "person", f"{where} {r['rel']} must target a person: id, not '{r['to']}'")
            elif is_person and r["rel"] not in PERSON_RELATIONS:
                rep.add(path, "person", f"{where} {r['rel']} may not target a person ('{r['to']}')")
            check_standing(path, r["standing"], where, rep)
        for i, f in enumerate(d["facets"]):
            where = f"facets[{i}]"
            if not isinstance(f, dict) or any(k not in f for k in ("scheme", "code", "match", "standing")):
                rep.add(path, "required", f"{where} needs scheme, code, match and standing")
                continue
            if f["match"] not in MATCHES:
                rep.add(path, "vocabulary", f"{where} match '{f['match']}' is not a SKOS mapping property")
            check_standing(path, f["standing"], where, rep)
        content = d.get("content", [])
        if not isinstance(content, list):
            rep.add(path, "field-type", "concept 'content' should be list")
            content = []
        for i, c in enumerate(content):
            where = f"content[{i}]"
            if not isinstance(c, dict) or any(k not in c for k in ("kind", "text", "at", "standing", "evidence")):
                rep.add(path, "required", f"{where} needs kind, text, at, standing and evidence")
                continue
            if c["kind"] not in CONTENT_KINDS:
                rep.add(path, "vocabulary", f"{where} kind '{c['kind']}' not in the content kinds")
            check_standing(path, c["standing"], where, rep)
            check_locator(path, c["at"], f"{where} at", rep, ("page",))
        self.concept_records.append((path, d))

    def errata(self, path: Path) -> None:
        rep = self.rep
        header, rows = load_tsv(path, rep)
        if header is None:
            return
        missing = [c for c in ERRATA_COLUMNS if c not in header]
        if missing:
            rep.add(path, "required", f"errata table lacks column(s) {', '.join(missing)}")
            return
        source = path.parent.name
        for n, row in rows:
            where = f"line {n}"
            m = re.match(r"^(.+):([0-9]+)$", row["id"])
            if not m or m.group(1) != source:
                rep.add(path, "id", f"{where} id '{row['id']}' should be '{source}:<ordinal>'")
            else:
                key = row["id"]
                prior = next((p for p in self.errata_rows if p[2]["id"] == key), None)
                if prior:
                    rep.add(path, "duplicate-id", f"{where} id '{key}' repeats {prior[0].name} line {prior[1]}")
            if not row["printed_key"]:
                rep.add(path, "required", f"{where} printed_key is empty")
            if row["kind"] not in ERRATA_KINDS:
                rep.add(path, "vocabulary", f"{where} kind '{row['kind']}' not in {sorted(ERRATA_KINDS)}")
            for nat in filter(None, (x.strip() for x in row["nature"].split(","))):
                if nat not in NATURES and nat != "unknown":
                    rep.add(path, "vocabulary", f"{where} nature '{nat}' not in the nature vocabulary")
            if row["date"] != "unknown" and not RE_DATE.match(row["date"]):
                rep.add(path, "date", f"{where} date '{row['date']}' is not yyyy-mm-dd")
            check_standing(path, row["standing"], where, rep)
            if not RE_WORK.match(row["work"]):
                rep.add(path, "locator", f"{where} work '{row['work']}' is not a work id")
            check_locator(path, row["unit"], f"{where} unit", rep, ("work", "unit"))
            if locator_kind(row["unit"]) in ("work", "unit") and row["unit"].split(":")[0] != row["work"]:
                rep.add(path, "locator", f"{where} work '{row['work']}' disagrees with unit '{row['unit']}'")
            check_locator(path, row["item"], f"{where} item", rep, ("item", "page"))
            self.errata_rows.append((path, n, row))

    def people_registry(self, path: Path) -> None:
        """inventory/vocabularies/people/people.tsv: one row per person: id (README, People)."""
        rep = self.rep
        header, rows = load_tsv(path, rep)
        if header is None:
            return
        missing = [c for c in PEOPLE_COLUMNS if c not in header]
        if missing:
            rep.add(path, "required", f"missing column(s) {', '.join(missing)}")
            return
        qids: dict[str, str] = {}
        for n, row in rows:
            where = f"line {n}"
            if not RE_PERSON.match(row["id"]):
                rep.add(path, "person", f"{where} id '{row['id']}' is not person:<kebab-case>")
            elif row["id"] in self.people:
                rep.add(path, "duplicate-id", f"{where} '{row['id']}' repeated")
            else:
                self.people[row["id"]] = path
            for col in ("label", "evidence"):
                if not row[col].strip():
                    rep.add(path, "required", f"{where} {col} is empty")
            check_standing(path, row["standing"], where, rep)
            q = row["wikidata"]
            if q == "unknown":
                if row["standing"] != "unknown":
                    rep.add(path, "person", f"{where} wikidata unknown needs standing unknown")
            elif not RE_QID.match(q):
                rep.add(path, "person", f"{where} wikidata '{q}' is not a QID or unknown")
            elif q in qids:
                rep.add(path, "person", f"{where} {q} also names {qids[q]}: one person, one id")
            else:
                qids[q] = row["id"]

    # ---- cross-record rules -----------------------------------------------------------------
    def unit_ref(self, path: Path, loc: str, where: str) -> None:
        kind = locator_kind(loc) if isinstance(loc, str) else None
        if kind not in ("unit", "item"):
            return
        unit = unit_of(loc)
        if unit.split(":")[0] in self.inventoried_works and unit not in self.units:
            self.rep.add(path, "unit-ref", f"{where} '{loc}': no record for {unit}")

    def concept_ref(self, path: Path, target, where: str) -> None:
        if not isinstance(target, str) or target in ("", "none", "unknown"):
            return
        if target in self.concepts:
            return
        if target.startswith("person:"):
            if target not in self.people:
                self.rep.add(path, "person-ref", f"{where} '{target}' has no row in vocabularies/people/people.tsv")
            return
        if RE_OEIS.match(target):
            return
        if RE_EXTERNAL.match(target):
            self.rep.add(path, "concept-ref", f"{where} '{target}' is not a concept, person:<id> or oeis:A000000")
            return
        if target not in self.concepts:
            self.rep.add(path, "concept-ref", f"{where} '{target}' has no concept record")

    def references(self) -> None:
        for path, d in self.concept_records:
            for key in ("defined_in", "occurs_in"):
                for loc in d[key]:
                    self.unit_ref(path, loc, key)
            for i, r in enumerate(d["relations"]):
                if isinstance(r, dict) and "to" in r:
                    self.concept_ref(path, r["to"], f"relations[{i}] {r.get('rel')}")
            if d["merged_into"]:
                self.concept_ref(path, d["merged_into"], "merged_into")
        for path, d in self.unit_records:
            for key in ("defines", "uses"):
                for c in d[key]:
                    self.concept_ref(path, c, key)
        self.inverse()
        self.lineage()
        for path, n, row in self.errata_rows:
            self.unit_ref(path, row["unit"], f"line {n} unit")
            for c in filter(None, (x.strip() for x in row["concepts"].split(","))):
                self.concept_ref(path, c, f"line {n} concepts")


    def lineage(self) -> None:
        """Draft -> printed fascicle -> hardcover links agree (inventory/README.md, Lineage)."""
        by_id = {d["id"]: d for _, d in self.unit_records}
        for path, d in self.unit_records:
            uid, inc = d["id"], d["incorporated_into"]
            hard = d["work"] in HARDCOVER_WORKS
            if hard and inc != "none":
                self.rep.add(path, "lineage", f"a hardcover volume's unit has incorporated_into '{inc}', not 'none'")
            elif not hard and inc == "none":
                self.rep.add(path, "lineage", "'none' is for hardcover volumes' units; use 'pending' or 'unknown'")
            elif isinstance(inc, str) and inc not in LINEAGE_SENTINELS and locator_kind(inc) == "unit":
                if inc.split(":")[0] in self.inventoried_works and inc not in self.units:
                    self.rep.add(path, "lineage", f"incorporated_into '{inc}' has no record")
            for key in ("draft_predecessor", "fascicle_predecessor"):
                p = d.get(key)
                if p is None:
                    continue
                back = by_id.get(p, {}).get("incorporated_into")
                if back != uid:
                    self.rep.add(path, "lineage", f"{key} '{p}' has incorporated_into '{back}', not '{uid}'")
            a = d.get("aligned_from")
            if a is not None and not (a in self.units and a.startswith("pf")):
                self.rep.add(path, "lineage", f"aligned_from '{a}' is not a recorded pre-fascicle unit")

    def inverse(self) -> None:
        """Units' defines/uses agree with the concepts' defined_in/occurs_in, both ways."""
        defined: dict[str, set[str]] = {}
        occurs: dict[str, set[str]] = {}
        for _, d in self.concept_records:
            for key, table in (("defined_in", defined), ("occurs_in", occurs)):
                for loc in d[key]:
                    if isinstance(loc, str) and locator_kind(loc) in ("unit", "item"):
                        table.setdefault(unit_of(loc), set()).add(d["id"])
        for path, d in self.unit_records:
            uid = d["id"]
            want_d = defined.get(uid, set())
            want_u = occurs.get(uid, set()) - want_d
            have_d = {c for c in d["defines"] if isinstance(c, str) and c in self.concepts}
            have_u = {c for c in d["uses"] if isinstance(c, str) and c in self.concepts}
            for c in sorted(want_d - have_d):
                self.rep.add(path, "inverse", f"defines lacks '{c}', whose defined_in names {uid}")
            for c in sorted(want_u - have_u):
                self.rep.add(path, "inverse", f"uses lacks '{c}', whose occurs_in names {uid}")
            for c in sorted(have_d - want_d):
                self.rep.add(path, "inverse", f"defines has '{c}', whose defined_in does not name {uid}")
            for c in sorted(have_u - want_u):
                self.rep.add(path, "inverse", f"uses has '{c}', whose occurs_in does not name {uid} "
                             "or whose defined_in does")


# ---- baseline ratchet -----------------------------------------------------------------------
def read_baseline(path: Path) -> set[tuple[str, str, str]]:
    if not path.exists():
        return set()
    out = set()
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line or line.startswith("#"):
            continue
        parts = line.split("\t")
        if len(parts) == 3 and parts != ["path", "rule", "detail"]:
            out.add(tuple(parts))
    return out


def write_baseline(path: Path, problems) -> None:
    lines = [
        "# Known problems in integrated records, accepted so that only new drift fails.",
        "# Remove a row when its record is fixed; validate.py reports rows that no longer occur.",
        "path\trule\tdetail",
    ]
    lines += ["\t".join(p) for p in sorted(set(problems))]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--root", type=Path, default=REPO, help="repository root holding inventory/")
    ap.add_argument("--baseline", type=Path, default=HERE / "baseline.tsv")
    ap.add_argument("--no-baseline", action="store_true", help="fail on every problem")
    ap.add_argument("--write-baseline", action="store_true", help="accept every current problem")
    args = ap.parse_args(argv)
    root = args.root.resolve()
    if not (root / "inventory").is_dir():
        print(f"{root}: no inventory/ directory", file=sys.stderr)
        return 2
    problems = Inventory(root).run()
    if args.write_baseline:
        write_baseline(args.baseline, problems)
        print(f"wrote {len(set(problems))} baseline rows to {args.baseline}")
        return 0
    known = set() if args.no_baseline else read_baseline(args.baseline)
    new = [p for p in problems if p not in known]
    stale = sorted(known - set(problems))
    for p in new:
        print(": ".join(p))
    for p in stale:
        print("stale baseline row (fixed; remove it): " + ": ".join(p))
    accepted = len(problems) - len(new)
    print(f"{len(new)} problem(s), {accepted} accepted by the baseline, {len(stale)} stale baseline row(s)",
          file=sys.stderr)
    return 1 if new else 0


if __name__ == "__main__":
    sys.exit(main())
