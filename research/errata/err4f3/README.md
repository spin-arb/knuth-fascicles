# errata-resolution--err4f3: every entry of Knuth's Volume 4 Fascicle 3 errata, resolved

**Question.** Resolve every entry of `sources/knuth/errata/err4f3.textxt` (errata to Volume 4
Fascicle 3, *Generating all combinations and partitions*, 2005; Sections 7.2.1.3-7.2.1.5) into
`inventory/errata/err4f3.textxt/` rows: located in units and items, classified, linked to existing
concept records, summarised in our own words.

**Frozen rule and budget (set before reading the entries).** Source: the vendored file, SHA-256
`f7d46997...a2871` (= `sources/registry.tsv:err4f3.textxt`), all pages. Every entry gets exactly
one row except Knuth's worked examples on page 0.666; each row is located (unit and item, or a
page-line locator), classified (kind from the macro; nature from the schema vocabulary), linked
(recorded concept ids, or `none`) and summarised without transcribing the change. Allowed
evidence: the vendored file; the unit records and exercise sidecars of pf3a/pf3b (free 2005
drafts) through the zone alignment of
`research/inventory/prefascicles-3a-3b/data/errata-align-4f3.tsv`. No new concept records, no
external authorities. Check before integration: an independent re-parse of every head agrees on
kind, page and date; a manual re-read of 20 seeded random rows against the TeX agrees on location
and kind; exercise and answer items are checked against the pf3a/pf3b sidecars. Budget: one session.

## Result

185 entry heads: ordinals 1-4 are the worked examples on page 0.666, so **181 rows**: 67 bugs,
75 amendments, 39 improvements, no plans.

| zone (printed v4f3 pages) | file | rows | draft counterpart |
|---|---|---|---|
| ii-iv, 0, 1-35 (7.2.1.3 text and exercises) | `pii-35.tsv` | 25 | pf3a +0 |
| 36-86 (7.2.1.4 and 7.2.1.5 text and exercises) | `p36-86.tsv` | 79 | pf3b +36 |
| 87-109 (answers for 7.2.1.3) | `p87-109.tsv` | 27 | pf3a +51 |
| 110-143 (answers for 7.2.1.4, 7.2.1.5) | `p110-143.tsv` | 49 | pf3b +59 |
| 144 (index changes) | `p144.tsv` | 1 | none |

Units: 91 rows in 7.2.1.4, 47 in 7.2.1.3, 37 in 7.2.1.5, 4 preface, 1 chapter opening, 1 index.
Natures: math 45, wording 25, exercise 25, algorithm 14, bibliography 13, new-text 10, answer 9,
typo 9, figure 8, cross-ref 8, history 6, notation 5, new-exercise 2, table 1, index 1. 80 rows
link at least one concept record; 101 link none (no record yet, or a pure typo/rating change).

**Standing.** 173 rows `observed`; 8 `provisional`: the page-0 chapter note, the F2/F3 running
headline, exercise 34's page (see below), the exercise 39/40 note, the three entries naming
"Fig. 35" inside the exercises of 7.2.1.5 (a second Fig. 35 that is not in the unit record) and the
index. Exercise and answer items rest on number and zone: 100 rows were also compared with the
pf3a/pf3b sidecar pages shifted by the zone offset; 99 agree within one page.

**Incorporation.** The file states that it covers "nearly every difference" between the paperback
fascicle and the first printing of Volume 4A (January 2011), later changes being in the 4A errata.
Content rows therefore carry `v4a 1st printing (file note)`, provisional; row 72 says itself that
exercises 39 and 40 swap in 4A (`(stated)`); fascicle-only matter (front matter, headlines,
figure renumbering, index) is `not applicable (fascicle-only)`. Confirming any row needs the 4A
text or err4a.

**Checks.** The vendored file still matches its pin (`tools/build_rows.py` asserts it). Independent
re-parse of all 185 heads: 0 mismatches in kind, page or date. Manual re-read of 20 rows drawn with
seed 20261206 (10, 20, 22, 67, 74, 83, 86, 87, 94, 104, 121, 124, 132, 144, 157, 166, 167, 168,
169, 172) against the TeX: 20/20 agree on location and kind; summaries match the changes. This is
the author's check, not a second reader's. Alignment rows (102): every exercise and answer number
agrees with the row's item.

## Findings worth keeping

- Exercise 34 of 7.2.1.3 is on pf3a p.29 but its erratum is keyed to printed p.35; unexplained
  (already noted in the alignment); the row is `provisional`.
- Printed p.124 is shared: it ends the 7.2.1.4 answers (new answer 72, answer 73) and 7.2.1.5's
  answers begin on p.125 (answer 7). The unit record's overlapping answer page ranges agree.
- Figures renumber by +20 throughout (draft Fig. 26 is printed Fig. 46); the draft has two
  Fig. 35s (text, and an illustration within the exercises of 7.2.1.5), printed as 55 and 56.
- Row 81 and 173/174 show the Bulgarian-solitaire exercise inserted as 7.2.1.4 exercise 72, with
  the former 72 renumbered 73; the alignment's `off-by-18` verdict for answer 73 is this shift.
- Facets and draft-page cross-checks use only existing records; the err4f2 tools were reused
  unchanged except for the zones and the compact annotation format.

## Layout

`tools/entries.py` (head parser, from err4f2), `tools/build_rows.py`, `data/annotations.txt`
(`ord|item|nature|concepts|summary[|incorporated[|standing]]`), `findings.tsv`.
