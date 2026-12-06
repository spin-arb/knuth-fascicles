# errata-resolution--err4f5-resolution: every entry of Knuth's Volume 4 Fascicle 5 errata, resolved

**Question.** Resolve every entry of `sources/knuth/errata/err4f5.textxt` (errata to Volume 4
Fascicle 5, *Mathematical preliminaries redux; introduction to backtracking; dancing links*, 2019;
closed 2022, folded into Volume 4B) into `inventory/errata/err4f5.textxt/` rows: located, classified,
linked to existing concept records, summarised in our own words. A first pass on an errata file at
0% (owner direction on coverage balance, 6 December 2026; launch preference for 0% files 5, 6, 7, 4B).

**Frozen rule and budget (set 2026-12-06T22:20Z, before reading the entry bodies).** Source: the
vendored file, SHA-256 `e7a1b178...2cb6` (= `sources/registry.tsv:err4f5.textxt`), all pages. Every
entry gets exactly one row except Knuth's worked examples on page 0.666 (ordinals 1-4). Each row is
located (unit and item, or `unknown` with the reason), classified (kind from the macro; nature from
the schema vocabulary), linked (existing concept ids, or `none`) and summarised without transcribing
the change. Allowed evidence: the vendored file; the free alpha-test drafts pf5a, pf5b, pf5c
(digest-checked against the registry, rendered with Ghostscript to text) and the existing pf5a-c
unit and exercise records. Standing `observed` only where the head names a numbered item whose
draft counterpart is identified, or the pre-correction wording is found in the draft at the page
the offset predicts; otherwise `provisional`. Check before integration: an independent re-parse of
every head agrees on kind, page and date; a re-read of 20 rows (seeded draw) against the TeX agrees
on location and kind. Budget: one session (about 3 hours of lease).

## Result (2026-12-06)

217 entry heads: ordinals 1-4 are the page-0.666 worked examples, so **213 rows**: 94 bugs,
94 amendments, 25 improvements, no plans.

| zone (printed v4f5 pages) | file | rows |
|---|---|---|
| front matter, MPR text and exercises (ii-29) | `pfront-29.tsv` | 14 |
| 7.2.2 text and exercises (30-63) | `p30-63.tsv` | 21 |
| 7.2.2.1 text and exercises (64-182) | `p64-182.tsv` | 47 |
| answers for MPR and 7.2.2 (183-223) | `p183-223.tsv` | 30 |
| answers for 7.2.2.1, index, Breaking News (224-384) | `p224-384.tsv` | 101 |

Units: 145 rows in 7.2.2.1, 40 in 7.2.2, 24 in MPR (including the page-384 Breaking News answers),
2 front matter, 1 preface, 1 index. Natures: math 37, answer 37, wording 35, figure 18,
algorithm 15, bibliography 14, typo 12, exercise 10, notation 9, smaller counts. 69 rows link an
existing concept record (commafree-code, algorithm-7-2-2-1c, polycube, sudoku and others).

**Page alignment, measured.** Anchors (old wording found by `tools/draftfind.py`): 7.2.2 text
p.43/48/51 = draft 17/22/25 (+26); 7.2.2.1 text p.66/71/102/113 = draft 4/9/40/51 and exercises
p.170 = 108 (+62); 7.2.2.1 answers p.239/263/286/294/322/348 = 135/159/182/190/218/244 (+104);
MPR exercises sit on the same folios as pf5a (24@14, 63@18, 112@23, 121@24); MPR answers
p.183/185/186/193/196 = 28/30/31/38/41 (+155); 7.2.2 exercises 15/37/69/77 at 53/55/58/60 = draft
27/29/32/34 (+26) and answers p.206 ~ 36, p.221-222 ~ 51-52 (+170).

**Standing.** 169 rows `observed`: 49 by finding the pre-correction wording in the draft within 3
folios of the predicted page, the rest because the same-numbered exercise or answer of the draft
lies within 2 (exercise) or 3 (answer) folios of the predicted page (`data/standing.tsv` gives the
basis per row). 44 rows `provisional`: formula, picture or new-material changes keyed only to page
and line, front matter, preface, index, and the page-384 Breaking News answers.

**Head anomaly.** Ordinal 79's head says exercise 139 on page 161, but page 161 is in the 320s and
the old wording ("three diaboloes") is in pf5c's exercise 319 at draft page 99 (= 161 - 62); the row
is located at exercise 319 and the summary records the discrepancy.

**Incorporation.** Content rows carry `v4b 1st printing (inferred: ...)`: fascicle 5 was folded into
Volume 4B (October 2022) and the replacement figures are already named `v4b.*`, but the file does
not state it. Comparing with err4b (errata to 4B's first printing) would test this per row.

**Checks.** Vendored file matches its pin (`build_rows.py` asserts it). Independent re-parse of all
217 heads by a separate regular expression: 0 mismatches in kind, page or date over the 213 rows.
`software/validate/validate.py`: 0 problems. Re-read of 20 rows drawn with seed 20261206 (10, 20,
22, 67, 74, 83, 86, 94, 104, 121, 124, 132, 144, 157, 167, 172, 193, 198, 212, 214) against the TeX:
19 agree on location and kind; row 214's item was wrongly tied to answer 431 (the page only points
to it) and is now the page item. Author's check, not a second reader's.

## Reproduce

Fetch `fasc5a.ps.gz`, `fasc5b.ps.gz`, `fasc5c.ps.gz` into `sources/cache/` and check their
digests against `sources/registry.tsv`; `zcat`, `gs -sDEVICE=pdfwrite`, `pdftotext -layout` to
`sources/cache/fasc5{a,b,c}.txt`. Then `python3 research/errata/err4f5-resolution/tools/make_annotations.py`
and `tools/build_rows.py`.
