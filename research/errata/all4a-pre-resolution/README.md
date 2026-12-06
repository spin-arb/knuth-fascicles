# errata-resolution--all4a-pre-resolution: Knuth's earliest Volume 4A errata (2011 to Feb 2022), resolved

**Question.** Resolve every entry of the archival list `all4a-pre.ps.gz` ("Earliest errata to
Volume 4A", last updated 9 February 2023; every change in it has been made in later printings)
into `inventory/errata/all4a-pre.ps.gz/` rows: located, classified, linked, summarised in our own
words. It complements `err4a.textxt` (changes since the 2022 printing), resolved in
`research/errata/err4a/`. This is the first PostScript-only errata list resolved; all fourteen
vendored TeX files were resolved or held when this was taken (6 December 2026).

**Frozen rule and budget (set before reading the entries).** Source: `sources/registry.tsv` row
`all4a-pre.ps.gz` (224,630 bytes, SHA-256 `b2926739...2f40d`), fetched into the gitignored
`sources/cache/` and digest-checked (match). One row per entry except the four page-0.666 worked
examples. Located = unit and item, or a page locator; classified = kind from the list's own
typographic conventions, nature from the schema vocabulary; linked = existing concept ids or
`none`; summarised without transcribing. Allowed evidence: the pinned list; the Volume 4A
contents page ranges already pinned by err4a (`research/errata/err4a/data/sources.tsv`, the
publisher's free front-matter sample); existing inventory records. Check before integration: an
independent second extraction of every head agrees on page, date and bug mark; at least 20 random
rows re-read against a rendering of the source agree on kind and location. Budget: one session.

## Method

1. `gunzip -k` and `gs -q -sDEVICE=pdfwrite -o all4a-pre.pdf all4a-pre.ps` in `sources/cache/`.
2. `tools/heads.py` finds the 465 heads (4 worked examples + 461 entries) by layout, because the
   fonts are Type 3 bitmaps with no names. Kind follows the conventions the list states on its
   first page: a pointing-triangle mark before the page number is a **bug**; a dotted leader is a
   **plan**; the smaller slanted head type (glyph `P` advance 6.24pt rather than 7.8pt or 7.2pt)
   is an **improvement**; otherwise an **amendment**. Output: `data/heads.tsv` (head fields only,
   no entry text). `printed_key` is the head without the bug mark and leader dots (the kind
   column carries them), minus signs restored, date in parentheses.
3. Entry bodies were read from the same rendering (glyph map in `heads.py`) in a scratch file that
   is not committed; `data/annotations.psv` holds our locations, natures, concept links and
   summaries; `tools/build_rows.py` joins them into the inventory rows and checks them.

## Location evidence

Text pages: Volume 4A contents (via err4a): 7 p.1; 7.1.1 p.47; 7.1.2 p.96; 7.1.3 p.133; 7.1.4
p.202; 7.2.1.1 p.281; 7.2.1.2 p.319; 7.2.1.3 p.355; 7.2.1.4 p.390; 7.2.1.5 p.415; 7.2.1.6 p.440;
7.2.1.7 p.486; Answers p.514; Appendices A-D p.818, 822, 828, 830; Index p.834; Preface from p.v
and Notes on the Exercises from p.xi. Front matter, text and back-matter rows are `observed`. On a
section's start page, exercises that end the previous section are assigned to it (pp.133 and 202:
7.1.2 exercises 86-87 and 7.1.3's new exercise 219). One row on a start page (p.96 line 6) could
be either side and is `provisional`.

Answer pages: no free source gives each section's answer span. Sections were assigned from the
list's own sequence (answer numbers restart at section boundaries and rise monotonically inside
each assigned section) and topic, and agree with every err4a anchor: 7 to p.534, 7.1.1 pp.535-561,
7.1.2 pp.561-580, 7.1.3 pp.583-621, 7.1.4 pp.621-677, 7.2.1.1 pp.679-701, 7.2.1.2 pp.705-722,
7.2.1.3 pp.728-746, 7.2.1.4 pp.751-761, 7.2.1.5 pp.765-780, 7.2.1.6 pp.783-802, 7.2.1.7
pp.812-816 (first and last answer rows seen per section). These rows are `provisional`, except 21
answers whose exercise is changed in a matching way by a text-page entry of this list (for
example answer 88 of Chapter 7 rewritten for the new exercise 88 on wheels; answer 4 of 7.1.2 for
the new exercise 4; answer 56 of 7.2.1.3 for exercise 56's rating falling from M49 to M41;
answers 30, 31, 71, 85 of 7.2.1.6), marked `!` in `annotations.psv` and recorded `observed`.

## Result

461 rows: 159 bugs, 230 amendments, 72 improvements, no plans. 258 `observed`, 203
`provisional` (all in the Answers, plus p.96 line 6). Rows by file: `pv-280.tsv` 147,
`p281-513.tsv` 75, `p514-817.tsv` 223, `p818-834.tsv` 16. 131 rows link a concept record.
Dates run from 8 December 2010 to January 2022; one bug head (p.670 line 5) prints a day and year
with no month, so its date is `unknown`. Incorporation: the list says all its corrections have
been made in subsequent printings (`later printing` on every row; which printing is not stated).

Checks: validator passes; a second extraction (`pdftotext -layout`, independent of pdfminer)
recovers 464 of the 465 heads and agrees on page, date and bug mark for all of them except three
places where its layout split a head line (p.267 date on the next line; p.359 bug mark detached;
p.824 line 14 head not recognized), each confirmed against the page rendering. A seeded random
sample of 20 heads (seed 20261206) was rendered and read: all 20 agree on kind (upright bold,
slanted, or marked), page, location and date.

## Findings for others

- err4a's row for p.514 (`replacement for the first answer 3`) is placed in `v4a:7`; the
  word "first" and the content (the reader's sagacity, Perelman's proof) indicate the answers to
  the Notes on the Exercises, which precede Chapter 7's answers. This list places its two p.514 rows
  in `v4a:notes-on-exercises` (provisional); err4a's row may want the same.
- The head of entry 172 places "line 4 of answer 133" on p.321, inside 7.2.1.2's text; either the
  page or the item is misprinted in the list. Recorded as printed, located by page.
- Concepts named here with no record yet: Ulam numbers, the canopy of a forest, Perrin and Lucas
  numbers, Rademacher functions, the middle levels conjecture, king's tours, Fuss-Catalan
  numbers, the Laplacian of a graph, the plastic constant, Bernoulli numbers.

Reproduce: fetch and digest-check the source into `sources/cache/`, render it as above, then
`python3 -I research/errata/all4a-pre-resolution/tools/heads.py --tsv research/errata/all4a-pre-resolution/data/heads.tsv`
and `python3 research/errata/all4a-pre-resolution/tools/build_rows.py` from the repository root.
