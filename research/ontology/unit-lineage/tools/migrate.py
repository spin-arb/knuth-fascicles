"""Migrate unit records' `incorporated_into` to the frozen lineage rule (LOG.md, R1-R5).

Edits only the `incorporated_into = ...` line of each listed record, keeping every other byte.
With --write, edits the records and writes data/migration.tsv (unit, file, old line, new line).
Without it, a dry run: prints what would change and writes nothing. It never replaces an existing
table with an empty one, so a re-run after migration keeps the evidence of the first.

Usage: python3 -I research/ontology/unit-lineage/tools/migrate.py [--write]
"""
import datetime as dt
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
UNITS = ROOT / "inventory" / "units"
OUT = Path(__file__).resolve().parents[1] / "data" / "migration.tsv"
HARDCOVER = ("v1", "v2", "v3", "v4a", "v4b")
WAS = "was {old} before 2026-12-08 (research/ontology/unit-lineage)"
TAOCP = "taocp.html (sources/registry.tsv, sha256 bf8700b1)"

# R1: a draft names the printed fascicle unit that published it. Basis: the printed unit's own
# record derives its pages from this draft (draft_predecessor, aligned_from, draft cross_ref or
# per-subsection draft keys), and the hardcover unit names that printed unit as fascicle_predecessor.
TO_FASCICLE = {
    "pf0b:7.1.1": ("v4f0:7.1.1", "v4f0:7.1.1 maps its printed zone from this draft (cross_refs, notes) and v4a:7.1.1 names v4f0:7.1.1 as fascicle_predecessor"),
    "pf0c:7.1.2": ("v4f0:7.1.2", "v4f0:7.1.2 maps its printed zone from this draft (cross_refs, notes) and v4a:7.1.2 names v4f0:7.1.2 as fascicle_predecessor"),
    "pf1a:7.1.3": ("v4f1:7.1.3", "v4f1:7.1.3 keys every subsection to this draft (draft = pf1a:7.1.3) and v4a:7.1.3 names v4f1:7.1.3 as fascicle_predecessor"),
    "pf1b:7.1.4": ("v4f1:7.1.4", "v4f1:7.1.4 keys every subsection to this draft (draft = pf1b:7.1.4) and v4a:7.1.4 names v4f1:7.1.4 as fascicle_predecessor"),
    "pf4a:7.2.1.6": ("v4f4:7.2.1.6", "v4f4:7.2.1.6 names this draft as draft_predecessor and v4a:7.2.1.6 names v4f4:7.2.1.6 as fascicle_predecessor"),
    "pf4b:7.2.1.7": ("v4f4:7.2.1.7", "v4f4:7.2.1.7 names this draft as draft_predecessor and v4a:7.2.1.7 names v4f4:7.2.1.7 as fascicle_predecessor"),
    "pf2a:7.2": ("v4f2:7.2", "v4f2:7.2 maps its page from this draft (notes) and v4a:7.2 names v4f2:7.2 as fascicle_predecessor, pf2a:7.2 as aligned_from"),
    "pf2a:7.2.1": ("v4f2:7.2.1", "v4f2:7.2.1 maps its page from this draft (notes) and v4a:7.2.1 names v4f2:7.2.1 as fascicle_predecessor, pf2a:7.2.1 as aligned_from"),
    "pf2a:7.2.1.1": ("v4f2:7.2.1.1", "v4f2:7.2.1.1 names this draft as draft_predecessor (research/inventory/v4f2-printed-units/data/item-alignment.tsv)"),
    "pf2b:7.2.1.2": ("v4f2:7.2.1.2", "v4f2:7.2.1.2 names this draft as draft_predecessor (research/inventory/v4f2-printed-units/data/item-alignment.tsv)"),
    "pf3a:7.2.1.3": ("v4f3:7.2.1.3", "v4f3:7.2.1.3 names this draft as draft_predecessor (research/inventory/v4f3-printed-units)"),
    "pf3b:7.2.1.4": ("v4f3:7.2.1.4", "v4f3:7.2.1.4 names this draft as draft_predecessor (research/inventory/v4f3-printed-units)"),
    "pf3b:7.2.1.5": ("v4f3:7.2.1.5", "v4f3:7.2.1.5 names this draft as draft_predecessor (research/inventory/v4f3-printed-units)"),
    "pf7a:7.4.1.2": ("v4f7:7.4.1.2", "v4f7:7.4.1.2 is aligned to this draft page for page (aligned_from; draft_item keys)"),
    "pf7a:7.5.1": ("v4f7:7.5.1", "v4f7:7.5.1 is aligned to this draft page for page (aligned_from)"),
}
# R3: a printed fascicle unit named as fascicle_predecessor by a hardcover unit points back to it.
TO_HARDCOVER = {
    "v4f2:7.2": ("v4a:7.2", "v4a:7.2 names this unit as fascicle_predecessor"),
    "v4f2:7.2.1": ("v4a:7.2.1", "v4a:7.2.1 names this unit as fascicle_predecessor"),
}
# R2 pending: the next stage is announced in taocp.html and not published.
PENDING_4C = "Volume 4C 'is currently represented by Volume 4 Fascicle 7'; {sec} is in the outline of 'the remaining subvolumes, currently in preparation'"
PENDING_DRAFT = "{sec} is in the outline of 'the remaining subvolumes, currently in preparation'; no printed fascicle contains it"
PENDING = {
    "v4f7": "Volume 4C 'is currently represented by Volume 4 Fascicle 7' and is not published",
    "v4f7:7.2.2.3": PENDING_4C.format(sec="7.2.2.3"),
    "v4f7:7.4.1.2": "an excerpt printed ahead of its section; " + PENDING_DRAFT.format(sec="7.4.1.2").replace("no printed fascicle contains it", "no printed volume contains the section"),
    "v4f7:7.5.1": "an excerpt printed ahead of its section; " + PENDING_DRAFT.format(sec="7.5.1").replace("no printed fascicle contains it", "no printed volume contains the section"),
    "pf8a:7.2.2.4": PENDING_DRAFT.format(sec="7.2.2.4") + "; Pre-Fascicle 8a is offered 'for alpha-testing'",
    "pf8b:7.2.2.5": PENDING_DRAFT.format(sec="7.2.2.5"),
    "pf9b:7.2.2.8": PENDING_DRAFT.format(sec="7.2.2.8") + "; Pre-Fascicle 9b is offered 'for alpha-testing'",
    "pf9c:7.2.2.9": PENDING_DRAFT.format(sec="7.2.2.9"),
    "pf12a:7.4": PENDING_DRAFT.format(sec="7.4"),
    "pf12a:7.4.1": PENDING_DRAFT.format(sec="7.4.1"),
    "pf12a:7.4.1.1": PENDING_DRAFT.format(sec="7.4.1.1"),
    "pf12a:7.4.1.2": PENDING_DRAFT.format(sec="7.4.1.2") + "; its excerpt v4f7:7.4.1.2 is printed but the section is not",
    "pf14a:7.5": PENDING_DRAFT.format(sec="7.5"),
    "pf14a:7.5.1": PENDING_DRAFT.format(sec="7.5.1") + "; its excerpt v4f7:7.5.1 is printed but the section is not",
}
V1F1 = "'MMIX will also take the place of MIX in all subsequent editions of Volumes 1, 2, and 3'; no such edition is published"
for sec in ("1.3´", "1.3.1´", "1.3.2´", "1.3.3´", "1.4´", "1.4.1´", "1.4.2´", "1.4.3´"):
    PENDING[f"v1f1:{sec}"] = V1F1
