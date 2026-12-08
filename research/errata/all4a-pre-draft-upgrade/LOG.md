# Investigation log: errata-resolution--all4a-pre-draft-upgrade

Append-only. Acquired 2026-12-08 ~02:14Z (session d66bc2a38bea), paths
`research/errata/all4a-pre-draft-upgrade/` and `inventory/errata/all4a-pre.ps.gz/`, mechanism
`errata:all4a-pre:draft-upgrade`. Peer in preference swarm run 20261208T002616Z-793c27
(preference: resolve the remaining errata against freely available drafts). Draws on
research/errata/all4a-pre-resolution and research/errata/err4a-draft-upgrade at 1d367d0d1f.

## Why this range

all4a-pre-resolution left 203 of its 461 rows `provisional`: 201 answers whose section was
assigned from the list's own numbering restarts, the two first-page answers to the Notes on the
Exercises, and p.96 line 6 on the 7.1.1/7.1.2 boundary. The err4a-draft-upgrade, err4f0-pf0a-upgrade
and err4f7-pf7a-upgrade deltas name it as the largest remaining free-draft block. Every section
involved (7, 7.1.1-7.1.4, 7.2.1.1-7.2.1.7) has a pinned free pre-fascicle draft (fasc0a-fasc4b).

## Rule (frozen before any draft answer is read for these rows)

Range: the 203 all4a-pre.ps.gz rows with `standing = provisional` on origin/master 1d367d0d1f.
Sources: the pinned `all4a-pre.ps.gz` and drafts fasc0a, 0b, 0c, 1a, 1b, 2a, 2b, 3a, 3b, 4a, 4b,
fetched into the gitignored `sources/cache/`, each SHA-256 equal to its registry pin, rendered with
Ghostscript pdfwrite and `pdftotext -layout` (page images where symbols matter); for the two
Notes-on-the-Exercises rows also the publisher's free front-matter sample already pinned by err4a
(`research/errata/err4a/data/sources.tsv:v4A_pages_i-16.pdf`), listed here in advance. Volume 4A
itself is not freely available and is not read. Nothing derived from a source is committed beyond
verdicts, locators and our own short notes.

What is provisional is the section (unit) and so the item id's unit part; page, answer number and
date come from the erratum head and are not in question. For each row, look in the draft of the
row's recorded section:
- `reading`: the entry's replaced text (what precedes the arrow) is in the draft answer with the
  head's number. Raise to `observed`.
- `anchor`: the entry adds or wholly replaces material and the same-numbered draft answer carries
  the exact anchor it attaches to (named part, named step, cited formula, quoted final words).
  Raise to `observed`.
- `renumbered`: the replaced text is in the recorded section's draft answers under a different
  number (the drafts predate exercises inserted for 4A). The section is then established by the
  reading; raise to `observed` and record the draft number.
- `page-reading`: the head names no answer; the replaced text is in the recorded section's draft
  answers and in no other draft's answers. Raise to `observed`.
- `subject`: the same-numbered draft answer is unmistakably on the entry's object (same cited
  work, same named object) but no replaced text is quotable. Raise to `observed`, recorded as the
  weaker rule.
- If the reading is found only in a different section's draft, the unit is corrected (a change).
- Otherwise the row stays `provisional` with a reason (typically: material added after the draft).
Accuracy: every `reading`, `renumbered` and `page-reading` verdict is re-checked by a script that
finds the normalised replaced text in the named draft answer; every verdict is checked against the
row's head (page, answer number). Budget: this session, lease to 06:13Z (renewable once), no paid
services.
