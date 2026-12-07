# errata-resolution--err4b-resolution: every entry of Knuth's Volume 4B errata, resolved

**Question.** Resolve every entry of `sources/knuth/errata/err4b.textxt` (changes to the Volume 4B
hardcover, *Combinatorial Algorithms, Part 2*, 2022: Mathematical Preliminaries Redux and Sections
7.2.2-7.2.2.2, the material of Fascicles 5 and 6) into `inventory/errata/err4b.textxt/` rows:
located, classified, linked to existing concept records, summarised in our own words. Campaign
lead 1 of `docs/campaigns/2026-12-07.md`; it takes over the mechanism `errata:err4b.textxt:all` of
an earlier hold that expired on 7 December at 01:06Z without leaving records.

**Frozen rule and budget (set before reading the entry bodies).** Source: the vendored file,
SHA-256 `bb2ae47e...8994` (= `sources/registry.tsv:err4b.textxt`, asserted by
`tools/build_rows.py`), all pages. Every entry gets exactly one row except Knuth's four worked
examples on page 0.666. Each row is located (unit and item, or a stated reason), classified (kind
from the macro; nature from the schema vocabulary), linked (existing concept ids, or `none`) and
summarised without transcribing the change. Allowed evidence: the vendored file; the free
publisher contents of Volume 4B (`data/sources.tsv`); the pf8a contents page already recorded; the
err4f5 and err4f6 files and rows (for carry-overs). The repository holds no copy of Volume 4B, so
no line of the book is read. Checks before integration: an independent re-parse of every head
agrees on kind, page and date; a seeded re-read of 20 rows against the TeX agrees on location and
kind. Budget: one session (the 8-hour lease).

## Result

244 entry heads: ordinals 1-4 are the page-0.666 worked examples, so **240 rows**: 114 bugs,
104 amendments, 22 improvements, no plans.

| zone (printed 4B pages) | file | rows |
|---|---|---|
| front matter, MPR text and exercises (ix-29) | `pfront-29.tsv` | 11 |
| 7.2.2 and 7.2.2.1 text and exercises (30-184) | `p30-184.tsv` | 53 |
| 7.2.2.2 text and exercises (185-369) | `p185-369.tsv` | 25 |
| answers for Notes, MPR, 7.2.2, 7.2.2.1 (370-548) | `p370-548.tsv` | 107 |
| answers for 7.2.2.2, Appendices B-E, index (549-714) | `p549-714.tsv` | 44 |

Units: 128 rows in 7.2.2.1, 55 in 7.2.2.2, 20 in 7.2.2, 17 in MPR, 6 Appendix E, 4 Appendix B,
2 Appendix D, 2 index, 3 front matter, 2 preface, 1 Notes on the Exercises. Natures: math 47,
answer 47, wording 34, bibliography 24, exercise 23, typo 17, notation 11, cross-ref 10,
algorithm 10, history 6, new-text 4, figure 4, table 2, index 1. 37 rows link a concept record
(Algorithms 7.2.2E, 7.2.2W, 7.2.2.1C, M, P, X, 7.2.2.2C; dancing links, XCC, exact cover, option
preprocessing, watched literals, unit propagation, pure literals, CDCL, Langford pairs, sudoku,
Horn functions, Stirling subset numbers, the nu/lambda/rho functions and others).

## Evidence for page-to-section location

**Text, appendices, index.** The publisher's free product page gives the Volume 4B contents with
start pages (`data/sources.tsv`; pinned by digest of this retrieval): Preface v, Notes on the
Exercises xi, Mathematical Preliminaries Redux 1, 7.2.2 p.30, 7.2.2.1 p.65, 7.2.2.2 p.185,
Answers p.370, Appendices A-E pp.656, 660, 666, 667, 671, Index and Glossary p.674. The section
starts agree with the pf8a contents page (7.2.2 at 4B p.30, 7.2.2.1 at 65, 7.2.2.2 at 185), and
Knuth's file itself carries the comment `ANSWERS BEGIN ON PAGE 370`. `data/sections.tsv` turns
these into page spans.

