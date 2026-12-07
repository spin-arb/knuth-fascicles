# fascicle-inventory--v4b-text-tail-pages: widen the v4b text-tail pages the anchors do not fix

**Question.** The second reading of #84 (`research/verify/v4b-printed-units-second-reader/`, #93)
found that each text region of 7.2.2, 7.2.2.1 and 7.2.2.2 in Volume 4B is one page longer in print
than in its draft (pf5b folios 2-35 against pp. 30-64, pf5c 1-119 against 65-184, pf6a 1-184
against 185-369), and that the extra page falls after the region's last err4b anchor (pf5b folio
31, pf5c 114, pf6a 180). The items after that anchor nevertheless carry one printed page
(draft folio + segment offset) under the basis "exact page unknown". Bring those records in line
with the evidence.

**Frozen rule (set 2026-12-07T22:24Z, before editing).** In `inventory/units/v4b/7.2.2*.exercises.tsv`,
a row whose evidence says `ex folio N, between <section>:text:1 and section end` has its `page`
widened from `p` to `p-(p+1)`, or from an extent `a-b` to `a-(b+1)`, capped at the section's last
page (64, 184, 369); in the unit TOML files, an item whose evidence says `between <section>:text:1
and section end` gets the same widening. Answer pages are untouched (each answer region is page for
page with its draft, #93). Standing stays `provisional`; evidence gains the reason. The MPR tails
(`mpr.exercises.tsv`, held by fascicle-inventory--v4b-mpr-answer-pages at the time) are out of
scope. #84's frozen investigation data are not edited. Budget: this session.

## Result (2026-12-07)

`tools/widen.py` widened 81 records: 80 exercise-page cells (7.2.2: 15, 7.2.2.1: 31, 7.2.2.2: 34;
70 single pages to `p-(p+1)`, 10 extents `a-b` to `a-(b+1)`, the last ones capped at 369) and
the 7.2.2 table on draft folio 33 (`61` to `61-62`). Standing stays provisional; each evidence
cell names the reason. Not done: the 22 MPR tail rows (3 exercise pages, 19 answer pages after
draft folio 42), whose file was held by another investigation; their ranges should run to the end
of what err4b establishes for MPR (exercises to p.29, answers to p.397). `software/validate/validate.py`:
0 problems.
