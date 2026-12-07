# fascicle-inventory--v4f2-printed-units: printed Fascicle 2 aligned to the pf2a/pf2b drafts

**Question.** Align the printed sections of Volume 4 Fascicle 2 (2005: 7.2.1.1 Generating all
n-tuples, 7.2.1.2 Generating all permutations) to the inventoried pf2a/pf2b unit records by
draft-to-print zone offsets tested against every err4f2 item anchor, and write printed
`inventory/units/v4f2/` records with provenance, standing and evidence (campaign lead 2,
docs/campaigns/2026-12-07.md). Divergences recorded, never guessed.

**Frozen rule and budget.** Adopted at acquisition (2026-12-07T09:16Z), before any v4f2 range was
read: the rule frozen in `research/inventory/v4f5-printed-units/README.md` (sources, observed
offsets need >= 2 exact numbered anchors plus my own re-read, item standing observed only when an
erratum names the item at the predicted page, divergences kept, counts unknown, 20 seeded rows
recomputed from the rendered drafts, validator clean), with err4f2, pf2a/pf2b and
`fasc2a/2b.ps.gz` in place of err4f5, pf5a-c and `fasc5a/5b/5c.ps.gz`. Written down here at about
09:35Z. Offsets start from those measured by fascicle-inventory--prefascicles-2a-2b
(`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`) and are re-tested, not assumed.
Budget: the remainder of one session, at most about 2 hours.

## Result (2026-12-07)

**Page map** (`data/page-zones.tsv`): 7.2.1.1 text and exercises 1-38/39 (pf2a +0), 7.2.1.2 39-75
(pf2b +38), answers for 7.2.1.1 76-100 (+36), for 7.2.1.2 101-121 (+63; the draft's answers end on
folio 57 = p.120, and the renumbered answer 113 runs onto p.121), index from 122, and a page 0 with
a Chapter 7 note. All four offsets `observed` (16-41 exact anchors each).

**Errata anchors** (`data/errata-anchors.tsv`, 128 err4f2 rows naming an item): 114 exact, 13
within the named item's span, 1 without a draft item (answer 113, which exists only after
err4f2.textxt:67 renumbered exercise 112), **no divergence**. Three anchors the earlier alignment
called off-by-one or off-by-two are resolved by reading the rendered draft: Algorithm D's steps run
over draft folios 24-25, Algorithm T's over 5-6, and bypass step G2.1 sits on folio 13 (= p.51);
Table 1 (no item in the pf2a record) is on folio 23 (= p.23).

**Item alignment** (`data/item-alignment.tsv`, 508 rows: 20 subsection headings, 19 algorithms,
8 theorems, 16 figures, 224 exercises, 221 answers): 95 `observed`, 413 `provisional`.

**Records** (`inventory/units/v4f2/`): `_work`, `preface`, `7` (page 0), `7.2`, `7.2.1`,
`7.2.1.1`, `7.2.1.2`, `index`, and exercise sidecars for the two content units.

**Divergences and open points, recorded.**
1. Draft folio 39 of pf2a is a ten-line page (exercises 110-112) and printed p.39 also opens
   7.2.1.2 (err4f2.textxt:44 moves its opening quotations from p.39 to p.40; :45 keys step L4 to
   "p.39 or 40"). Whether 7.2.1.1 ends on p.38 or at the top of p.39 is a conjecture, not
   established.
2. Figure numbers: err4f2.textxt:11 raises every figure number by 20 in a later printing; the
   first printing's figure numbers are taken as the draft's (provisional).
3. Answer 113 and the replacement exercise 112 are later-printing changes; the first printing
   follows the draft's 112.

**Checks.** Drafts digest-checked (`sha256sum` = registry). Folio = PDF page minus 4 for both
drafts (running heads). `software/validate/validate.py`: 0 problems. 20 seeded rows (seed
20261207) recomputed from the rendered text (`tools/check20.py`): 20/20 after fixing the check's
own regex (first run 15/20: these older drafts put several spaces between "n." and the rating).
Author's checks, not a second reader's.

## Reproduce

Fetch `fasc2a/2b.ps.gz` into `sources/cache/`, check digests, `zcat`, `gs -sDEVICE=pdfwrite`,
`pdftotext -layout`; then `tools/align.py`, `tools/build_units.py`, `tools/check20.py`.
