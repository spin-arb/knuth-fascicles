# P-partition

> A nonnegative composition a_1...a_m of n satisfying inequalities a_j >= a_k prescribed by a partial order P (MacMahon's 'up-down' example); by stable sorting each falls under exactly one topological permutation, so their generating function is sum z^(index of the permutation) / ((1-z)...(1-z^m)).

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/p-partition/

Concept `p-partition`, type mathematical-object.

# P-partition

A nonnegative composition a_1...a_m of n satisfying inequalities a_j >= a_k prescribed by a partial order P (MacMahon's 'up-down' example); by stable sorting each falls under exactly one topological permutation, so their generating function is sum z^(index of the permutation) / ((1-z)...(1-z^m)).

- **Record**: `p-partition` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/p-partition.toml))
- **Type**: mathematical-object
- **Aliases**: partition satisfying a partial order

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf3b/) [§7.2.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf3b/7.2.1.4/), p. 24 (draft pagination); observed): Exercise 66: compositions of n obeying a given partial order; MacMahon split the solutions of an up-down system into five nonoverlapping types.
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc3b-ps-gz) p.24

### Results

- **theorem** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf3b/) [§7.2.1.4, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf3b/7.2.1.4/exercises/), p. 63 (draft pagination); observed): Answer 66: stably sorting a solution gives a unique topological permutation (an output of Algorithm 7.2.1.2V); strict inequalities fall at its descents, and the generating function is sum over those permutations of z^(index) / ((1-z)(1-z^2)...(1-z^m)).
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc3b-ps-gz) p.63

## Where it is treated

| How | Section |
|---|---|
| occurs | pf3b [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf3b/7.2.1.4/) |
| occurs | v4f3 [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f3/7.2.1.4/) |
| occurs | v4a [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4a/7.2.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Algorithm 7.2.1.2V (All topological sorts)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/algorithm-7-2-1-2v/) | (observed) | pf3b:7.2.1.4 p.63 ([fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc3b-ps-gz)): enumerates the topological permutations |
| → requires | [Index (major index) of a permutation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/major-index/) | (observed) | pf3b:7.2.1.4 p.63 ([fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc3b-ps-gz)): the exponent |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Exercises

Exercises that the inventory's exercise-semantics records link to this concept, with what each asks. Problems and results are summarised on the exercise pages, in the inventory's own words.

| Exercise | Link | Task | Standing |
|---|---|---|---|
| pf3b [§7.2.1.4 exercise 66](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf3b/7.2.1.4/exercises/#ex-66-about) | concerns | derive, design | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-mcr-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/research/inventory/printed-mcr-concept-locators/) | `research/inventory/printed-mcr-concept-locators/` | 5  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/msc2020/) | [`05A17`](https://zbmath.org/classification/?q=cc%3A05A17) Combinatorial aspects of partitions of integers | broader external class | (observed) | code and label 'Combinatorial aspects of partitions of integers' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: partitions of integers; second reading 2026-12-08, [`research/crosswalk/mcr-msc-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mcr-msc-second-reader:) code and label 'Combinatorial aspects of partitions of integers' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc3b-ps-gz) p.24 (sha256 27406c17…, fetched afresh, digest checked): exercise 66 replaces a1 >= a2 >= ... by a partial order on nonnegative compositions; match judged agree (match strength remains a classification judgement) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/msc2020/) | [`06A07`](https://zbmath.org/classification/?q=cc%3A06A07) Combinatorics of partially ordered sets | related | (observed) | code and label 'Combinatorics of partially ordered sets' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: combinatorics of partially ordered sets; second reading 2026-12-08, [`research/crosswalk/mcr-msc-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mcr-msc-second-reader:) code and label 'Combinatorics of partially ordered sets' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc3b-ps-gz) p.24 (sha256 27406c17…, fetched afresh, digest checked), [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc3b-ps-gz) p.63 (sha256 27406c17…, fetched afresh, digest checked): the inequalities form a partial order, enumerated through topological sortings; match judged agree (match strength remains a classification judgement) |
