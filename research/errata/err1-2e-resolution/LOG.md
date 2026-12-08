# errata-resolution--err1-2e-resolution: log

Append-only. Times UTC, 8 December 2026. Run 20261208T075708Z-9dcd00.

## 08:15Z frozen rule (before reading any entry body; only the heads table and the archival decision have been read)

**Source.** `err1-2e.ps.gz` (registry row err1-2e.ps.gz, SHA-256 fdcdb6d6...05de26), fetched into
`sources/cache/` and digest-checked (match), rendered `gs -sDEVICE=pdfwrite` and dumped
`pdftotext -layout` (3688 lines). Heads: the all1-prepre extractor
(`research/errata/all1-prepre-resolution/tools/heads.py`, unchanged) re-run on this rendering gives
a table identical to `research/errata/archival-edition-changes/data/err1-2e.heads.tsv` (510 heads;
the first three ordinals are the worked examples on p.666; 507 entries, ords 4-510).

**Rule: as frozen for err3-1e** (research/errata/err3-1e-resolution/LOG.md 08:01Z and its 08:03Z
amendment), with work `v1e2`. No free pagination source for Volume 1, 2nd edition, is known
(archival decision: GVK enrichment found none), and the 3rd-edition contents are a different
pagination, so they are not used to place 2nd-edition pages. In short:
- anchors are entries that name the section containing their own change: A1 a heading, title or
  running head of S; A2 an item named with its own section number as the thing changed; A3 an
  answer naming its exercise's section; A4 a plan or note naming its own section as subject; A5 an
  entry that names an item with its section and its 1st... here 2nd-edition page (a page anchor);
  never a cross-reference from changed text;
- LCA rule: a row lies in the lowest common section of the nearest anchors on each side in list
  order; one side only, the work `v1e2`; a page anchor is ignored for rows on its own page;
- answers: a section only if the same section anchors both sides, else `v1e2:answers`;
- zones (front matter, text, answers, appendices/index) are decided from the list's own order and
  bodies, recorded before rows are built; front matter and unnamed back matter at work level,
  page item; items (`ex-N` etc.) only in the deepest section named by an anchor, else the page;
- anchor order check: anchors in each zone never go backwards in section order; violators removed
  with a reason.

**incorporated.** The archival decision read err1-2e's introduction as implying that its changes
went into the 3rd edition (it calls the 3rd edition's other changes additional). Bugs and
amendments: `v1 3rd ed. (implied by the list's introduction; not checked row by row)`. Plans:
`unknown`, unless the free 3rd-edition contents (research/errata/v1-v3-contents-units/data/
contents-v1.tsv) settle one (a planned section present or absent there).

**Checks, frozen.** As for err3-1e: one row per entry, ids 4..510, head fields reproduced; units
re-derived independently from `data/anchors.tsv`; 20 rows by `random.Random(20261208)` re-read,
at least 18 agreeing on location and kind; validator passes; anchor order check.

**Budget.** This session (lease to about 13:20Z). Unfinished range handed off with its next ordinal.
