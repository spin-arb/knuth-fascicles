"""Read the canonical inventory into one in-memory model for the site generator.

Everything the website shows is derived here from records on master: the unit and concept
TOML files, the exercise sidecars, structured errata rows (when they exist), the source
registry, the coverage surface and the investigations' published alignment tables. Nothing
is authored here; a missing value stays missing (`None`) or keeps the record's own
`"unknown"`.
"""

from __future__ import annotations

import csv
import re
import tomllib
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
INV = ROOT / "inventory"

PRIMES = "´′'"


# ---------------------------------------------------------------- TOML trailing comments


def trailing_comments(path: Path) -> dict[str, str]:
    """Top-level `key = value  # comment` lines: the comment per key.

    tomllib drops comments, but the inventory records the basis of some single-line
    assertions there (for example why an `incorporated_into` is provisional). A split
    point is accepted only where the text before the `#` parses as TOML by itself, so a
    `#` inside a string is never mistaken for a comment.
    """
    out: dict[str, str] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^([A-Za-z_][A-Za-z0-9_]*)\s*=", line)
        if not m or "#" not in line:
            continue
        for i, ch in enumerate(line):
            if ch != "#":
                continue
            try:
                tomllib.loads(line[:i])
            except tomllib.TOMLDecodeError:
                continue
            out[m.group(1)] = line[i + 1 :].strip()
            break
    return out


# ---------------------------------------------------------------- section numbers


def section_key(section: str) -> tuple:
    """Sort key for Knuth's section numbers: 7.2.2.10 after 7.2.2.9, primes after."""
    if not section:
        return (99,)
    s = section.strip()
    prime = any(p in s for p in PRIMES)
    s = s.strip(PRIMES)
    parts = []
    for p in re.split(r"\.", s):
        p = p.strip(PRIMES)
        parts.append((0, int(p)) if p.isdigit() else (1, p.lower()))
    if not s[:1].isdigit():
        return ((-1, s.lower()),)  # unnumbered (MPR) before the numbered sections
    return tuple(parts) + ((1 if prime else 0, 0),)


def section_slug(section: str) -> str:
    """URL path segment for a section number: primes spelled out, lower case."""
    s = section
    for p in PRIMES:
        s = s.replace(p, "-prime")
    return re.sub(r"[^0-9A-Za-z.\-]", "-", s).lower()


def anchor_for(item_suffix: str) -> str:
    """HTML id for an item suffix such as `alg-X`, `alg-X$`, `alg-T′`, `ex-12`."""
    s = item_suffix
    for p in PRIMES:
        s = s.replace(p, "-prime")
    s = s.replace("$", "-dollar").replace("+", "-plus").replace("*", "-star")
    return re.sub(r"[^0-9A-Za-z\-_.]", "-", s)


# ---------------------------------------------------------------- records


@dataclass
class Item:
    """A named item inside a unit: algorithm, program, theorem, figure, table, exercise."""

    id: str
    kind: str  # algorithm | program | theorem | figure | table | exercise
    unit: "Unit"
    data: dict

    @property
    def suffix(self) -> str:
        return self.id[len(self.unit.id) + 1 :] if self.id.startswith(self.unit.id + ":") else self.id

    @property
    def anchor(self) -> str:
        return anchor_for(self.suffix)

    @property
    def letter(self) -> str:
        """The item's letter or number after its kind prefix (`X`, `X$`, `T′`, `12`)."""
        suf = self.suffix
        return suf.split("-", 1)[1] if "-" in suf else suf

    @property
    def label(self) -> str:
        return self.data.get("label") or ""


