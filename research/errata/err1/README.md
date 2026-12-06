# errata-resolution--err1: every entry of Knuth's Volume 1 errata (after 2021), resolved

**Question.** Resolve every entry of `sources/knuth/errata/err1.textxt` (changes to Volume 1,
third edition, noted since the 27th printing in 2022; SHA-256 `f752c0a5...bc91` =
`sources/registry.tsv:err1.textxt`) into `inventory/errata/err1.textxt/` rows: located,
classified, linked, summarised.

**Frozen rule and budget (set before annotating).** Every head gets one row except Knuth's four
worked examples on page 0.666. Unit: the section containing the page. Free evidence only: the file
itself (its pages, item and equation citations, paired entries such as a text change and its
answer), the Appendix C index sheet's algorithm/program/theorem pages
(`research/inventory/initial-research-surface/data/appc-index.tsv`) and the publisher's chapter and
section list (informit.com, titles in order, no pages). Standing of the unit: `observed` (basis A)
when an index-sheet anchor, the entry's own wording or a paired entry fixes it; `provisional`
(basis T) when only the topic of the page and its order between anchors does; `unknown` when
neither settles it. No Volume 1 text is free, so no page-to-section map is complete: section page
spans stay unknown. Check: an independent re-parse of all heads. Budget: one session.

## Result

190 heads: 4 worked examples, **186 rows** (93 amendments, 67 bugs, 26 improvements, no plans).
Zones: pp.1-185 (1.1 to 1.3.3) 77 rows, pp.186-462 (1.4.3.1 to 2.6) 38, pp.465-616 (answers) 67,
pp.623-630 (appendices, index) 4. Units: 34 rows `observed`, 145 `provisional`, 7 `unknown`
(rows 107, 166, 173, 175, 181, 182, 183: the page lies between index anchors and the topic fits
two or more sections).

Unit ids are the Volume 1 section ids (`v1:1.2.6`) plus `v1:answers`, `v1:app-b`, `v1:app-c`,
`v1:index`; items follow the unit-record forms (`v1:1.2.6:ex-22`, `:ans-30`, `:eq-26`, `:alg-M`)
or `v1:p<page>[:l<n>]` where no named item exists. Concepts: only `spanning-tree` is linked (3
rows); Volume 1's other subjects have no concept record yet. Incorporation is the file's own
note ("most already made in recent printings") and is provisional for every row.

**Checks.** The vendored file matches its pin; an independent re-parse of all 190 heads with a
separate regex agrees with every row's kind, page and date (0 mismatches). No second reader, and
no re-read of rows against rendered pages (no free page images exist for Volume 1).

**What would raise standing.** The printed Volume 1 contents (section page spans) would move most
provisional units to observed; `data/annotations.tsv` carries the basis (A/T) per row. Pairs worth
checking against it: rows 29-30 with 135-136, 14 with 124, 81 with 165, 56-58 with 153-156, 98-99
with 177.
