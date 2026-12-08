# Bonferroni inequalities

> Partial sums of the inclusion-exclusion formula alternately overestimate and underestimate: stopping after an odd term gives at most the true count, after an even term at least it.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/concepts/bonferroni-inequalities/

Concept `bonferroni-inequalities`, type theorem.

# Bonferroni inequalities

Partial sums of the inclusion-exclusion formula alternately overestimate and underestimate: stopping after an odd term gives at most the true count, after an even term at least it.

- **Record**: `bonferroni-inequalities` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/bonferroni-inequalities.toml))
- **Type**: theorem
- **Aliases**: bracketing property of inclusion-exclusion

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf3b/) [§7.2.1.4, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf3b/7.2.1.4/exercises/), p. 57 (draft pagination); observed): Answer 37: an object with q properties is counted sum_{j\<=r} (-1)^j C(q,j) = (-1)^r C(q-1,r) times by the partial sum ending at term r, at most \[q = 0\] for odd r and at least for even r; the generalised principle of exercise 1.3.3-26 brackets likewise.
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc3b-ps-gz) p.57

### History

- **history** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf3b/) [§7.2.1.4, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf3b/7.2.1.4/exercises/), p. 57 (draft pagination); observed): C. Bonferroni, Pubblicazioni del R. Istituto Superiore di Scienze Economiche e Commerciali di Firenze 8 (1936).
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
| pf3b [§7.2.1.4 exercise 37](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf3b/7.2.1.4/exercises/#ex-37-about) | concerns | prove | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-mcr-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/research/inventory/printed-mcr-concept-locators/) | `research/inventory/printed-mcr-concept-locators/` | 5  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/classifications/msc2020/) | [`60E15`](https://zbmath.org/classification/?q=cc%3A60E15) Inequalities; stochastic orderings | related | (provisional) | code and label 'Inequalities; stochastic orderings' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: probabilistic inequalities; second reading 2026-12-08, [`research/crosswalk/mcr-msc-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mcr-msc-second-reader:) code and label 'Inequalities; stochastic orderings' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc3b-ps-gz) p.57 (sha256 27406c17…, fetched afresh, digest checked): answer 37 states the bracketing of inclusion-exclusion partial sums as bounds on counts; probability does not appear, so 60E15 is secondary; match corrected from broadMatch to relatedMatch, so a further reader is needed (match strength is a classification judgement) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/classifications/msc2020/) | [`05A20`](https://zbmath.org/classification/?q=cc%3A05A20) Combinatorial inequalities | broader external class | (provisional) | code and label 'Combinatorial inequalities' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: combinatorial inequalities; second reading 2026-12-08, [`research/crosswalk/mcr-msc-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mcr-msc-second-reader:) code and label 'Combinatorial inequalities' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc3b-ps-gz) p.57 (sha256 27406c17…, fetched afresh, digest checked): the partial-sum bounds are inequalities on counts of combinatorial objects, so 05A20 is the primary (broader) class; match corrected from relatedMatch to broadMatch, so a further reader is needed (match strength is a classification judgement) |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