@dataclass
class Unit:
    id: str
    work: str
    path: Path
    data: dict
    comments: dict
    exercises: list[dict] = field(default_factory=list)
    exercise_columns: list[str] = field(default_factory=list)
    items: list[Item] = field(default_factory=list)
    semantics: dict[str, dict] = field(default_factory=dict)  # exercise item id -> exercise-semantics row
    semantics_path: str = ""

    @property
    def section(self) -> str:
        return self.data.get("section", "")

    @property
    def title(self) -> str:
        return self.data.get("title", "unknown")

    @property
    def slug(self) -> str:
        return section_slug(self.section)

    @property
    def url(self) -> str:
        return f"works/{self.work}/{self.slug}/"

    @property
    def sort_key(self) -> tuple:
        return section_key(self.section)

    def get(self, key, default=None):
        return self.data.get(key, default)


@dataclass
class Concept:
    id: str
    path: Path
    data: dict

    @property
    def label(self) -> str:
        return self.data.get("label", self.id)

    @property
    def url(self) -> str:
        return f"concepts/{self.id}/"

    def get(self, key, default=None):
        return self.data.get(key, default)


@dataclass
class Work:
    id: str
    title: str | None = None  # from _work.toml, the coverage surface or the registry
    title_source: str | None = None
    part: str | None = None  # section span as declared on the coverage surface
    surface: dict | None = None
    record: dict | None = None  # _work.toml
    record_comments: dict = field(default_factory=dict)
    units: list[Unit] = field(default_factory=list)
    sources: list[dict] = field(default_factory=list)

    @property
    def kind(self) -> str:
        if self.id.startswith("pf"):
            return "pre-fascicle"
        if re.fullmatch(r"v\d+f\d+", self.id):
            return "fascicle"
        if re.fullmatch(r"v\d+[a-z]?", self.id):
            return "volume"
        return "other"

    @property
    def volume(self) -> str:
        """Which volume's material this is: v1f1 -> 1, v4f5 -> 4, pf5c -> 4 (Chapter 7)."""
        m = re.match(r"v(\d+)", self.id)
        if m:
            return m.group(1)
        if self.id.startswith("pf"):
            return "4"  # every pre-fascicle is Chapter 7 material, the subject of Volume 4
        return ""

    @property
    def number(self) -> str:
        """The identifier as typeset on the shelf: `1`, `4A`, `F5`, `5c`."""
        i = self.id
        m = re.fullmatch(r"v(\d+)f(\d+)", i)
        if m:
            return m.group(2)
        m = re.fullmatch(r"v(\d+)([a-z]?)", i)
        if m:
            return m.group(1) + m.group(2).upper()
        m = re.fullmatch(r"pf(\d+)([a-z]?)", i)
        if m:
            return m.group(1) + m.group(2)
        return i

    @property
    def year(self) -> str | None:
        t = " ".join(x for x in [self.title or "", (self.surface or {}).get("what", "")] if x)
        m = re.search(r"\((?:[^()]*?)(\d{4})\)", t)
        if m:
            return m.group(1)
        for u in self.units:
            for e in u.get("editions", []) or []:
                e = str(e)
                if e.startswith("unknown") or "Last-Modified" in e:
                    continue  # a server date is not a publication date
                m = re.search(r"\b(19|20)\d\d\b", e)
                if m:
                    return m.group(0)
        return None

    @property
    def url(self) -> str:
        return f"works/{self.id}/"

    @property
    def inventoried(self) -> bool:
        return bool(self.units)


@dataclass
class Investigation:
    """An investigation's working record under research/<root>/<slug>/: independent research, not a
    canonical record. Its findings keep the investigation's own kinds; the site shows them as such."""

    root: str  # research/<root>/
    slug: str
    programme: str  # the programme claim whose investigation_roots holds it, or ''
    title: str
    log: str  # LOG.md or README.md, repository-relative, or ''
    findings: list[dict] = field(default_factory=list)
    tools: list[str] = field(default_factory=list)  # repository-relative files under tools/ or code/
    data_files: int = 0

    @property
    def key(self) -> str:
        return f"{self.root}/{self.slug}"

    @property
    def path(self) -> str:
        return f"research/{self.root}/{self.slug}/"

    @property
    def url(self) -> str:
        return f"research/{self.root}/{self.slug}/"


