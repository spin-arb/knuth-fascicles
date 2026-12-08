# Random generation of combinatorial objects

> Produce one object of a class uniformly at random, typically by choosing parts with probabilities proportional to counts; for partitions Knuth gives Nijenhuis and Wilf's algorithm on the part-count representation, using a table of p(0..n).

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/random-generation/

Concept `random-generation`, type technique.

# Random generation of combinatorial objects

Produce one object of a class uniformly at random, typically by choosing parts with probabilities proportional to counts; for partitions Knuth gives Nijenhuis and Wilf's algorithm on the part-count representation, using a table of p(0..n).

- **Record**: `random-generation` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/random-generation.toml))
- **Type**: technique
- **Aliases**: uniform random sampling

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### How it works

- **method** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf3b/) [§7.2.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf3b/7.2.1.4/), p. 21 (draft pagination); observed): Exercise 47 (Nijenhuis and Wilf 1975): with p(0..n) tabulated, the algorithm builds the part counts c1...cn of a random partition step by step; answer 47 shows a pair (j, k) is chosen with probability k p(m - jk)/(m p(m)).
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc3b-ps-gz) p.21

### Results

- **theorem** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf3b/) [§7.2.1.4, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf3b/7.2.1.4/exercises/), p. 58 (draft pagination); observed): Answer 47: by induction on n each partition arises with probability 1/p(n).
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc3b-ps-gz) p.58

### Cost and measurements

- **cost** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf3b/) [§7.2.1.4, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf3b/7.2.1.4/exercises/), p. 58 (draft pagination); observed): Answer 48: average running time of order n^(3/2); a more precise analysis is called desirable.
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc3b-ps-gz) p.58

## Where it is treated

| How | Section |
|---|---|
| occurs | pf3b [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf3b/7.2.1.4/) |
| occurs | v4f3 [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/v4f3/7.2.1.4/) |
| occurs | v4a [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/v4a/7.2.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Partition of an integer](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/integer-partition/) | (provisional) | classification judgement: exercise 47 samples partitions |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Exercises

Exercises that the inventory's exercise-semantics records link to this concept, with what each asks. Problems and results are summarised on the exercise pages, in the inventory's own words.

| Exercise | Link | Task | Standing |
|---|---|---|---|
| pf3b [§7.2.1.4 exercise 47](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf3b/7.2.1.4/exercises/#ex-47-about) | concerns | prove | (observed) |
| pf3b [§7.2.1.4 exercise 48](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf3b/7.2.1.4/exercises/#ex-48-about) | concerns | analyse | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-mcr-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/research/inventory/printed-mcr-concept-locators/) | `research/inventory/printed-mcr-concept-locators/` | 5  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/msc2020/) | [`68W20`](https://zbmath.org/classification/?q=cc%3A68W20) Randomized algorithms | broader external class | (observed) | code and label 'Randomized algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: a randomized algorithm; second reading 2026-12-08, [`research/crosswalk/mcr-msc-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mcr-msc-second-reader:) code and label 'Randomized algorithms' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc3b-ps-gz) p.21 (sha256 27406c17…, fetched afresh, digest checked): exercise 47 (Nijenhuis and Wilf) generates a random partition so that each occurs with equal probability; match judged agree (match strength remains a classification judgement) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/msc2020/) | [`05A17`](https://zbmath.org/classification/?q=cc%3A05A17) Combinatorial aspects of partitions of integers | related | (observed) | code and label 'Combinatorial aspects of partitions of integers' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: applied to integer partitions in 7.2.1.4; second reading 2026-12-08, [`research/crosswalk/mcr-msc-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mcr-msc-second-reader:) code and label 'Combinatorial aspects of partitions of integers' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc3b-ps-gz) p.21 (sha256 27406c17…, fetched afresh, digest checked), [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc3b-ps-gz) p.58 (sha256 27406c17…, fetched afresh, digest checked): applied to partitions of n in the part-count representation; match judged agree (match strength remains a classification judgement) |
