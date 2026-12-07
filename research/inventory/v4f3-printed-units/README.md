# fascicle-inventory--v4f3-printed-units: printed Fascicle 3 aligned to the pf3a/pf3b drafts

**Question.** Align the printed sections of Volume 4 Fascicle 3 (2005: 7.2.1.3 Generating all
combinations, 7.2.1.4 Generating all partitions, 7.2.1.5 Generating all set partitions) to the
inventoried pf3a/pf3b unit records by draft-to-print zone offsets tested against every err4f3 item
anchor, and write printed `inventory/units/v4f3/` records with provenance, standing and evidence
(campaign lead 2; models: v4f2, v4f5, v4f6-v4f7 printed-units investigations). Divergences are
recorded, never guessed.

**Frozen rule and budget.** Adopted at acquisition (2026-12-07T18:03Z), before any v4f3 range was
read: the rule frozen in `research/inventory/v4f5-printed-units/README.md` (sources, observed
offsets need >= 2 exact numbered anchors plus my own re-read, item standing observed only when an
erratum names the item at the predicted page, divergences kept, counts unknown, 20 seeded rows
recomputed from the rendered drafts, validator clean), with err4f3, pf3a/pf3b and
`fasc3a/3b.ps.gz` in place of err4f5, pf5a-c and `fasc5a/5b/5c.ps.gz`. One adaptation: pf3b
carries two sections, so zones are per section and region, and the two pf3b sections share their
draft's measured offset only if each section's own anchors confirm it. Offsets start from those
measured by fascicle-inventory--prefascicles-3a-3b
(`research/inventory/prefascicles-3a-3b/data/errata-align-4f3.tsv`: +0, +36, +51, +59) and are
re-tested, not assumed. Budget: the remainder of one session, at most about 2 hours.

## Result (2026-12-07)

**Page map** (`data/page-zones.tsv`). 7.2.1.3 text and exercises 1-35 (pf3a +0), 7.2.1.4 36-61 and
7.2.1.5 61-86 (pf3b +36; the two sections share folio 25 = p.61), answers for 7.2.1.3 87-109
(pf3a +51, with a +52 stretch, below), for 7.2.1.4 110-124 and for 7.2.1.5 124-143 (pf3b +59),
index from 144, and a page 0 with a Chapter 7 note (err4f3.textxt:9; the draft has no page 0).
Each pf3b section confirms its draft's offsets with its own anchors (7.2.1.4: 31 text and 36
answer anchors exact; 7.2.1.5: 9 and 8).

**The 7.2.1.3 answers are not one zone** (attempt 2, LOG.md). Under a single +51, answers 70 and
77 (draft folios 49-50; err4f3.textxt:130-132) land one page early while answers 2-62 (folios
36-48, 18 exact) and 107 (folio 57) agree. The zone is split by draft folio: 36-48 +51
(`observed`), 49-50 +52 (`provisional`: fitted to the same three anchors that exposed it),
51-56 +51 (`provisional`: answer 97 is consistent with +51 or +52), 57-58 +51 (`provisional`:
one exact anchor). Items there are `conjecture` to within a page. The draft's answer folios
49-51 are visibly denser (65, 76 and 84 rendered lines against about 50-57 before), which is
consistent with the print reflowing there; that cause is a conjecture.

**Errata anchors** (`data/errata-anchors.tsv`, 126 err4f3 rows naming an item): 113 exact,
8 within the named item's span, 2 naming later-printing additions (exercise and answer 111,
Erdos-Ko-Rado), and **3 divergences**, each re-read in the rendered draft (`hand_reading`
column):
1. err4f3.textxt:28 "line 3 of exercise 34" on p.35: the changed example list is in the draft's
   exercise 104 on folio 35 (= p.35); draft exercise 34 is on folio 29. Page agrees with the
   draft's 104, the number in the head does not.
2. err4f3.textxt:115 "step V4 in answer 9" on p.89: Algorithm V and its step V4 are in the
   draft's answer 12 on folio 38 (= p.89); answer 9 starts on folio 37. Same pattern.
3. err4f3.textxt:67 "new rating for exercise 19" on p.54: the draft has exercise 19 on folio 19
   (= p.55), and :66 and :68 put exercises 18 and 21 on p.55. Not explained.
Attempt 1's anchors (single offsets, before the split and the hand-found figure) are kept as
`data/errata-anchors.attempt1.tsv`.

**Draft-record gap found.** The pf3b 7.2.1.5 record lists one Fig. 35 (folio 37). The rendered
draft captions a second illustration "Fig. 35" in exercise 28 (folios 44-45); err4f3.textxt:99-101
and :178 rename that one to Fig. 56 (36 in first-printing numbering), and it falls exactly at
pp.80-81. Recorded here as `v4f3:7.2.1.5:fig-56`; the pf3b record is not mine to change and is
left for whoever next touches pf3b (an extra figure entry with page 45).

**Figure numbers.** err4f3.textxt:21 raises every figure number by 20 in a later printing; the
resolved errata rows use the later numbers, so the printed records use `fig-(n+20)` ids with the
first-printing number (taken as the draft's, provisional) in the label.

**Item alignment** (`data/item-alignment.tsv`, 586 rows: 23 subsection headings, 9 algorithms,
13 theorems, 11 figures, 7 tables, 264 exercises, 259 answers): 90 `observed`, 451
`provisional`, 42 `conjecture` (the 7.2.1.3 answers on folios 49-58), 3 `divergence`.

**Records** (`inventory/units/v4f3/`): `_work`, `preface`, `7` (page 0), `7.2.1.3`, `7.2.1.4`,
`7.2.1.5`, `index`, and exercise sidecars for the three sections. In the sidecars a divergence
leaves the exercise's page at the zone offset (`provisional`) and points to the anchors file.

**Checks.** Drafts digest-checked (`sha256sum` = registry). Folio = PDF page minus 4 (pf3a) and
minus 5 (pf3b, whose 7.2.1.4 opens on folio 0). `software/validate/validate.py`: 0 problems.
20 seeded rows (seed 20261207) recomputed from the rendered text (`tools/check20.py`): 16/20 on
the first run, all four misses the check's own regexes (an exercise number rendered without its
rating on the line, "x29." without a space, a reference to Table 1 on folio 2 before the table on
folio 3, the record's "(starred)" suffix); 20/20 after fixing them. Additional anchor re-reads by
hand: equations 7.2.1.4 (47) on folio 11 and 7.2.1.5 (9) on folio 27; answers 7.2.1.4 11 and 54
on folios 52 and 59, 7.2.1.5 29 and 82 on folios 73 and 84. Author's checks, not a second
reader's.

**Not done.** Printed wording and ratings (the drafts'); the v4a incorporation of these three
sections (Volume 4A's pages for 7.2.1.3-7.2.1.5); Fascicle 4 (pf4a/pf4b), Volume 4A and 4B
printed units, which remain open in lead 2.

## Reproduce

Fetch `fasc3a/3b.ps.gz` into `sources/cache/`, check digests, `zcat`, `gs -sDEVICE=pdfwrite`,
`pdftotext -layout`; then `tools/align.py`, `tools/build_units.py`, `tools/check20.py`.
