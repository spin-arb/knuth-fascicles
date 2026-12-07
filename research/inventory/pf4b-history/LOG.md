# Investigation log: fascicle-inventory--pf4b-history

Append-only. Acquired 2026-12-07 ~08:58Z (session af20a4694650), paths
`research/inventory/pf4b-history/` and `inventory/units/pf4b/`, mechanism `units:pf4b`. Peer in
preference swarm run 20261207T085644Z-435f7e (preference: the 7 December campaign leads,
docs/campaigns/2026-12-07.md). Chosen as lead 4: `fasc4b.ps.gz` was pinned in
sources/registry.tsv but had no surface row and no unit record, the only pinned pre-fascicle so.

## Frozen before writing records (2026-12-07 ~09:05Z)

**Range.** Section 7.2.1.7 as printed in pre-fascicle 4b (`sources/registry.tsv:fasc4b.ps.gz`,
sha256 95204027..., title verso "Zeroth printing (revision 7), 28 October 2005", copyright 2004,
preface dated 12 October 2004). One unit record `inventory/units/pf4b/7.2.1.7.toml` (run-in
subsections, lettered algorithms in text and answers, figures, tables, equation span,
cross-references, defines/uses against existing concept records) and an exercise sidecar.

**Sources allowed.** The pinned PostScript, fetched into `sources/cache/` and digest-checked
(match). Conversion is a reading aid only: `pf1a-bitwise/tools/repair_glyphs.py` (applies
unchanged), Ghostscript `pdfwrite` (installed for this session), Poppler `pdftotext -raw` and
`-layout`, page images from `pdftoppm`, glyph advances from pdfplumber. Nothing derived is committed.

**Completeness and accuracy rule.** Every run-in heading, lettered algorithm, theorem, figure and
table the draft shows is listed with its printed page; all exercises carry number, page, rating,
recommended mark and answer page (or `none printed`); every `uses` link names a concept record
that exists and a page where the draft discusses it. Pages are the draft's own; nothing is
asserted about Fascicle 4's or Volume 4A's pagination. No prose, exercise or answer is
transcribed. New concept records are out of range (the section is a historical survey).

**Accuracy check before integration.** Every locator (whole population, not a sample) re-read in
the independent `pdftotext -layout` text; any disagreement read in the page image.

**Budget.** This session (lease to 16:58Z), no paid services, network only for Knuth's site.

## Attempt 1 (~09:00-09:30Z): pin, convert, locate structure

Pin verified. PDF 42 pages; printed page = PDF page - 5 (pp.i-iv front matter; the section opens
on p.0 under the chapter running head "COMBINATORIAL ALGORITHMS (F4B)"). Main text pp.0-25,
EXERCISES head p.25, "SECTION 7.2.1.7" answers pp.28-33, INDEX AND GLOSSARY pp.34-37.

