# v4f1-printed-units: investigation log (append-only)

Claim: `fascicle-inventory--v4f1-printed-units` (mechanisms units:v4f1, align:err4f1-pf1; paths
research/inventory/v4f1-printed-units/, inventory/units/v4f1/), acquired 2026-12-07T08:58Z by
claude-code. Draws on research/errata/err4f1 and research/inventory/v4f0-published-unit-records
(both at a38d24a). Campaign lead 2 (printed v4f1 sections to pre-fascicle units) and the err4f1
part of lead 3 (docs/campaigns/2026-12-07.md).

## Frozen rule (2026-12-07T09:05Z, before building the alignment)

- **Range:** the printed Volume 4 Fascicle 1 (2009; Sections 7.1.3 and 7.1.4, preface, index) as
  addressed by the page keys of `err4f1.textxt`; its counterpart drafts pf1a (7.1.3) and pf1b (7.1.4).
- **Sources allowed:** the vendored `err4f1.textxt` heads (locators only, through
  research/inventory/initial-research-surface/data/errata-heads.tsv), the integrated err4f1 rows
  (inventory/errata/err4f1.textxt/) and the integrated pf1a/pf1b unit records and exercise
  sidecars (inventory/units/pf1a, pf1b). The printed fascicle is not freely available and is not read.
- **Completeness rule:** (a) every err4f1 head that names an exercise, answer, algorithm step,
  figure or numbered equation gets one alignment row in the 4f2/4f3 format (id, printed_key,
  printed_page, locator, number, zone, draft, offset, verdict), the verdict computed against the
  zone's constant offset (exact, off-by-N, no-draft-item); (b) a unit record per printed unit the
  errata rows already address (v4f1:preface, v4f1:7.1.3, v4f1:7.1.4, v4f1:index) plus the work
  record; (c) printed item lists are restated from the drafts only with the draft item id as
  provenance and standing `provisional` (zone offset) unless an errata head names that item on the
  predicted printed page (`observed` for that page only); items the errata add (new exercises,
  replacement text) recorded as divergences; counts the errata do not establish stay `unknown`.
- **Accuracy check:** >= 10 alignment rows and >= 10 unit-record assertions re-read against the
  heads and the draft records, recorded here.
- **Budget:** about 1.5 hours of wall time.
- **Copyright:** locators, labels and our own short notes only.

## Attempts

### Attempt 1: zone alignment in the 4f2/4f3 format (tools/align_4f1.py)
The existing research/errata/err4f1/data/errata-align-4f1.tsv lists both drafts' candidates for
each exercise/answer head without choosing a zone or a verdict. Assigning each printed page to one
zone (1-69 pf1a +0; 70-148 pf1b +70, p.70 exercises to pf1a; 149-186 pf1a answers +78; 187-244 pf1b
answers +108; offsets from research/errata/err4f1/README.md) and testing every head naming an
exercise, answer, step, figure or numbered equation: 70 rows, 55 exact, 5 off-by-one, 2 new
exercises, 8 equations whose draft pages no record held.

### Attempt 2: equation pages from the drafts (tools/eq_pages.py)
fasc1a.ps.gz and fasc1b.ps.gz downloaded 2026-12-07, SHA-256 equal to their registry pins,
rendered with Ghostscript pdfwrite and read with research/inventory/v1f1-mmix-draft/tools/pagetext.py
(unchanged). Each of the 8 equation numbers ends a line on exactly one draft page
(data/draft-equation-pages.tsv); all 8 land on draft page + zone offset. Result: **63 exact,
5 off-by-one, 2 no-draft-item** (data/errata-align-4f1.tsv; last column is the item the integrated
err4f1 row assigns). Off-by-one: exercise 58 (part (f) added; the draft item continues onto p.57),
answers 176 and 241 (continue onto the next draft page), answer 58 (the draft answer ends on p.81
and answer 59 opens p.82, yet print keys the end of answer 58 to p.160: a +1 layout drift, which the
err4f1 README also saw at 58(d)). Equation (67), the p.99 rewrite, is on draft p.29 = 99 - 70.

### Attempt 3: printed unit records (tools/build_units.py)
inventory/units/v4f1/: _work, preface, 7.1.3, 7.1.4, index (the units the err4f1 rows already
name), and exercise sidecars for 7.1.3 (217 + 1) and 7.1.4 (264 + 1). Every subsection, algorithm,
program, theorem, figure and table of pf1a/pf1b is restated with `draft = <draft id>`, printed page
= draft page + zone offset, standing provisional; items an err4f1 head names on exactly that page
cite the head in their evidence (algorithm H of answer 124 via step H2; Fig. 16; every exercise
and answer in the alignment). Exercise 218 (7.1.3, p.70) and 265 (7.1.4, p.148) are recorded as
errata additions with unknown rating. defines/uses are the drafts'. software/validate: 0 problems.

### Accuracy check (frozen rule: >= 10 alignment rows, >= 10 unit assertions; seed 20261207)
Alignment: 12 rows drawn (ids 11, 24, 33, 54, 55, 76, 77, 78, 81, 111, 112, 116): each printed
key occurs verbatim in err4f1.textxt and the named item is on the stated draft page of the rendered
draft, 12/12 (exercise 44's recommended-exercise marker defeated the first regex; it is on p.59).
Unit records: 12 items drawn (7.1.3 subsections Branchless computation, An application to directed
graphs, Filling, Tweaking several bytes at once, Working with the rightmost bits; Corollary L,
Theorems R and R'; 7.1.4 Theorem W, Algorithms B and K, ZDDs and prime implicants): the label is
on printed page - offset of the rendered draft, 12/12 (Theorem R' extracts as "R0"; answer 38's
Algorithm K is untitled, steps K1-K3 on p.83).

### Outcome
Alignment of err4f1 to pf1a/pf1b in the 4f2/4f3 format; the v4f1 printed units by provenance; the
pf1a, pf1b and v4f1 surface rows updated. Budget used: about 1 hour.
