# Self-conjugate partition

> A partition equal to its conjugate, alpha = alpha^T, so its Ferrers diagram is symmetric about the diagonal; those of trace k correspond to partitions into k distinct odd parts (hooks), giving the generating function (1+z)(1+z^3)(1+z^5)...

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/self-conjugate-partition/

Concept `self-conjugate-partition`, type mathematical-object.

# Self-conjugate partition

A partition equal to its conjugate, alpha = alpha^T, so its Ferrers diagram is symmetric about the diagonal; those of trace k correspond to partitions into k distinct odd parts (hooks), giving the generating function (1+z)(1+z^3)(1+z^5)...

- **Record**: `self-conjugate-partition` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/self-conjugate-partition.toml))
- **Type**: mathematical-object
- **Aliases**: symmetric partition

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf3b/) [§7.2.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf3b/7.2.1.4/), p. 18 (draft pagination); observed): Exercise 15 (Sylvester): partitions with alpha = alpha^T.
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc3b-ps-gz) p.18

### Results

- **formula** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf3b/) [§7.2.1.4, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf3b/7.2.1.4/exercises/), p. 53 (draft pagination); observed): Answer 15: generating function (1+z)(1+z^3)(1+z^5)... = 1 + z/(1-z^2) + z^4/((1-z^2)(1-z^4)) + z^9/((1-z^2)(1-z^4)(1-z^6)) + ...
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc3b-ps-gz) p.53

## Where it is treated

| How | Section |
|---|---|
| occurs | pf3b [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf3b/7.2.1.4/) |
| occurs | v4f3 [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/v4f3/7.2.1.4/) |
| occurs | v4a [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/v4a/7.2.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Conjugate of a partition](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/conjugate-partition/) | (observed) | pf3b:7.2.1.4 p.18 ([fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc3b-ps-gz)): defined by conjugation |
| → requires | [Hook (of a Ferrers diagram)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/hook/) | (observed) | pf3b:7.2.1.4 p.53 ([fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc3b-ps-gz)): split into hooks |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Exercises

Exercises that the inventory's exercise-semantics records link to this concept, with what each asks. Problems and results are summarised on the exercise pages, in the inventory's own words.

| Exercise | Link | Task | Standing |
|---|---|---|---|
| pf3b [§7.2.1.4 exercise 15](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf3b/7.2.1.4/exercises/#ex-15-about) | concerns | derive | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-mcr-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/research/inventory/printed-mcr-concept-locators/) | `research/inventory/printed-mcr-concept-locators/` | 5  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/msc2020/) | [`05A17`](https://zbmath.org/classification/?q=cc%3A05A17) Combinatorial aspects of partitions of integers | broader external class | (observed) | code and label 'Combinatorial aspects of partitions of integers' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: partitions of integers; second reading 2026-12-08, [`research/crosswalk/mcr-msc-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mcr-msc-second-reader:) code and label 'Combinatorial aspects of partitions of integers' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc3b-ps-gz) p.18 (sha256 27406c17…, fetched afresh, digest checked): exercise 15 defines self-conjugate partitions (alpha = alpha^T); match judged agree (match strength remains a classification judgement) |
