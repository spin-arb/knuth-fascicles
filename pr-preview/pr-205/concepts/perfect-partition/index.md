# Perfect partition

> A multiset of positive integers summing to n with exactly n+1 submultisets, which are then partitions of 0, 1, ..., n each exactly once (MacMahon 1886); they correspond to ordered factorizations of n+1, as in mixed-radix notation.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/perfect-partition/

Concept `perfect-partition`, type mathematical-object.

# Perfect partition

A multiset of positive integers summing to n with exactly n+1 submultisets, which are then partitions of 0, 1, ..., n each exactly once (MacMahon 1886); they correspond to ordered factorizations of n+1, as in mixed-radix notation.

- **Record**: `perfect-partition` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/perfect-partition.toml))
- **Type**: mathematical-object

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf3b/) [§7.2.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf3b/7.2.1.4/), p. 25 (draft pagination); observed): Exercise 67: {1,1,1,1,1}, {2,2,1} and {3,1,1} are perfect partitions of 5.
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc3b-ps-gz) p.25

### How it works

- **construction** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf3b/) [§7.2.1.4, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf3b/7.2.1.4/exercises/), p. 64 (draft pagination); observed): Answer 67: for n+1 = q1 q2 ... qr with every q_j \>= 2, the multiset {(q1-1)\*1, (q2-1)\*q1, ..., (qr-1)\*q1...q(r-1)} is perfect, and all perfect partitions arise so; the order of the factors matters;
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc3b-ps-gz) p.64

## Where it is treated

| How | Section |
|---|---|
| occurs | pf3b [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf3b/7.2.1.4/) |
| occurs | v4f3 [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f3/7.2.1.4/) |
| occurs | v4a [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4a/7.2.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Mixed-radix notation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/mixed-radix-number-system/) | (observed) | pf3b:7.2.1.4 p.64 ([fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc3b-ps-gz)): the correspondence is mixed-radix notation |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Exercises

Exercises that the inventory's exercise-semantics records link to this concept, with what each asks. Problems and results are summarised on the exercise pages, in the inventory's own words.

| Exercise | Link | Task | Standing |
|---|---|---|---|
| pf3b [§7.2.1.4 exercise 67](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf3b/7.2.1.4/exercises/#ex-67-about) | concerns | construct, characterise | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-mcr-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/inventory/printed-mcr-concept-locators/) | `research/inventory/printed-mcr-concept-locators/` | 5  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/msc2020/) | [`05A17`](https://zbmath.org/classification/?q=cc%3A05A17) Combinatorial aspects of partitions of integers | broader external class | (observed) | code and label 'Combinatorial aspects of partitions of integers' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: partitions of integers; second reading 2026-12-08, [`research/crosswalk/mcr-msc-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mcr-msc-second-reader:) code and label 'Combinatorial aspects of partitions of integers' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc3b-ps-gz) p.25 (sha256 27406c17…, fetched afresh, digest checked): exercise 67 (MacMahon): a multiset with n+1 submultisets that partition 0..n; match judged agree (match strength remains a classification judgement) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/msc2020/) | [`11P81`](https://zbmath.org/classification/?q=cc%3A11P81) Elementary theory of partitions | related | (observed) | code and label 'Elementary theory of partitions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: elementary partition theory; second reading 2026-12-08, [`research/crosswalk/mcr-msc-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mcr-msc-second-reader:) code and label 'Elementary theory of partitions' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc3b-ps-gz) p.25 (sha256 27406c17…, fetched afresh, digest checked), [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc3b-ps-gz) p.64 (sha256 27406c17…, fetched afresh, digest checked): answer 67 constructs them from ordered factorizations of n+1; match judged agree (match strength remains a classification judgement) |
