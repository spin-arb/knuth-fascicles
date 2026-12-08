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

## Attempt 1 (02:15-03:20Z): reading the 203 rows

All twelve sources fetched and digest-checked (equal to their registry pins); Ghostscript installed
for pdfwrite; `pdftotext -layout`. Both text layers drop the letter c and the fi/ff/fl ligatures,
and the list's maps-to arrow renders as a lone `y`; `tools/entries.py` pairs each provisional row
with its rendered entry by page, date and location (203 of 203; three heads needed the location
or the bug mark to separate same-page entries, and one head carries a stray control byte).
`tools/draftans.py` splits each draft's answers by number (pf3b: 7.2.1.4's, then 7.2.1.5's).
`tools/match.py` and a scratch viewer printed, per row, the entry and the hit line in the
same-numbered draft answer; every verdict was then decided by reading those lines (and, where the
first lines did not settle it, the whole answer).

Result: 161 direct verdicts (`data/verdicts.tsv`): 106 reading, 16 anchor, 14 page-reading, 25
subject. No `renumbered` case arose. Two subject rows use the publisher's sample, as listed in the
frozen rule: exercise 2 and exercise 3 of the Notes on the Exercises.

**Deviation 1 (page-reading on a text page).** :81 (p.96 line 6) is in the text, not the Answers;
the frozen `page-reading` rule was written for answers. Its replaced text is in pf0b's exercise
132(a) (the 7.1.1 draft's last exercise) and in no other draft, so the row's unit is corrected from
7.1.2 to 7.1.1 and it is observed. Recorded here as an application of the rule outside the range it
named.

**Deviation 2 (rule extension after reading: `bracket`).** After the direct verdicts many rows
without a quotable replaced text (additions, short formula changes) sat on pages strictly between
two observed rows of the same section. Volume 4A's Answers give each section's answers as one
contiguous run in section order, so such a page belongs to that section. `tools/bracket.py` applies
this with anchors from err4a and all4a-pre observed rows on pp.514-817 (bracket rows themselves are
never anchors; a page that also holds another section's anchor is skipped): 36 rows, 0 unit
changes. This rule was not frozen in advance; it is a deduction from the observed rows, recorded as
the weakest standing basis in this set, and `tools/check.py` re-verifies each from non-bracket
anchors.

Changed after first writing: :413 was first recorded against pf2b; its section is 7.2.1.3 and the
draft pf3a (corrected before applying). :326 ('six operations', p.608) was first a page-reading,
but the phrase also occurs in pf0c, so the uniqueness test fails; it is settled by bracketing instead.

Checks: `tools/check.py` re-reads all 197 verdicts: row, standing and unit applied; item ends in
the head's answer number; for reading and page-reading rows a fragment of the replaced text (head or
tail, 14 normalised characters) is in the named answer or draft and, for page-reading, in no other
draft; bracket rows hold. 46 rows have no searchable fragment of 6 or more characters (short
formula or number changes) or are listed as eye-only with a reason (:290 subscripts on their own
line, :307 an interleaved table, :334 primes inside an elision); those rest on the hand reading.
0 problems. `software/validate/validate.py`: 0 problems.

Not changed (outside this investigation's paths): err4a:54, :55 and :76 (see findings.tsv), and the
v4a unit records' errata-row counts after :81 moves from 7.1.2 to 7.1.1.