Run-in heads. The text layer carries no font names (Type 3 bitmap fonts, all reported as
`unknown`), so bold could not be read directly. Rescue: for each line, compare each leading
letter's glyph advance with the commonest advance of the same letter on that page; a leading run
wider by more than 6% is the bold face. This found 13 heads (Indian prosody p.1, Early lists of
permutations p.4, Seki's list p.6, Lists of combinations p.6, Rolling dice p.7, Ramon Llull p.8,
The null case p.13, The work of Nārāyaṇa p.13, Permutable poetry p.14, Set partitions p.17,
Integer partitions p.19, Hindenburg's hype p.21, After 1950 p.24). Two line-initial phrases that
look like heads in plain text ("Algebra." p.16 and "Cayley." p.23) are not bold; the p.23 page
image confirms "Cayley." is the end of a sentence plus the next sentence's subject, and the p.24
image confirms "After 1950." is bold. (A first crop-by-coordinate attempt to show the lines as
images failed: pdfplumber reports near-zero glyph heights for these fonts, so crops landed on the
wrong lines.) The page index of that glyph pass was off by one (0-based list index minus 5);
corrected against the form-feed split, where every head was then located exactly once.

Items. `tools/structure.py` (adapted from pf4a-trees) reads the raw text: 32 exercises (10
recommended, 1 research-level: 22 [M40]), answers 1-32 all printed, equations (1)-(35) on pp.0-23,
Figs. 44-47 (no Fig. 43 in this draft), Table 1 p.4 (Donnolo's permutations), and one lettered
algorithm, steps N1-N5 in answer 16 (compositions with parts at most q; exercise 16 credits
Nārāyaṇa Paṇḍita, 1356). No algorithm or theorem is stated in the main text. Cross-references:
the pf4a regex, widened to `Sections`, `Table` and line-broken "Algo- rithm", gives 38.

Preface p.iv lists exercises 2, 8, 10, 17, 20, 26, 27 as credit queries and says answer 6 poses
two unresolved historical problems; recorded in the sidecar's `knuth_lists` column.

`uses` (concept record, page, what the draft does there): de-bruijn-cycle p.3 (earliest known
binary de Bruijn cycle, in Indian prosody); plain-changes p.5 (history of plain changes in
England); combination p.6 (Lists of combinations); multiset-combination p.13 (the twelvefold-way
multicombinations); set-partition p.17 (Set partitions); stirling-subset-number p.18; integer-partition
p.19 (Integer partitions); catalan-number p.23; nested-parentheses p.23; restricted-growth-string
p.32 (an answer). Considered and not linked: bell-number (p.19 names Bell numbers only as
something not discovered), gray-binary-code (p.12 speaks of the Gray-code order of plain
changes), universal-cycle-of-permutations (Schillinger's cycle (13) is of 2-combinations).
`defines` is empty.

## Accuracy check (~09:40Z)

`tools/accuracy_check.py LAYOUT .` over the whole population (exercise heads with rating and
recommended mark, answer starts, Algorithm N's first step, run-in heads, figures, Table 1, all 35
equations, the 10 `uses` pages): first pass 119/130. Disagreements were extraction, not record,
errors: `-layout` prints some ratings on the line above or below an empty `[ ]` (9 exercises),
"14.ABC" has no space after the answer number, and "EXERCISES" is upper case. The rendered page
images of pp.25-27 were read: all ten recommended marks (2, 8, 10, 14, 22, 24, 26, 27, 28, 29) and
all ratings agree with the records. The checker now accepts a rating that begins an adjacent line,
an answer number followed directly by a capital, and case-insensitive heads: **130/130**.

`software/validate/validate.py`: 0 problems. `frontier.py check`: 0 errors.

## Not done (next steps)

- Align err4f4's 7.2.1.7 rows (located by page zone in errata-resolution--err4f4-resolution) with
  this draft's items, in the format of the 4f2/4f3 alignments; the pf4b surface row's errata
  column says `unknown` until then.
- Printed Fascicle 4 / Volume 4A unit for 7.2.1.7 with an alignment to this draft (campaign lead 2).
- Concept records for the history itself (e.g. the I Ching's King Wen ordering, Llull's
  combinatorial wheels, genji-ko) were out of the frozen range.

## Attempt 2 (~09:45-10:05Z): err4f4's 7.2.1.7 rows aligned with the draft

A next step named above, inside this investigation's own paths (a data file here and the pf4b
surface row; the err4f4 records in inventory/errata/ are not edited). Frozen rule: every err4f4
row whose unit is v4f4:7.2.1.7 (plus the p.111 row at the end of those answers) gets a draft page
under a zone offset; a row naming an item is `exact` only if the draft prints that item on that
page; a page-and-line row is `exact (page reading)` only if a reading the erratum replaces is on
the mapped draft page; where the erratum introduces new words, they must be absent from the
whole draft. Keywords are taken from the row's summary, not transcribed.

Offsets inferred from the item rows and then tested on all 23: printed Fascicle 4 pp.50-75 =
pf4b + 48 (eq. (10) p.54/6, eq. (11) p.55/7, Fig. 44 p.57/9, exercises 15 and 17 p.74/26, 28
p.75/27) and pp.106-111 = pf4b + 78 (answers 4, 6, 8, 9, 12, 22, 26). Result
(`tools/align_err4f4.py`, `data/errata-align-4f4.tsv`): 14 exact by item, 8 exact by page
reading, 1 page-only (4f4.111 adds quotations at the bottom of a page; the draft's p.33 ends the
answers, consistent but not a reading). Readings: 11 of 11 replaced readings present on the mapped
draft page, 8 of 8 introduced readings absent from the draft. Notable: the draft already carries
two errors that err4f4 later corrects in print, exercise 17 pointing to exercise 15's algorithm
(4f4.74) and answer 22 citing exercise 20(c) (4f4.109); and its Fig. 44 is the number that 4f4.57
renumbers to 64. A first run missed "Bhaskara" because the macron is a control byte in the text
layer; the pattern now allows one non-word byte. So within 7.2.1.7 the printed Fascicle 4
(2006) kept this draft's pagination exactly, up to a constant shift per zone.
