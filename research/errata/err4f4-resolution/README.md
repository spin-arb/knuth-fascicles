# errata-resolution--err4f4-resolution: every entry of Knuth's Volume 4 Fascicle 4 errata, resolved

**Question.** Resolve every entry of `sources/knuth/errata/err4f4.textxt` (errata to Volume 4
Fascicle 4, *Generating all trees; history of combinatorial generation*, 2006; closed when Volume 4A
appeared in January 2011) into `inventory/errata/err4f4.textxt/` rows: located, classified, linked
to existing concept records, summarised in our own words. A first pass on an errata file at 0%
(owner direction on coverage balance, 6 December 2026).

**Frozen rule and budget (set before reading the entries).** Source: the vendored file, SHA-256
`e8e504c6...ec6c` (= `sources/registry.tsv:err4f4.textxt`), all pages. Every entry gets exactly one row
except Knuth's worked examples on page 0.666. Each row is located (unit and item), classified (kind
from the macro; nature from the schema vocabulary), linked (existing concept ids, or `none`) and
summarised without transcribing the change. Allowed evidence: the vendored file; the free draft
pf4a (`fasc4a.ps.gz`, digest-checked against the registry, rendered with Ghostscript and
`pdftotext -layout`) for 7.2.1.6 only. Check before integration: an independent re-parse of every
head agrees on kind, page and date; a re-read of 20 rows against the TeX agrees on location and
kind. Budget: one session.

## Result

76 entry heads: ordinals 1-4 are the page-0.666 worked examples (one per kind), so **72 rows**:
35 bugs, 26 amendments, 11 improvements, no plans.

| zone (printed v4f4 pages) | file | rows |
|---|---|---|
| iv-v preface, 1-48 (7.2.1.6 text and exercises) | `piv-48.tsv` | 23 |
| 49-75 (7.2.1.7 text and exercises) | `p49-75.tsv` | 14 |
| 76-105 (answers for 7.2.1.6) | `p76-105.tsv` | 25 |
| 106-112 (answers for 7.2.1.7, quotations, index) | `p106-112.tsv` | 10 |

Units: 45 rows in 7.2.1.6, 23 in 7.2.1.7, 3 preface, 1 index. Natures: math 13, cross-ref 11,
notation 7, wording 6, bibliography 6, typo 5, new-text 5, history 4, figure 3, algorithm 3, and
smaller counts. 15 rows link a concept record; the rest link none (7.2.1.7 has no concept records;
unrecorded targets such as `graph-operations-notation` are named in `data/annotations.tsv`).

**Standing.** 43 rows `observed` (40 in 7.2.1.6): the head names a numbered item of 7.2.1.6 present in pf4a, or the
pre-correction text was found in the pf4a draft at the page the offset predicts (printed = draft + 3
in the text, +2 around eq. 54 and exercise 26, +30/31 in the answers). 29 rows `provisional`:
7.2.1.7 rows (no free draft exists; the unit rests on the page zone and the file's own wording) and
five 7.2.1.6 rows (8, 23, 52, 53, 60) with nothing found in the draft.

**Page structure inferred, not read from a printed copy.** The zones above come from the pf4a
offsets and the headline-free evidence of entries: 7.2.1.6 exercises begin about page 34/35, 7.2.1.7
text about page 49, its exercises 74-75, answers for 7.2.1.6 76-105 and for 7.2.1.7 106-111.

**Incorporation.** All content rows carry `v4a 1st printing (file note)`, a provisional basis
(the file says it includes nearly every difference from Volume 4A's first printing); preface and
index rows are `not applicable (fascicle-only)`.

**Checks.** The vendored file matches its pin (`tools/build_rows.py` asserts it). Independent
re-parse of all 76 heads: 0 mismatches in kind, page or date. `software/validate/validate.py`: 0 new
problems. Re-read of 20 rows drawn with seed 20261206 (7, 8, 13, 14, 25, 30, 34, 36, 39, 44, 45, 46,
49, 51, 54, 59, 61, 63, 71, 74) against the TeX: 20/20 agree on location and kind; two summaries
reworded (59, 30). This is the author's check, not a second reader's.

## Reproduce

`python3 research/errata/err4f4-resolution/tools/make_annotations.py` then `tools/build_rows.py`.