@dataclass
class Inventory:
    works: dict[str, Work]
    units: dict[str, Unit]
    concepts: dict[str, Concept]
    items: dict[str, Item]
    registry: list[dict]
    surface: list[dict]
    errata_rows: list[dict]
    errata_heads: dict[str, dict]  # vendored errata TeX file -> counts by kind
    alignments: list[dict]  # investigation tables mapping printed errata locators to drafts
    vocabularies: dict[str, dict[str, str]] = field(default_factory=dict)  # scheme -> code -> label (inventory/vocabularies/)
    investigations: dict[str, Investigation] = field(default_factory=dict)  # "<root>/<slug>" -> investigation
    master_sha: str | None = None


# ---------------------------------------------------------------- loaders


def read_tsv(path: Path) -> tuple[list[str], list[dict]]:
    with path.open(encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh, delimiter="\t", quoting=csv.QUOTE_NONE)
        rows = [dict(r) for r in reader]
        return list(reader.fieldnames or []), rows


ITEM_LISTS = [
    ("algorithms", "algorithm"),
    ("programs", "program"),
    ("theorems", "theorem"),
    ("figures", "figure"),
    ("tables", "table"),
]


def load_units() -> tuple[dict[str, Unit], dict[str, dict]]:
    units: dict[str, Unit] = {}
    work_records: dict[str, dict] = {}
    for path in sorted((INV / "units").glob("*/*.toml")):
        data = tomllib.loads(path.read_text(encoding="utf-8"))
        comments = trailing_comments(path)
        if path.name == "_work.toml":
            work_records[data.get("work", path.parent.name)] = {"data": data, "comments": comments, "path": path}
            continue
        u = Unit(id=data["id"], work=data.get("work", path.parent.name), path=path, data=data, comments=comments)
        for key, kind in ITEM_LISTS:
            for it in data.get(key, []) or []:
                if isinstance(it, dict) and it.get("id"):
                    u.items.append(Item(id=it["id"], kind=kind, unit=u, data=it))
        sidecar = path.with_name(path.name[: -len(".toml")] + ".exercises.tsv")
        if sidecar.exists():
            cols, rows = read_tsv(sidecar)
            u.exercise_columns = cols
            seen = set()
            for r in rows:
                iid = r.get("item") or f"{u.id}:ex-{r.get('n')}"
                if iid in seen:  # defensive: a repeated id keeps its first row's anchor
                    iid = f"{iid}~{r.get('set') or len(seen)}"
                seen.add(iid)
                u.exercises.append(r)
                u.items.append(Item(id=iid, kind="exercise", unit=u, data=r))
        semantics = path.with_name(path.name[: -len(".toml")] + ".exercise-semantics.tsv")
        if semantics.exists():
            _, rows = read_tsv(semantics)
            u.semantics_path = str(semantics.relative_to(ROOT))
            for r in rows:
                if r.get("item"):
                    u.semantics[r["item"]] = r
        units[u.id] = u
    return units, work_records


def load_concepts() -> dict[str, Concept]:
    out = {}
    for path in sorted((INV / "concepts").glob("*.toml")):
        data = tomllib.loads(path.read_text(encoding="utf-8"))
        out[data["id"]] = Concept(id=data["id"], path=path, data=data)
    return out


def load_errata_rows() -> list[dict]:
    rows = []
    base = INV / "errata"
    if not base.exists():
        return rows
    for path in sorted(base.rglob("*.tsv")):
        _, rs = read_tsv(path)
        for r in rs:
            r["_file"] = str(path.relative_to(ROOT))
            rows.append(r)
    return rows


RESEARCH_REF = re.compile(r"\bresearch/([a-z0-9-]+)/([A-Za-z0-9._-]+)/")


