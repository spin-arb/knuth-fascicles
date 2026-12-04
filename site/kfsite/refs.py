"""Resolving the inventory's references to pages of the site.

Knuth cites by section number (`algorithm 7.2.2.2C`, `exercise 7.2.2-11`), and a section
number can exist in several works (a draft, a fascicle, a hardcover volume). Resolution
therefore returns every inventoried candidate, each in its own edition, and never picks one.
"""

from __future__ import annotations

import re

from .load import Inventory, Item, Unit, section_key

GITHUB_BLOB = "https://github.com/spin-arb/knuth-fascicles/blob/master/"

KIND_PREFIX = {
    "algorithm": ("algorithm",),
    "program": ("program",),
    "theorem": ("theorem",),
    "lemma": ("theorem",),
    "corollary": ("theorem",),
    "exercise": ("exercise",),
    "figure": ("figure",),
    "table": ("table",),
}

ITEM_PREFIX = {"algorithm": "alg", "program": "prog", "theorem": "thm", "lemma": "lemma", "corollary": "cor"}


def item_url(it: Item) -> str:
    if it.kind == "exercise":
        return f"{it.unit.url}exercises/#{it.anchor}"
    return f"{it.unit.url}#{it.anchor}"


def item_name(it: Item) -> str:
    """A short display name: `Algorithm X`, `Exercise 12`, `Fig. 71`, `Theorem E`."""
    suf = it.suffix
    pre, _, rest = suf.partition("-")
    names = {"alg": "Algorithm", "prog": "Program", "thm": "Theorem", "lemma": "Lemma", "cor": "Corollary", "ex": "Exercise", "fig": "Fig.", "table": "Table", "def": "Definition", "eq": "Equation", "listing": "Listing"}
    if it.kind == "exercise":
        return f"Exercise {it.data.get('n') or rest}"
    return f"{names.get(pre, pre.capitalize())} {rest}"


def units_by_section(inv: Inventory) -> dict[str, list[Unit]]:
    out: dict[str, list[Unit]] = {}
    for u in inv.units.values():
        out.setdefault(norm_section(u.section), []).append(u)
    return out


def norm_section(s: str) -> str:
    return s.replace("´", "'").replace("′", "'").lower().strip()


XREF = re.compile(r"^(algorithm|program|theorem|lemma|corollary|exercise|section|equation|figure|table|step)s?\s+(.+)$", re.I)


def parse_xref(ref: str):
    """`algorithm 7.2.2.2C` -> ('algorithm', '7.2.2.2', 'C'); `exercise 7.2.2-11` ->
    ('exercise', '7.2.2', '11'); `section 7.4.1` -> ('section', '7.4.1', '')."""
    m = XREF.match(ref.strip())
    if not m:
        return None
    kind, rest = m.group(1).lower(), m.group(2).strip()
    if kind in ("exercise", "equation"):
        m2 = re.match(r"^([\d.]+['´′]?)-(\S+)$", rest)
        if m2:
            return kind, m2.group(1), m2.group(2)
        return kind, rest, ""
    if kind == "section":
        return kind, rest, ""
    m2 = re.match(r"^([\d.]*\d['´′]?)([A-Z][A-Za-z$+′'*]*)$", rest)
    if m2:
        return kind, m2.group(1), m2.group(2)
    return kind, rest, ""


def resolve_xref(inv: Inventory, by_section: dict[str, list[Unit]], ref: str) -> list:
    """Every inventoried unit or item the reference can denote, across editions."""
    p = parse_xref(ref)
    if not p:
        return []
    kind, sec, tail = p
    units = by_section.get(norm_section(sec), [])
    if kind == "section" or not tail:
        return list(units) if kind == "section" else []
    out = []
    for u in units:
        for it in u.items:
            if kind == "exercise" and it.kind == "exercise" and str(it.data.get("n")) == tail:
                out.append(it)
            elif kind in ITEM_PREFIX and it.kind in KIND_PREFIX[kind]:
                pre, _, letter = it.suffix.partition("-")
                if pre == ITEM_PREFIX[kind] and letter == tail:
                    out.append(it)
    return out


REG = re.compile(r"sources/registry\.tsv:([A-Za-z0-9._\-]+?)(?=[\s,;)]|$|\s*p\.|\s)")
PATHS = re.compile(r"\b((?:research|inventory|sources|frontier|docs)/[A-Za-z0-9_./\-´′]+[A-Za-z0-9_/])")


def source_anchor(sid: str) -> str:
    return "src-" + re.sub(r"[^A-Za-z0-9]+", "-", sid).strip("-").lower()


def evidence_md(ev: str) -> str:
    """Turn an evidence string into inline notation: registry ids link to the source
    register, repository paths to their file on GitHub; the rest stays as written."""
    if not ev:
        return ""
    ev = str(ev)
    out, pos = [], 0
    pat = re.compile(r"sources/registry\.tsv:([A-Za-z0-9][A-Za-z0-9._\-]*[A-Za-z0-9])|\b((?:research|inventory|frontier|docs)/[^\s,;()]+[^\s,;().])")
    for m in pat.finditer(ev):
        out.append(ev[pos : m.start()].replace("[", "(").replace("]", ")"))
        if m.group(1):
            sid = m.group(1)
            out.append(f"[{sid}](@sources/#{source_anchor(sid)})")
        else:
            out.append(f"[`{m.group(2)}`]({GITHUB_BLOB}{m.group(2)})")
        pos = m.end()
    out.append(ev[pos:].replace("[", "(").replace("]", ")"))
    return "".join(out)


def compact_steps(steps: str) -> str:
    """`X1, X2, ..., X8` -> `X1–X8` when the steps run consecutively."""
    if not steps or steps in ("unknown",):
        return steps or ""
    parts = [s.strip() for s in steps.split(",") if s.strip()]
    m = [re.fullmatch(r"([A-Za-z]+[′'´$+]*)(\d+)", p) for p in parts]
    if len(parts) > 2 and all(m) and len({x.group(1) for x in m}) == 1:
        nums = [int(x.group(2)) for x in m]
        if nums == list(range(nums[0], nums[0] + len(nums))):
            return f"{parts[0]}–{parts[-1]} ({len(parts)} steps)"
    return steps


def sort_units(units):
    return sorted(units, key=lambda u: (section_key(u.section), u.work))