**Answers.** The contents give only the start of the Answers. The section of an answer page comes
from the file's own answer numbering, which restarts at each section in the volume's order:
Notes answer 2 and MPR answers 1-144 on pp.370-397; 7.2.2 answers 10-69 on pp.398-411; 7.2.2.1
answers 20-449 on pp.419-548; 7.2.2.2 answers 5-521 on pp.549-653. Every row on an answer page
lies inside one of these spans. Consistency checks: in 23 (section, number) pairs an exercise row
and an answer row both occur, and every exercise lies in its section's text span and every answer
in that section's answer span; eight of them change the same content on both sides (snake for
snake-in-the-box in 172 and 306, a_i to r_i in 175, twintree in 372, the cage puzzles 398-399,
the hidato clues in 408, W(3,k) in the new exercise and answer 5 of 7.2.2.2, the Life path in 68).

**Standing.** 237 rows `observed` for their unit (contents span, or answer span bracketed by
numbered answers of the same section); the item is the one Knuth's head names (exercise,
answer, equation, algorithm step, table, figure), or the printed page and line. 3 rows
`provisional` (`data/standing.tsv` gives the basis per row): two on page xiv, which the contents
do not place, and one line-only locator on page 397, the boundary page between the MPR and 7.2.2
answers.

**Hardcover locators not checked.** No row's page or line was seen in the book. The 66 rows whose
item is only a page and line (`data/hardcover-check.tsv`) need a copy of Volume 4B, which the
repository does not hold, to tie the line to a numbered item; rows naming an exercise, answer,
equation, step, table or figure are tied to that item by Knuth's head.

**Carry-overs from Fascicles 5 and 6: none.** `tools/carryover.py` compares every change body with
every err4f5 and err4f6 body: no err4b entry repeats a fascicle entry (at ratio 0.9 only one-line
rating changes pair up, by template). err4b starts afresh at the 2022 hardcover (its earliest dates
are 2022-07-23 for the index changes and 2022-08-15 for page 662); the fascicle errata are not restated, which is consistent with (but does
not prove) err4f5's inferred incorporation of the fascicle corrections into the first printing.

**Incorporation.** The file says most of its corrections are already in recent printings, and a
note after `\bye` says the next printing will be the 5th; it does not say which entries, so every
row carries `unknown (the file says most corrections are already in recent printings, not which)`.
The index entry's lines carry TeX comments naming printings (2nd, 3rd, 4th); they are not used.

**Head anomalies, reported as printed.** Ordinal 186 prints the work code `a4b` for `4b` (page
532, answer 398(b)); ordinal 151 prints the date `(23.3.16)` with a one-digit month (the err4f6
parser accepts it). A commented-out bug for page 192 (lines 553-555) is not an entry. After `\bye`
the file lists 23 further minor changes "not listed above" and one pending "to appear" article;
these are notes outside the macro entries and get no rows here.

## Checks

The vendored file matches its pin. Independent re-parse: all 240 rows agree with
`research/inventory/initial-research-surface/data/errata-heads.tsv` on kind, date and page.
`software/validate/validate.py`: 0 problems. Re-read of 20 rows drawn with seed 20261208 (13, 35,
47, 64, 72, 86, 98, 119, 135, 137, 140, 142, 158, 162, 163, 170, 172, 177, 219, 225) against the
TeX: 20/20 agree on location and kind. This is the author's check, not a second reader's.

## Reproduce

`python3 research/errata/err4b-resolution/tools/build_rows.py` from the repository root (writes
the five TSVs, `data/standing.tsv` and `data/hardcover-check.tsv`);
`python3 research/errata/err4b-resolution/tools/carryover.py > research/errata/err4b-resolution/data/carryover.tsv`.
