# fascicle-inventory--v4f4-printed-units: printed Fascicle 4 aligned to the pf4a/pf4b drafts

**Question.** Align the printed sections of Volume 4 Fascicle 4 (2006: 7.2.1.6 Generating all
trees, 7.2.1.7 History and further references) to the inventoried pf4a/pf4b unit records by
draft-to-print zone offsets tested against every err4f4 item anchor, and write printed
`inventory/units/v4f4/` records with provenance, standing and evidence (campaign lead 2,
docs/campaigns/2026-12-07.md; launch preference of swarm run 20261207T180105Z-8a0fe0). Divergences
recorded, never guessed. Draws on fascicle-inventory--v4f2-printed-units (method and tools) and
fascicle-inventory--pf4b-history (the pf4b offsets and its page reading of the 7.2.1.7 rows).

**Frozen rule and budget.** Adopted at acquisition (2026-12-07T18:03Z), before any v4f4 range was
read: the rule frozen in `research/inventory/v4f5-printed-units/README.md`, as adopted by
v4f2-printed-units (sources: pinned drafts and errata only; a zone offset is observed only with
>= 2 exact numbered anchors; an item is observed only when an erratum names it at the predicted
page; divergences kept; counts the print does not establish are unknown; 20 seeded rows recomputed
from the rendered drafts; validator clean), with err4f4, pf4a/pf4b and `fasc4a/4b.ps.gz`. Budget:
the remainder of one session, at most about 2 hours.

## Result (2026-12-07)

**Page map** (`data/page-zones.tsv`): 7.2.1.6 text and exercises 2-47 (pf4a +2), 7.2.1.7 48-75
(pf4b +48), answers for 7.2.1.6 76-105 (+30), for 7.2.1.7 106-111 (+78), index from 112 (err4f4
head). The four zones tile pp.2-111 without gap or overlap. All four offsets `observed` (6-13
exact anchors each). Printed p.1 holds matter the drafts lack (below); p.0 is unknown.

**Errata anchors** (`data/errata-anchors.tsv`, 44 err4f4 rows naming an item): 38 exact, 5 within
the named answer's span (lines near the end of answers 103, 105, 122), **no divergence**, and one
row (err4f4.textxt:66) that is a 2007 continuation of answer 45 printed at the foot of p.105, not a
locator for answer 45. **Page reading** (`data/page-readings.tsv`, `tools/page_reading.py`): the 11
page-and-line rows of 7.2.1.6 that name no item all find the erratum's 'before' text on the
predicted draft folio; the 23 rows of 7.2.1.7 were page-read by pf4b-history (22 exact, 1
page-only).

**Item alignment** (`data/item-alignment.tsv`, 376 rows: 26 subsection headings, 21 algorithms,
1 theorem, 11 figures, 6 tables, 156 exercises, 155 answers): 32 `observed`, 344 `provisional`.

**Records** (`inventory/units/v4f4/`): `_work`, `preface`, `7` (p.1), `7.2.1.6`, `7.2.1.7`,
`index`, and exercise sidecars for the two content units.

**Divergences and open points, recorded.**
1. *Opening pages.* err4f4.textxt:8 changes the italic years "2006 and 2007" on line 4 of p.1 to
   "2008 and 2009", dated 08.10.11, the same day and change as err4f2's replacement of v4f2's
   page-0 Chapter 7 note (err4f3 does the same at its page 0). Neither draft has such a page, and
   the +2 offset puts the pf4a folio 0 (the section's opening) at p.2. That p.1 is the Chapter 7
   note is a conjecture by parallel; the opening of 7.2.1.6 at p.2 is provisional (first item
   anchor p.5, first page reading p.6). The err4f4 inventory files :8 under `v4f4:7.2.1.6`; this
   alignment supports `v4f4:7` instead (left to errata-resolution; not edited here).
2. *Figure numbers.* err4f4.textxt:12 and :32 renumber every figure of 7.2.1.6 by +21 and of
   7.2.1.7 by +20 in later printings; the first printing's Figs. 36 (p.15) and 44 (p.57) match the
   draft numbers (observed), the rest are the draft's numbers carried over (provisional).
3. *Content agreements read from errata.* Exercise 121's first-printing rating M32 (:27) equals
   the draft's; every 'before' text of the 11 page-read rows is present in the draft.
4. *Later additions, not first printing.* Answer 45's continuation (Algorithm B*, :66, 2007) and
   the new parts of exercise/answer 105 (:26, :58) postdate the draft and the first printing.

**Checks.** Drafts digest-checked (`sha256sum` = registry). Folio = PDF page - 6 (pf4a) and - 5
(pf4b). `software/validate/validate.py`: 0 problems. Seeded 20 rows (seed 20261207) recomputed from
the rendered drafts (`tools/check20.py`): 18/20 on the first run (the check matched the first text
reference to Tables 3 and 4, not the caption), 20/20 after matching captions; seed 7 then exposed
the same flaw for figures and untitled answer algorithms (17/20), fixed likewise; the whole
population (`--all`, `data/check-all.tsv`) 376/376 after folding ligatures and diacritics in run-in
heads. Every fix was to the checker; no record changed. Author's checks, not a second reader's.

## Reproduce

Fetch `fasc4a/4b.ps.gz` into `sources/cache/`, check digests, `zcat`,
`research/inventory/pf1a-bitwise/tools/repair_glyphs.py`, `gs -sDEVICE=pdfwrite`,
`pdftotext -layout` to `sources/cache/fasc4a.txt` and `fasc4b.txt`; then from the repository root
`tools/align.py`, `tools/page_reading.py > data/page-readings.tsv`, `tools/build_units.py`,
`tools/check20.py [SEED|--all]`.
