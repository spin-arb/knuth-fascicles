# Mellin transform

> The integral transform f*(s) = integral_0^infinity f(t) t^(s-1) dt, which turns harmonic sums into products and, by residues, gives asymptotic expansions (Section 5.2.2); Knuth applies it to ln P(e^-t).

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/concepts/mellin-transform/

Concept `mellin-transform`, type technique.

# Mellin transform

The integral transform f*(s) = integral_0^infinity f(t) t^(s-1) dt, which turns harmonic sums into products and, by residues, gives asymptotic expansions (Section 5.2.2); Knuth applies it to ln P(e^-t).

- **Record**: `mellin-transform` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/mellin-transform.toml))
- **Type**: technique

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### How it works

- **method** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf3b/) [§7.2.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf3b/7.2.1.4/), p. 20 (draft pagination); observed): Exercise 25(b): estimate ln P(e^-t) by Mellin transforms, with the dilogarithm as hint.
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc3b-ps-gz) p.20
- **method** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf3b/) [§7.2.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf3b/7.2.1.4/), p. 6 (draft pagination); observed): Named with Euler's summation formula as the route to sharper estimates (Section 5.2.2).
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc3b-ps-gz) p.6

## Where it is treated

| How | Section |
|---|---|
| occurs | pf3b [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf3b/7.2.1.4/) |
| occurs | v4f3 [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/v4f3/7.2.1.4/) |
| occurs | v4a [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/v4a/7.2.1.4/) |

## Neighbourhood

## Exercises

Exercises that the inventory's exercise-semantics records link to this concept, with what each asks. Problems and results are summarised on the exercise pages, in the inventory's own words.

| Exercise | Link | Task | Standing |
|---|---|---|---|
| pf3b [§7.2.1.4 exercise 25](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf3b/7.2.1.4/exercises/#ex-25-about) | uses | estimate | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-mcr-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/research/inventory/printed-mcr-concept-locators/) | `research/inventory/printed-mcr-concept-locators/` | 5  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/classifications/msc2020/) | [`44A15`](https://zbmath.org/classification/?q=cc%3A44A15) Special integral transforms (Legendre, Hilbert, etc.) | broader external class | (observed) | code and label 'Special integral transforms (Legendre, Hilbert, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: special integral transforms; second reading 2026-12-08, [`research/crosswalk/mcr-msc-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mcr-msc-second-reader:) code and label 'Special integral transforms (Legendre, Hilbert, etc.)' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc3b-ps-gz) p.6 (sha256 27406c17…, fetched afresh, digest checked), [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc3b-ps-gz) p.20 (sha256 27406c17…, fetched afresh, digest checked): Mellin transforms (Section 5.2.2) estimate ln P(e^-t), an integral transform; match judged agree (match strength remains a classification judgement) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/classifications/msc2020/) | [`41A60`](https://zbmath.org/classification/?q=cc%3A41A60) Asymptotic approximations, asymptotic expansions (steepest descent, etc.) | related | (observed) | code and label 'Asymptotic approximations, asymptotic expansions (steepest descent, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: used for asymptotic expansions; second reading 2026-12-08, [`research/crosswalk/mcr-msc-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mcr-msc-second-reader:) code and label 'Asymptotic approximations, asymptotic expansions (steepest descent, etc.)' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc3b-ps-gz) p.6 (sha256 27406c17…, fetched afresh, digest checked), [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc3b-ps-gz) p.20 (sha256 27406c17…, fetched afresh, digest checked): used for asymptotic estimates of ln P(e^-t); match judged agree (match strength remains a classification judgement) |