PENDING["v1f1"] = V1F1

LINE = re.compile(r'^incorporated_into = ("(?:[^"\\]|\\.)*")(.*)$', re.M)


def plan():
    rows = []
    for f in sorted(UNITS.glob("*/*.toml")):
        text = f.read_text(encoding="utf-8")
        d = tomllib.loads(text)
        uid, work, old = d["id"], d["work"], d["incorporated_into"]
        m = LINE.search(text)
        assert m, f
        new = basis = None
        if work in HARDCOVER:
            if old != "none":
                new, basis = "none", ""  # a hardcover volume: the last stage modelled
        elif uid in TO_FASCICLE:
            new, why = TO_FASCICLE[uid]
            # keep the old provisional basis, add the immediate-stage basis
            oldc = m.group(2).strip().lstrip("#").strip()
            oldc = re.sub(r";?\s*(Volume 4A|Volume 4A and Fascicle 1|Fascicle 0 \(2008\) and Volume 4A \(2011\)) pagination not established", "", oldc)
            oldc = oldc.replace("a pre-fascicle precedes its hardcover volume; not yet incorporated", "").strip()
            parts = ["provisional; immediate next stage (inventory/README.md, Lineage)", f"basis: {why}"]
            if oldc:
                parts.append(f"earlier basis: {re.sub(r'^provisional;\s*(basis:\s*)?', '', oldc)}")
            parts.append(WAS.format(old=repr(old).replace("'", "")))
            basis = "; ".join(parts)
        elif uid in TO_HARDCOVER:
            new, why = TO_HARDCOVER[uid]
            basis = f"provisional; basis: {why}; Fascicles 0-4 became Volume 4A (2011); " + WAS.format(old=old)
        elif uid in PENDING:
            new = "pending"
            basis = f"observed: {TAOCP}: {PENDING[uid]}; " + WAS.format(old=old)
        if new is None or new == old:
            continue
        newline = f'incorporated_into = "{new}"' + (f"  # {basis}" if basis else "")
        rows.append((f, uid, m.group(0), newline, m))
    return rows


def main(argv):
    rows = plan()
    write = "--write" in argv
    table = "unit\tfile\told_line\tnew_line\n" + "".join(
        f"{uid}\t{f.relative_to(ROOT)}\t{oldline}\t{newline}\n" for f, uid, oldline, newline, m in rows)
    if not write:
        sys.stdout.write(table)
        print(f"{len(rows)} records to migrate (dry run; nothing written)", file=sys.stderr)
        return
    if not rows:
        print(f"0 records to migrate; {OUT.relative_to(ROOT)} left as it is")
        return
    for f, uid, oldline, newline, m in rows:
        text = f.read_text(encoding="utf-8")
        assert text.count(oldline) == 1, f
        f.write_text(text.replace(oldline, newline), encoding="utf-8")
    if OUT.exists():  # a later run: keep the first table, add a dated one beside it
        out = OUT.with_name(f"migration-{dt.date.today().isoformat()}.tsv")
    else:
        out = OUT
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(table, encoding="utf-8")
    print(f"{len(rows)} records migrated; table {out.relative_to(ROOT)}")


if __name__ == "__main__":
    main(sys.argv[1:])
