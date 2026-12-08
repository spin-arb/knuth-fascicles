# Ramanujan's congruences for p(n)

> p(n) is a multiple of 5 when n mod 5 = 4 and of 7 when n mod 7 = 5 (Ramanujan 1919); the proof in exercise 24 uses Jacobi's cube identity and B(z)^p = B(z^p) mod p.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/ramanujan-congruences/

Concept `ramanujan-congruences`, type theorem.

# Ramanujan's congruences for p(n)

p(n) is a multiple of 5 when n mod 5 = 4 and of 7 when n mod 7 = 5 (Ramanujan 1919); the proof in exercise 24 uses Jacobi's cube identity and B(z)^p = B(z^p) mod p.

- **Record**: `ramanujan-congruences` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/ramanujan-congruences.toml))
- **Type**: theorem
- **Aliases**: p(5n+4) = 0 (mod 5), p(7n+5) = 0 (mod 7)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf3b/) [§7.2.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf3b/7.2.1.4/), p. 20 (draft pagination); observed): Exercise 24: with A(z) = prod (1 - z^k)^4, \[z^n\] A(z) and \[z^n\] A(z) B(z)^5 are multiples of 5 when n mod 5 = 4, hence so is p(n).
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc3b-ps-gz) p.20
- **formula** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf3b/) [§7.2.1.4, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf3b/7.2.1.4/exercises/), p. 55 (draft pagination); observed): Answer 24: Ramanujan's formulas p(5n+4)/5 = \[z^n\] P(z)^6/P(z^5) and an analogous one for p(7n+5)/7.
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc3b-ps-gz) p.55

### History

- **history** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf3b/) [§7.2.1.4, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf3b/7.2.1.4/exercises/), p. 55 (draft pagination); observed): Proc. Cambridge Philos. Soc. 19 (1919); Atkin and Swinnerton-Dyer (1953) proved Dyson's rank conjecture.
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc3b-ps-gz) p.55

## Where it is treated

| How | Section |
|---|---|
| occurs | pf3b [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf3b/7.2.1.4/) |
| occurs | v4f3 [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f3/7.2.1.4/) |
| occurs | v4a [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4a/7.2.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Jacobi's identity for prod (1 - z^k)^3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/jacobi-cube-identity/) | (observed) | pf3b:7.2.1.4 p.55 ([fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc3b-ps-gz)): used in part (a) |
| ← required by | [Dyson's rank of a partition](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/dyson-rank/) | (observed) | pf3b:7.2.1.4 p.55 ([fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc3b-ps-gz)): it explains them |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Exercises

Exercises that the inventory's exercise-semantics records link to this concept, with what each asks. Problems and results are summarised on the exercise pages, in the inventory's own words.

| Exercise | Link | Task | Standing |
|---|---|---|---|
| pf3b [§7.2.1.4 exercise 24](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf3b/7.2.1.4/exercises/#ex-24-about) | establishes | prove | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-mcr-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/inventory/printed-mcr-concept-locators/) | `research/inventory/printed-mcr-concept-locators/` | 5  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/msc2020/) | [`11P83`](https://zbmath.org/classification/?q=cc%3A11P83) Partitions; congruences and congruential restrictions | broader external class | (observed) | code and label 'Partitions; congruences and congruential restrictions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: partition congruences; second reading 2026-12-08, [`research/crosswalk/mcr-msc-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mcr-msc-second-reader:) code and label 'Partitions; congruences and congruential restrictions' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc3b-ps-gz) p.20 (sha256 27406c17…, fetched afresh, digest checked), [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc3b-ps-gz) p.55 (sha256 27406c17…, fetched afresh, digest checked): exercise 24: p(n) is a multiple of 5 when n mod 5 = 4; match judged agree (match strength remains a classification judgement) |
