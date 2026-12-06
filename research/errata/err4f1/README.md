# errata-resolution--errata-err4f1: every entry of Knuth's Volume 4 Fascicle 1 errata, resolved

**Question.** Resolve every entry of `sources/knuth/errata/err4f1.textxt` (errata to Volume 4
Fascicle 1, *Bitwise tricks and techniques; binary decision diagrams*, 2009; its note says it
includes nearly every difference between the fascicle and Volume 4A's first printing) into
`inventory/errata/err4f1.textxt/` rows: located in the printed fascicle's sections and items,
classified, linked to concept records and summarised in our own words.

**Frozen rule and budget (set before reading the entries).** Source: the vendored file, SHA-256
= `sources/registry.tsv:err4f1.textxt` (`tools/build_rows.py` asserts it). Every entry gets one row
except the four page-0.666 worked examples. Each row is located (unit and item, or page and
line with a stated reason), classified (kind from the macro; nature from the schema vocabulary),
linked (existing concept ids or `none`) and summarised without transcribing. Allowed evidence:
the vendored file and the free 2008 pre-fascicles pf1a/pf1b (digest-checked, rendered locally with
Ghostscript, text read through pypdfium2) via the page-zone map below. Checks before integration:
an independent re-parse of every head (own regex) agrees on kind, page and date; a re-read of 20
random rows against the TeX. Budget: one session.

## Result

121 entry heads; ordinals 1-4 are the worked examples, so **117 rows**: 57 bugs, 44 amendments,
16 improvements, no plans. Units: 60 rows in 7.1.4, 52 in 7.1.3, 3 preface, 1 index, 1 in
Fascicle 0's back cover (the entry's work code is `4f0`; its page token is a font glyph). Natures:
math 24, wording 22, bibliography 16, typo 12, notation 9, new-text 7, history, cross-ref, answer
and exercise 4 each, figure and program 3 each, algorithm and new-exercise 2, index 1. 50 rows link
at least one concept record; the others name no recorded subject.

| zone (printed v4f1 pages) | file | draft counterpart |
|---|---|---|
| preface, 1-69 (7.1.3 text and exercises) | `pi-69.tsv` | pf1a +0 |
| 70-148 (7.1.4 text and exercises; 7.1.3 ends on p.70) | `p70-148.tsv` | pf1b +70 |
| 149-186 (answers of 7.1.3) | `p149-186.tsv` | pf1a +78 (+79 at 58(d)) |
| 187-244 (answers of 7.1.4, p.243 displaced material, index) | `p187-244.tsv` | pf1b +108 |

The zone map comes from `data/errata-align-4f1.tsv` (exercise and answer numbers named by 53
heads against the drafts' exercise and answer pages) and was confirmed on text: the pf1b pages that
carry 'list all solutions' (draft 4 = printed 74), the path-count sentence (6 = 76), 'connectivity
function' (10 = 80) and the Minato-Arimura citation (132 = 240); pf1a pages 10, 14, 17, 33, 47, 51
carry the passages the heads change. Offsets are constant across the fascicle except +1 drift at
exercise 58 (page 57) and +/-1 between answer-page pairs: the drafts' pages hold the text the heads
change, but printed line numbers are not comparable to extracted draft lines, so text rows keep
`pN:lL` items taken from the head.

**Standing.** 115 rows `observed`, 2 `provisional`: row 31 (page 70 is shared by the end of
7.1.3's exercises and the start of 7.1.4; exercise 218 is 7.1.3's by its answer) and row 119 (page
243 also carries displaced material, so its line number cannot be matched to the draft).

**Incorporation.** Content rows carry `v4a 1st printing (file note)`, provisional on the file's
own statement; fascicle-only matter (preface, back cover, index) is `not applicable (fascicle-only)`.

**Checks.** The vendored file matches its pin. Independent re-parse of all 117 heads with a
separate regex: 0 mismatches in kind, page or date. Re-read of 20 rows drawn with seed 20261206
(7, 13, 36, 39, 45, 49, 54, 63, 74, 81, 86, 88, 99, 101, 108, 109, 111, 115, 116, 120) against the
TeX: 20/20 agree on location, kind and summary. This is the author's check, not a second reader's.

## Notes for others

- Exercise and answer numbering of the drafts equals the printed fascicle's (7.1.3: 217 -> 218
  with the new exercise 218; 7.1.4: 264 -> 265), so draft sidecar item ids correspond one to one.
- Several rows are linked chains: row 36/37/57/111 (the page-99 rewrite and renumbering (67)->(68));
  rows 12/28/29/73/75 (gather-flip and the Omega router); rows 47/94 (z-profile inequalities).
- Unrecorded subjects are named in `data/annotations.tsv` (`unrecorded_targets`).
