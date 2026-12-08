# Minimum-memory evaluation Cm(f)

> Evaluating f by in-place register updates x_j <- x_j op x_k with no extra storage; the backward-computation principle builds all functions of minimum-memory cost r from those of cost r - 1 by substituting x_j op x_k for x_j in their truth tables.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/minimum-memory-computation/

Concept `minimum-memory-computation`, type technique.

# Minimum-memory evaluation Cm(f)

Evaluating f by in-place register updates x_j <- x_j op x_k with no extra storage; the backward-computation principle builds all functions of minimum-memory cost r from those of cost r - 1 by substituting x_j op x_k for x_j in their truth tables.

- **Record**: `minimum-memory-computation` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/minimum-memory-computation.toml))
- **Type**: technique
- **Aliases**: evaluation in n registers, backward-computation principle

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf0c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf0c/) [§7.1.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf0c/7.1.2/), p. 5 (draft pagination); observed): Operations x_j(i) \<- x_j(i) op_i x_k(i), 1 \<= j(i), k(i) \<= n, with the result left in some register (eq. (12)); Cm(f) is the length of a shortest such computation. Example (13): four steps leave the median \<x1x2x3\> in x3.
  Evidence: [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc0c-ps-gz) p.5; register contents of (13) executed by [`research/inventory/pf0c-boolean-evaluation/tools/checks_text.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/tools/checks_text.py)

### Results

- **theorem** ([pf0c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf0c/) [§7.1.2, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf0c/7.1.2/exercises/), p. 30 (draft pagination); observed): Not every function can be evaluated in n registers: fewer than 2^118 of the 2^128 functions of 7 variables can (exercise 16; a non-affine minimum-memory function satisfies f(x) = f(x xor w) on a quarter of the inputs). Paterson (1977): n + 1 registers always suffice (exercise 17).
  Evidence: [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc0c-ps-gz) p.30; answers 16-17 pp.39-40
- **formula** ([pf0c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf0c/) [§7.1.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf0c/7.1.2/), p. 6 (draft pagination); observed): Backward principle: if f_l is the function computed by steps l..r, then f_l(x) = f_(l+1)(x with x_j replaced by x_j op x_k) (eq. (14)); the substituted truth tables follow from t by shifts and masks (eqs. (15)-(16), exercise 14), so the 5n(n-1) tables g(..., x_j op x_k, ...) of a function g with Cm(g) = r - 1 give the candidates of cost r (eq. (17)).
  Evidence: [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc0c-ps-gz) p.6

### Cost and measurements

- **data** ([pf0c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf0c/) [§7.1.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf0c/7.1.2/), p. 6 (draft pagination); observed): n = 4: all but 13 of the 222 classes have Cm = C; five have C = 5, Cm = 6 and eight have C = 6, Cm = 7, e.g. (x1 or x2) xor (x3 or x4) xor (x1 x2 x3 x4), of cost 6 by formula (18) but with no minimum-memory chain shorter than 7. All symmetric functions of 4 and 5 variables have Cm = C; no simple proof is known.
  Evidence: [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc0c-ps-gz) p.6-7,10; recomputed: [`research/inventory/pf0c-boolean-evaluation/tools/chains4.c`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/tools/chains4.c) (exhaustive canonical enumeration) + analyse_n4.py, output [`research/inventory/pf0c-boolean-evaluation/data/reproduction-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/data/reproduction-run.txt) (13 classes, split 5 + 8; formula (18) executed by [`research/inventory/pf0c-boolean-evaluation/tools/checks_text.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/tools/checks_text.py))
- **data** ([pf0c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf0c/) [§7.1.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf0c/7.1.2/), p. 6 (draft pagination); provisional): Independent tally (not printed): n = 4 minimum-memory costs Cm = 0..7 occur in 2, 2, 5, 20, 34, 70, 69, 20 classes and 10, 60, 456, 2474, 10624, 22840, 24080, 4992 functions; every 4-variable function is computable in minimum memory.
  Evidence: recomputed: [`research/inventory/pf0c-boolean-evaluation/tools/chains4.c`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/tools/chains4.c) (exhaustive canonical enumeration) + analyse_n4.py, output [`research/inventory/pf0c-boolean-evaluation/data/reproduction-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/data/reproduction-run.txt)
- **data** ([pf0c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf0c/) [§7.1.2, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf0c/7.1.2/exercises/), p. 40 (draft pagination); observed): n = 5 with steps x_j \<- x_k op x_l allowed (answer 18): Cm = 0..14 for 2, 2, 5, 20, 93, 389, 1960, 10459, 47604, 135990, 198092, 123590, 21540, 472, 0 classes; 75908 classes (575963136 functions) cannot be evaluated in minimum memory at all, e.g. the 5-cycle function (x1x2) or (x2x3) or ... or (x5x1), which has C = 7.
  Evidence: [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc0c-ps-gz) p.40; answer 18 p.40; not recomputed here

### Limitations

- **limitation** ([pf0c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf0c/) [§7.1.2, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf0c/7.1.2/exercises/), p. 30 (draft pagination); observed): Open (exercise 24, \[47\]): does every symmetric function have Cm(f) = C(f)? Known only for n \<= 5 (answer 24).
  Evidence: [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc0c-ps-gz) p.30; answer 24 p.41

## Where it is treated

| How | Section |
|---|---|
| defined | pf0c [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf0c/7.1.2/) |
| defined | v4f0 [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f0/7.1.2/) |
| defined | v4a [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4a/7.1.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Boolean chain (straight-line Boolean computation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/boolean-chain/) | (observed) | pf0c p.6 ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc0c-ps-gz)) |
| ← required by | [Exact minimum cost via top-down, bottom-up and special chains](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/top-down-bottom-up-chain-search/) | (observed) | pf0c p.7 ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc0c-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all4a-pre.ps.gz:285`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#all4a-pre-ps-gz-285) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4a/) | p. 562, replacement for lines 2{8 of answer 15 | answer | Lines 2-8 of answer 15 are replaced by minimum-memory evaluation sequences for the four parts of the new exercise 15. | (observed) |
| [`all4a-pre.ps.gz:88`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#all4a-pre-ps-gz-88) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4a/) | p. 114, replacement for (45) and the line above it | math | Display (45) and the line above are replaced by an 11-step chain with fewer than 1.6 operations per output, found by Corey Plover in 2011, which chooses x_7 non-greedily. | (observed) |
| [`all4a-pre.ps.gz:94`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#all4a-pre-ps-gz-94) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4a/) | p. 126, replacement for exercise 15 | new-exercise | Exercise 15 is replaced by a [28] exercise asking for short minimum-memory evaluations of four specific symmetric Boolean functions and the function in (18). | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf0c-boolean-evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/inventory/pf0c-boolean-evaluation/) | `research/inventory/pf0c-boolean-evaluation/` | 5 observation, 3 next, 1 finding, 1 disagreement | 14 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/msc2020/) | [`68Q06`](https://zbmath.org/classification/?q=cc%3A68Q06) Networks and circuits as models of computation; circuit complexity | related | (observed) | code and label 'Networks and circuits as models of computation; circuit complexity' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf0c ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc0c-ps-gz), sha256 413e1f3b…) p.5, p.6: evaluation in n registers by steps x_j <- x_j op x_k; Cm(f) versus the chain cost C(f); match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0c-facets-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/msc2020/) | [`06E30`](https://zbmath.org/classification/?q=cc%3A06E30) Boolean functions | related | (observed) | code and label 'Boolean functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf0c ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc0c-ps-gz), sha256 413e1f3b…) p.6: backward computation on truth tables of Boolean functions; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0c-facets-second-reader)) |
