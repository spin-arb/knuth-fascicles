# Joint partition

> A pair (a_1 >= ... >= a_r; b_1 > ... > b_s) of an ordinary and a distinct-parts partition whose parts sum to n together; drawn as a merged Ferrers diagram with marked corners, conjugation maps joint partitions to joint partitions and yields the z-nomial theorem.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/joint-partition/

Concept `joint-partition`, type mathematical-object.

# Joint partition

A pair (a_1 >= ... >= a_r; b_1 > ... > b_s) of an ordinary and a distinct-parts partition whose parts sum to n together; drawn as a merged Ferrers diagram with marked corners, conjugation maps joint partitions to joint partitions and yields the z-nomial theorem.

- **Record**: `joint-partition` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/joint-partition.toml))
- **Type**: mathematical-object

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf3b/) [§7.2.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf3b/7.2.1.4/), p. 19 (draft pagination); observed): Exercise 17: sequences a_1 \>= ... \>= a_r and b_1 \> ... \> b_s of positive integers with total n; s = 0 gives an ordinary partition and r = 0 a partition into distinct parts.
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc3b-ps-gz) p.19

### How it works

- **construction** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf3b/) [§7.2.1.4, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf3b/7.2.1.4/exercises/), p. 53 (draft pagination); observed): Answer 17(b): merge the parts in one diagram (a_i above b_j when a_i \>= b_j) and mark the last dot of each b_j; marks fall only in corners, so the transpose is again a joint partition; (8,8,5; 9,7,5,2) transposes to (7,6,6,4,3; 7,6,4,1).
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc3b-ps-gz) p.53

### Results

- **formula** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf3b/) [§7.2.1.4, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf3b/7.2.1.4/exercises/), p. 53 (draft pagination); observed): Answer 17(a): sum over joint partitions of u^(r+s) v^s z^n is prod (1 + uvz^k) / prod (1 - uz^k).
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
| → requires | [Partition into distinct parts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/distinct-part-partition/) | (observed) | pf3b:7.2.1.4 p.19 ([fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc3b-ps-gz)): the b's form one |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Exercises

Exercises that the inventory's exercise-semantics records link to this concept, with what each asks. Problems and results are summarised on the exercise pages, in the inventory's own words.

| Exercise | Link | Task | Standing |
|---|---|---|---|
| pf3b [§7.2.1.4 exercise 17](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf3b/7.2.1.4/exercises/#ex-17-about) | concerns | derive | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-mcr-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/research/inventory/printed-mcr-concept-locators/) | `research/inventory/printed-mcr-concept-locators/` | 5  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/msc2020/) | [`05A17`](https://zbmath.org/classification/?q=cc%3A05A17) Combinatorial aspects of partitions of integers | broader external class | (observed) | code and label 'Combinatorial aspects of partitions of integers' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: partitions of integers; second reading 2026-12-08, [`research/crosswalk/mcr-msc-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mcr-msc-second-reader:) code and label 'Combinatorial aspects of partitions of integers' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc3b-ps-gz) p.19 (sha256 27406c17…, fetched afresh, digest checked): exercise 17 defines a joint partition of n as a pair of an ordinary and a distinct-parts partition; match judged agree (match strength remains a classification judgement) |
