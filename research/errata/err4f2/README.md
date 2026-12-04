# errata-resolution--err4f2: every entry of Knuth's Volume 4 Fascicle 2 errata, resolved

**Question.** Resolve every entry of `sources/knuth/errata/err4f2.textxt` (errata to Volume 4
Fascicle 2, *Generating all tuples and permutations*, 2005; file closed when Volume 4A appeared in
January 2011) into `inventory/errata/err4f2.textxt/` rows: located in the printed fascicle's units
and items, classified, linked to concept records, summarised in our own words; and write the
concept records those rows most need (Sections 7.2.1.1-7.2.1.2).

**Frozen rule and budget (set before reading the entries).** Source: the vendored file, SHA-256
`23b7aaf3...f8a6` (= `sources/registry.tsv:err4f2.textxt`), all pages. Every entry gets exactly one
row except Knuth's worked examples on page 0.666; each row is located (unit and item, or a page
locator with the reason), classified (kind from the macro; nature from the schema vocabulary, the
most specific that fits: a formula fix in an answer is `math`, a citation fix `bibliography`), linked
(recorded concept ids, or `none`) and summarised without transcribing the change. Allowed evidence:
the vendored file; the free 2004 drafts pf2a/pf2b (digest-checked, rendered locally) through the
page-zone alignment of `research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`;
external authorities fetched and digested in `authorities/authorities.tsv`. Check before
integration: an independent re-parse of every head agrees on kind, page and date, and a manual
re-read of 20 random rows against the TeX agrees on location and kind. Budget: one session.

## Result

158 entry heads: ordinals 1-4 are the worked examples on page 0.666 (one per kind, including a
`\planforpage` and an `\improvepage`; inventory/README.md mentions only one), so **154 rows**:
56 bugs, 52 amendments, 46 improvements (absent from Knuth's printed list), no plans.

| zone (printed v4f2 pages) | file | rows | draft counterpart |
|---|---|---|---|
| iii-iv preface, 0, 1-38 (7.2.1.1 text and exercises) | `piii-38.tsv` | 39 | pf2a +0 |
| 39-75 (7.2.1.2 text and exercises) | `p39-75.tsv` | 24 | pf2b +38 |
| 76-100 (answers for 7.2.1.1) | `p76-100.tsv` | 45 | pf2a +36 |
| 101-122 (answers for 7.2.1.2, index) | `p101-122.tsv` | 46 | pf2b +63 |

Units: 79 rows in 7.2.1.1, 69 in 7.2.1.2, 4 preface, 1 chapter opening (page 0), 1 index.
Natures: math 45, notation 20, wording 14, algorithm 13, new-text 10, typo 10, cross-ref 9,
exercise 9, bibliography 7, answer 5, history 3, program 3, figure 2, new-exercise 2, table 1, index 1.
104 rows link at least one concept record; 50 link none because their subject has no record yet
(the `unrecorded_targets` column of `data/annotations.tsv` names it: Langdon's cyclic-shift
method, bitwise tricks (7.1.3), perfect matchings, Gray permutation, topswops, Paley functions ...).

**Standing.** 151 rows `observed`; 3 `provisional` where the unit rests on an inference beyond the
head and the alignment (page 0's chapter note, the fascicle-wide running headline, the page-39
break shared by both sections). Steps W1-W4 on page 11 are an unheaded procedure (the
alignment's two `no-draft-item` rows); they are located by page.

**Incorporation.** The file says its changes include "nearly every difference" between the
fascicle and Volume 4A's first printing, and that later changes are in the 4A errata. Content rows
therefore carry `v4a 1st printing (file note)`, a provisional basis; rows 57 and 128 say themselves
that their material is in Volume 4A only (`(stated)`); fascicle-only matter (preface, headlines,
index, a page break) is `not applicable (fascicle-only)`. Confirming any row needs the 4A text or
err4a, which is the next lever for this column.

**Checks.** The vendored file still matches its pin (`tools/build_rows.py` asserts it).
Independent re-parse of all 158 heads with the site's own head regex (`site/kfsite/load.py`):
0 mismatches in kind, page or date. Manual re-read of 20 rows drawn with seed 20261204
(7, 10, 24, 26, 30, 49, 50, 51, 57, 90, 95, 100, 101, 124, 130, 140, 146, 148, 155, 156): 20/20 agree
on location and kind; no corrections needed. Summaries were also checked against the TeX in the
same pass. This is the author's check, not a second reader's.

## Concepts written (with errata-resolution--err4f2-targets)

33 records in `inventory/concepts/`: objects `gray-binary-code`, `gray-cycle`, `gray-path`,
`balanced-gray-code`, `monotonic-gray-code`, `mixed-radix-gray-code`, `walsh-function`,
`prime-string`, `de-bruijn-cycle` (enriched, prior assertions kept), `cayley-graph`,
`universal-cycle-of-permutations`; techniques `loopless-generation`, `focus-pointers`,
`plain-changes`; data structure `sims-table`; puzzle `alphametic`; and the algorithms
7.2.1.1M, G, L, H, K, R, D, F and 7.2.1.2L, P, T, G, X, H, C, E, V. Each is located in v4f2,
pf2a/pf2b (with the page and the zone offset) and v4a; relations are drawn from the drafts' own
wording (variant-of, generalises, implements, requires) with page evidence; facets cite
`authorities/authorities.tsv`:

- MSC2020: `MSC_2020.csv` from msc2020.org (Last-Modified 28 Oct 2022, SHA-256 `f7c88935...`);
  every code used is present with the label recorded; the match itself is a judgement
  (`provisional`), except 42C10 whose label names Walsh functions.
- Wikipedia and Wikidata: one `pageprops` API response (kept here, digest in the table) proves
  each article exists and gives its Wikidata item; "Universal cycle" has no article.
  `prime-string` = Lyndon word is `observed` because pf2a p.26 itself equates them.
- OEIS: JSON of A003188, A006068, A001037, A016031, A003042, A066037, A091299, A000031.
  A003042 is `observed` for `gray-cycle`: it cites TAOCP 7.2.1.1 and its a(4) = 2688 equals
  d(4) in pf2a p.13.
- ACM CCS: dl.acm.org refused automated fetches (403); no CCS facets written.

Declared but not written: `algorithm-7-2-1-1w` (page 11's W1-W4 have no algorithm heading),
`ehrlich-swap-method` (an alias of 7.2.1.2E), `topological-sort-generation` (covered by
7.2.1.2V).

## Tools (in `tools/`)

- `entries.py ERRATA.textxt`: entry heads of any TeX-form errata file in file order, with
  multi-line heads joined and body line ranges; ordinals count the page-0.666 examples.
- `draftpage.py PAGE [REGEX]`: the pf2a/pf2b draft page text for a printed v4f2 page, through the
  alignment's zone offsets (reading aid; reads the gitignored cache).
- `build_rows.py`: merges heads and `data/annotations.tsv` into the inventory TSVs, asserting the
  pin, one annotation per entry, the nature vocabulary and that every linked concept exists.

To reproduce the cache: fetch `fasc2a.ps.gz`/`fasc2b.ps.gz` (registry digests), `gs -sDEVICE=pdfwrite`,
then `research/inventory/v1f1-mmix-draft/tools/pagetext.py` into `sources/cache/fasc2{a,b}.pages.json`.
