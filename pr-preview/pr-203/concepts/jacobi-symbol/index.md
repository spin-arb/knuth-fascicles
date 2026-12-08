# Jacobi symbol

> The generalisation (a/m) of the Legendre symbol to odd m, multiplicative in m (exercise 4.5.4-23); Lehmer used it to give explicit formulas for the Hardy-Ramanujan-Rademacher coefficients A_k(n) at prime powers k.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/jacobi-symbol/

Concept `jacobi-symbol`, type notation.

# Jacobi symbol

The generalisation (a/m) of the Legendre symbol to odd m, multiplicative in m (exercise 4.5.4-23); Lehmer used it to give explicit formulas for the Hardy-Ramanujan-Rademacher coefficients A_k(n) at prime powers k.

- **Record**: `jacobi-symbol` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/jacobi-symbol.toml))
- **Type**: notation
- **Aliases**: (a/m)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **formula** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/) [§7.2.1.4, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/exercises/), p. 56 (draft pagination); observed): Answer 28: Lehmer's explicit formulas for A_{p^e}(n) (p = 2, 3 and p \>= 5) are written with the Jacobi symbol of exercise 4.5.4-23 and a sine or cosine of 4 pi m / p^e.
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3b-ps-gz) p.56

## Where it is treated

| How | Section |
|---|---|
| occurs | pf3b [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/) |
| occurs | v4f3 [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/7.2.1.4/) |
| occurs | v4a [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.4/) |

## Neighbourhood

## Exercises

Exercises that the inventory's exercise-semantics records link to this concept, with what each asks. Problems and results are summarised on the exercise pages, in the inventory's own words.

| Exercise | Link | Task | Standing |
|---|---|---|---|
| pf3b [§7.2.1.4 exercise 28](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/exercises/#ex-28-about) | uses | prove | (observed) |

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err2-2e.ps.gz:354`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err2-2e-ps-gz-354) | v2e2 | p. 396, new sentence to follow line 3 of exercise 23 | cross-ref | Exercise 23 notes that the symbol generalises the Legendre symbol of exercise 1.2.4-47. | (observed) |
| [`err2-2e.ps.gz:640`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err2-2e-ps-gz-640) | v2e2 | p. 616, new answer | answer | New answer 43: using the Jacobi symbol and random samples to predict square-root parity bits. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-pf3b-pf0a-v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/) | `research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/` | 4 observation | 12 |
| [printed-mcr-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/printed-mcr-concept-locators/) | `research/inventory/printed-mcr-concept-locators/` | 5  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`11A15`](https://zbmath.org/classification/?q=cc%3A11A15) Power residues, reciprocity | broader external class | (observed) | code and label 'Power residues, reciprocity' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: power residues and reciprocity; second reading 2026-12-08, [`research/crosswalk/mcr-msc-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mcr-msc-second-reader:) code and label 'Power residues, reciprocity' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3b-ps-gz) p.56 (sha256 27406c17…, fetched afresh, digest checked): Lehmer's formulas for A_k(n) use the Jacobi symbol of exercise 4.5.4-23; match judged agree (match strength remains a classification judgement) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikidata/) | [`Q241015`](https://www.wikidata.org/wiki/Q241015) | exact match | (provisional) | Wikidata item 'Jacobi symbol' (generalization of the Legendre symbol), enwiki sitelink en:Jacobi_symbol, fetched from Special:EntityData rev 2542395280 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: same concept |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikipedia/) | [`en:Jacobi_symbol`](https://en.wikipedia.org/wiki/Jacobi_symbol) | exact match | (provisional) | enwiki sitelink of Wikidata Q241015 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: same concept |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
