# Corollary 7.2.2.9V (integrality of the variance)

> If every node cost is an integer, the variance of Algorithm 7.2.2.9C's estimate is an integer, although the sampling probabilities are arbitrary rationals.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-135/concepts/corollary-7-2-2-9v/

Concept `corollary-7-2-2-9v`, type theorem.

# Corollary 7.2.2.9V (integrality of the variance)

If every node cost is an integer, the variance of Algorithm 7.2.2.9C's estimate is an integer, although the sampling probabilities are arbitrary rationals.

- **Record**: `corollary-7-2-2-9v` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/corollary-7-2-2-9v.toml))
- **Type**: theorem
- **Aliases**: Corollary V (Section 7.2.2.9)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf9c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-135/works/pf9c/) [§7.2.2.9](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-135/works/pf9c/7.2.2.9/), p. 12 (draft pagination); observed): Integer node costs imply integer var(X) for Chen's estimator on any stratified tree.
  Evidence: [fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-135/sources/#src-fasc9c-ps-gz) p.12
- **proof** ([pf9c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-135/works/pf9c/) [§7.2.2.9, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-135/works/pf9c/7.2.2.9/exercises/), p. 20 (draft pagination); observed): Immediate from Theorem V, since hefts are integers (they count clones in partial imitation trees); Chen noted it in his 1989 thesis.
  Evidence: [fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-135/sources/#src-fasc9c-ps-gz) answer 35(g) p.20

### Cost and measurements

- **data** ([pf9c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-135/works/pf9c/) [§7.2.2.9](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-135/works/pf9c/7.2.2.9/), p. 7 (draft pagination); observed): Every exact variance in the section is an integer, e.g. 2 and 137,328,404 for the stratified binary trees of Pi8 and Pi64.
  Evidence: [fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-135/sources/#src-fasc9c-ps-gz) p.7; also integers for random integer costs on Fig. 403 in [`research/inventory/concepts-backtrack-estimation-9c/data/readback-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtrack-estimation-9c/data/readback-run.txt)

## Where it is treated

| How | Section |
|---|---|
| defined | `pf9c:7.2.2.9:cor-V` (no unit record yet) |
| defines (unit record) | pf9c [§7.2.2.9 Estimating backtrack costs](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-135/works/pf9c/7.2.2.9/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Theorem 7.2.2.9V (variance of Chen's estimator via critical pairs and hefts)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-135/concepts/theorem-7-2-2-9v/) | (observed) | pf9c:7.2.2.9 p.12; answer 35 p.20 ([fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-135/sources/#src-fasc9c-ps-gz)) |
| → analyses | [Algorithm 7.2.2.9C (Chen subset sampling)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-135/concepts/algorithm-7-2-2-9c/) | (observed) | pf9c:7.2.2.9 p.12 ([fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-135/sources/#src-fasc9c-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [concepts-backtrack-estimation-9c: concept layer for Section 7.2.2.9 (pre-fascicle 9c)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-135/research/inventory/concepts-backtrack-estimation-9c/) | `research/inventory/concepts-backtrack-estimation-9c/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-135/classifications/msc2020/) | [`68W40`](https://zbmath.org/classification/?q=cc%3A68W40) Analysis of algorithms | broader external class | (observed) | code and label 'Analysis of algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf9c ([fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-135/sources/#src-fasc9c-ps-gz), sha256 db40a834…) p.12: Corollary V states that var(X) of Algorithm C's estimate is an integer when every node cost is; a result about the algorithm's output distribution, within analysis of algorithms; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5b-pf9c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5b-pf9c-facets-second-reader)) |
