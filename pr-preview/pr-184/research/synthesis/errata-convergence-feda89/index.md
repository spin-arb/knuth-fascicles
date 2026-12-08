# Errata convergence: does a longer fascicle life mean fewer errata in the hardcover? (8 December 2026)

> Investigation research/synthesis/errata-convergence-feda89/ of the knuth-fascicles inventory: 5 recorded findings, 2 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/research/synthesis/errata-convergence-feda89/

Investigation `research/synthesis/errata-convergence-feda89/`.

# Errata convergence: does a longer fascicle life mean fewer errata in the hardcover? (8 December 2026)

- **Record**: [`research/synthesis/errata-convergence-feda89/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/synthesis/errata-convergence-feda89/)
- **Programme**: unknown
- **Log**: [`research/synthesis/errata-convergence-feda89/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/synthesis/errata-convergence-feda89/LOG.md)
- **Data files**: 4

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/synthesis/errata-convergence-feda89/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/synthesis/errata-convergence-feda89/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | C1: R1 survives item-level classification. Of 415 hardcover errata in the 16 pair windows, 328 fall on carried-over material, 3 on material new to the hardcover (conjecture) and 84 are unknown; counting only carried-over bugs, long-exposure sections draw a median 0.10 of the fascicle's bugs against 0.56 for short exposure (0.14 against 0.55 on the pairs with at most 25% unknown rows). | data/items.tsv; data/pairs.tsv; data/verdict.txt — Assumes: counterparts rest on the integrated provisional alignments (exercise tables, unit records, page segments and zones) |
| [2](#finding-2) | observation | C2: R1 is not an artefact of the equal-window rule, the hardcover's reporting era, section length or item mix: in one fixed 640-day window the medians are 0.10 against 1.45; within 4A (one hardcover, one reporting era) 0.10 against 1.00; pages and answer shares overlap across the groups (Spearman pages vs ratio 0.06). | data/confounds.tsv; data/verdict.txt |
| [3](#finding-3) | conjecture | C3: Exposure is inseparable from fascicle publication order inside 4A (Fascicles 2-4 in 2005-2006, 0-1 in 2008-2009, one hardcover in 2010), but 4B's short-exposure pairs from 2019 fascicles behave like 4A's, which argues against fascicle era as the cause. | data/confounds.tsv (fascicle_first_year) — Assumes: 16 pairs from two hardcovers cannot show causation |
| [4](#finding-4) | observation | C4: Hardcover exercise errata fall on exercises the fascicle errata had already touched at 1.7 times the base rate (68 of 219 against 422 of 2,311 aligned exercises; z = 4.9). Long-exposure sections' few residual hardcover bugs fall mostly on touched material (15 of 21); short-exposure ones mostly on untouched material (65 of 103). | data/pairs.tsv; data/verdict.txt — Assumes: whether rework introduces bugs or long exercises attract errata in both eras is not separable here |
| [5](#finding-5) | prediction | C5: Recorded 2026-12-08 before any 4C errata: with L the dated span of Fascicle 7's errata when 4C's first erratum appears, 4C 7.2.2.3's bug ratio in the equal window will be >= 0.20 if L < 3 years (central 0.4-0.8) and <= 0.45 if L >= 4.8 years; either opposite outcome falsifies it. | LOG.md (Dated prediction) — Assumes: window and measure as synth.py |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/classify.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/synthesis/errata-convergence-feda89/tools/classify.py)
- [`tools/verdict.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/synthesis/errata-convergence-feda89/tools/verdict.py)
