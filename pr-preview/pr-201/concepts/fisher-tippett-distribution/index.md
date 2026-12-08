# Fisher-Tippett (Gumbel) distribution

> The extreme-value distribution F(x) = e^(-e^((a-x)/b)); the Erdos-Lehner limit law (43) for the number of parts of a random partition of n (Theorem 7.2.1.4E) has this form, with variance exactly 1 in Knuth's normalisation.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/concepts/fisher-tippett-distribution/

Concept `fisher-tippett-distribution`, type mathematical-object.

# Fisher-Tippett (Gumbel) distribution

The extreme-value distribution F(x) = e^(-e^((a-x)/b)); the Erdos-Lehner limit law (43) for the number of parts of a random partition of n (Theorem 7.2.1.4E) has this form, with variance exactly 1 in Knuth's normalisation.

- **Record**: `fisher-tippett-distribution` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/fisher-tippett-distribution.toml))
- **Type**: mathematical-object
- **Aliases**: Gumbel distribution, double exponential distribution

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf3b/) [§7.2.1.4, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf3b/7.2.1.4/exercises/), p. 57 (draft pagination); observed): Answer 35: the Erdos-Lehner distribution (43) of Theorem E is of this type; with C = pi/sqrt(6) its mode is (1/C) ln(1/C), about -0.194, its median about 0.092, its mean (gamma - ln C)/C, about 0.256, and its variance zeta(2)/C^2 = 1 exactly; the distribution e^(-e^((a-x)/b)) is commonly called Fisher-Tippett.
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc3b-ps-gz) p.57

### History

- **history** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf3b/) [§7.2.1.4, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf3b/7.2.1.4/exercises/), p. 57 (draft pagination); observed): R. A. Fisher and L. H. C. Tippett, Proc. Cambridge Phil. Soc. 24 (1928); Knuth's index lists Gumbel under 'see Fisher'.
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc3b-ps-gz) p.57

## Where it is treated

| How | Section |
|---|---|
| occurs | pf3b [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf3b/7.2.1.4/) |
| occurs | v4f3 [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/v4f3/7.2.1.4/) |
| occurs | v4a [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/v4a/7.2.1.4/) |

## Neighbourhood

## Exercises

Exercises that the inventory's exercise-semantics records link to this concept, with what each asks. Problems and results are summarised on the exercise pages, in the inventory's own words.

| Exercise | Link | Task | Standing |
|---|---|---|---|
| pf3b [§7.2.1.4 exercise 35](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf3b/7.2.1.4/exercises/#ex-35-about) | concerns | compute | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-mcr-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/research/inventory/printed-mcr-concept-locators/) | `research/inventory/printed-mcr-concept-locators/` | 5  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/classifications/msc2020/) | [`60G70`](https://zbmath.org/classification/?q=cc%3A60G70) Extreme value theory; extremal stochastic processes | broader external class | (observed) | code and label 'Extreme value theory; extremal stochastic processes' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: extreme value theory; second reading 2026-12-08, [`research/crosswalk/mcr-msc-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mcr-msc-second-reader:) code and label 'Extreme value theory; extremal stochastic processes' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc3b-ps-gz) p.57 (sha256 27406c17…, fetched afresh, digest checked): answer 35 names the limiting distribution e^(-e^((a-x)/b)) the Fisher-Tippett distribution; match judged agree (match strength remains a classification judgement) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/classifications/msc2020/) | [`60C05`](https://zbmath.org/classification/?q=cc%3A60C05) Combinatorial probability | related | (observed) | code and label 'Combinatorial probability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: a limit law for random partitions; second reading 2026-12-08, [`research/crosswalk/mcr-msc-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mcr-msc-second-reader:) code and label 'Combinatorial probability' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc3b-ps-gz) p.57 (sha256 27406c17…, fetched afresh, digest checked): it is the limit law for the number of parts of a random partition; match judged agree (match strength remains a classification judgement) |