def load_investigations() -> dict[str, Investigation]:
    """Every investigation directory research/<root>/<slug>/ with its log's title, findings rows and
    tools. The programme is the claim whose `investigation_roots` contains the root."""
    programmes = {}
    for path in sorted((ROOT / "frontier/claims").glob("*.toml")):
        try:
            c = tomllib.loads(path.read_text(encoding="utf-8"))
        except (OSError, tomllib.TOMLDecodeError):
            continue
        for r in c.get("investigation_roots") or []:
            programmes[r.strip("/").split("/")[-1]] = c.get("id", "")
    out: dict[str, Investigation] = {}
    for d in sorted((ROOT / "research").glob("*/*/")):
        if not d.is_dir():
            continue
        log = next((d / n for n in ("LOG.md", "README.md") if (d / n).exists()), None)
        title = ""
        if log:
            first = next((ln for ln in log.read_text(encoding="utf-8").splitlines() if ln.strip()), "")
            title = first.lstrip("#").strip()
        inv = Investigation(root=d.parent.name, slug=d.name, programme=programmes.get(d.parent.name, ""), title=title or d.name, log=str(log.relative_to(ROOT)) if log else "")
        if (d / "findings.tsv").exists():
            _, inv.findings = read_tsv(d / "findings.tsv")
        for sub in ("tools", "code"):
            if (d / sub).is_dir():
                inv.tools += [str(p.relative_to(ROOT)) for p in sorted((d / sub).rglob("*")) if p.is_file() and "__pycache__" not in p.parts]
        inv.data_files = sum(1 for p in d.rglob("*") if p.is_file() and p.parent != d and not any(x in p.parts for x in ("tools", "code", "__pycache__")))
        out[inv.key] = inv
    return out


def research_refs(text: str) -> set[str]:
    """Investigation keys ("<root>/<slug>") that a record's text cites by path."""
    return {f"{a}/{b}" for a, b in RESEARCH_REF.findall(text or "")}


def load_vocabularies() -> dict[str, dict[str, str]]:
    """Labels of the codes the inventory uses, from each pinned vocabulary's `codes.tsv`."""
    out: dict[str, dict[str, str]] = {}
    for path in sorted((INV / "vocabularies").glob("*/codes.tsv")):
        _, rows = read_tsv(path)
        out[path.parent.name] = {r["code"]: r["text"] for r in rows if r.get("code") and r.get("text")}
    return out


HEAD = re.compile(r"^\\(bugonpage|amendpage|improvepage|planforpage)\s+(\S+)\s+(.*?)\s*\((\d\d\.\d\d\.\d\d)\)\s*$")
KIND = {"bugonpage": "bug", "amendpage": "amendment", "improvepage": "improvement", "planforpage": "plan"}


def count_errata_heads() -> dict[str, dict]:
    """Per vendored errata TeX file, its entry heads counted by kind.

    Entries on page 0.666 are Knuth's worked example in each file's preamble, not errata.
    Only heads are read (work, page, location, date); entry bodies are never used.
    """
    out = {}
    for path in sorted((ROOT / "sources/knuth/errata").glob("*.textxt")):
        counts = {k: 0 for k in KIND.values()}
        dates = []
        pages = set()
        for line in path.read_text(encoding="latin-1").splitlines():
            m = HEAD.match(line)
            if not m:
                continue
            if m.group(2).startswith("0.666"):
                continue
            counts[KIND[m.group(1)]] += 1
            dates.append(m.group(4))
            pages.add(m.group(2))
        def full(d):
            yy = int(d[:2])
            return (2000 + yy if yy < 60 else 1900 + yy, d)
        ds = sorted(dates, key=full)
        out[path.name] = {
            "counts": counts,
            "total": sum(counts.values()),
            "first": ds[0] if ds else None,
            "last": ds[-1] if ds else None,
            "pages": len(pages),
        }
    return out


def load_alignments() -> list[dict]:
    """Investigation tables that locate printed-edition errata heads in a draft.

    These live in research/ (an investigation's working record), so the site marks every
    row as investigation evidence: provisional, not a resolved erratum.
    """
    out = []
    for path in sorted((ROOT / "research").glob("*/*/data/errata-align-*.tsv")):
        cols, rows = read_tsv(path)
        m = re.fullmatch(r"errata-align-(\w+)\.tsv", path.name)
        if not m:  # a companion table (e.g. errata-align-4f0-pages.tsv) is not a work's alignment
            continue
        al = {"path": str(path.relative_to(ROOT)), "printed": "v" + m.group(1), "kind": "draft-alignment", "columns": cols, "rows": rows}
        # Two investigations can align the same printed work (an early candidate list, then a
        # zone-by-zone table): keep one page per work, preferring the table with verdicts.
        prev = next((o for o in out if o["printed"] == al["printed"]), None)
        if prev is None:
            out.append(al)
        elif "verdict" in cols and "verdict" not in prev["columns"]:
            out[out.index(prev)] = al
    for path in sorted((ROOT / "research").glob("*/*/data/errata-pagecheck.tsv")):
        cols, rows = read_tsv(path)
        work = path.parts[-3].split("-")[0]
        out.append({"path": str(path.relative_to(ROOT)), "printed": work, "kind": "pagecheck", "columns": cols, "rows": rows})
    return out


def master_sha() -> str | None:
    head = ROOT / ".git" / "HEAD"
    try:
        ref = head.read_text().strip()
        if ref.startswith("ref: "):
            p = ROOT / ".git" / ref[5:]
            if p.exists():
                return p.read_text().strip()
            packed = ROOT / ".git" / "packed-refs"
            for line in packed.read_text().splitlines():
                if line.endswith(ref[5:]):
                    return line.split()[0]
        return ref
    except OSError:
        return None


def load() -> Inventory:
    units, work_records = load_units()
    concepts = load_concepts()
    _, registry = read_tsv(ROOT / "sources/registry.tsv")
    surface_path = ROOT / "frontier/surface.tsv"
    _, surface = read_tsv(surface_path) if surface_path.exists() else ([], [])

    works: dict[str, Work] = {}

    def work(wid: str) -> Work:
        if wid not in works:
            works[wid] = Work(id=wid)
        return works[wid]

    for r in surface:
        w = work(r["target"])
        w.surface = r
        w.part = r.get("part")
        w.title, w.title_source = r.get("what"), "frontier/surface.tsv"
    for r in registry:
        wid = r.get("work", "")
        if not re.fullmatch(r"(v\d+[a-z]?(f\d+)?|pf\d+[a-z]?)", wid):
            continue
        w = work(wid)
        w.sources.append(r)
        if w.title is None and r.get("kind") == "text":
            w.title, w.title_source = r.get("title"), "sources/registry.tsv"
    for wid, rec in work_records.items():
        w = work(wid)
        w.record, w.record_comments = rec["data"], rec["comments"]
        w.title, w.title_source = rec["data"].get("title") or w.title, str(rec["path"].relative_to(ROOT))
    for u in units.values():
        work(u.work).units.append(u)
    for w in works.values():
        w.units.sort(key=lambda u: u.sort_key)

    items = {}
    for u in units.values():
        for it in u.items:
            items[it.id] = it

    return Inventory(
        works=works,
        units=units,
        concepts=concepts,
        items=items,
        registry=registry,
        surface=surface,
        errata_rows=load_errata_rows(),
        errata_heads=count_errata_heads(),
        alignments=load_alignments(),
        vocabularies=load_vocabularies(),
        investigations=load_investigations(),
        master_sha=master_sha(),
    )


WORK_ORDER_RE = re.compile(r"(v|pf)(\d+)([a-z]?)(?:f(\d+))?")


def work_sort_key(wid: str) -> tuple:
    """Shelf order: volumes by number, a volume's fascicles after it, drafts by number."""
    m = re.fullmatch(r"v(\d+)([a-z]?)", wid)
    if m:
        return (int(m.group(1)), 0, 0, m.group(2))
    m = re.fullmatch(r"v(\d+)f(\d+)", wid)
    if m:
        return (int(m.group(1)), 1, int(m.group(2)), "")
    m = re.fullmatch(r"pf(\d+)([a-z]?)", wid)
    if m:
        return (4, 2, int(m.group(1)), m.group(2))
    return (99, 9, 0, wid)
