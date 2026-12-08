# Quasi-polynomial

> A function of n that agrees with one polynomial on each residue class modulo some period; the number of partitions of n into k parts is one, with leading term n^(k-1)/(k!(k-1)!). Knuth describes the property without using the name, which is our classification.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/concepts/quasi-polynomial/

Concept `quasi-polynomial`, type mathematical-object.

# Quasi-polynomial

A function of n that agrees with one polynomial on each residue class modulo some period; the number of partitions of n into k parts is one, with leading term n^(k-1)/(k!(k-1)!). Knuth describes the property without using the name, which is our classification.

- **Record**: `quasi-polynomial` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/quasi-polynomial.toml))
- **Type**: mathematical-object
- **Aliases**: periodic polynomial

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf3b/) [§7.2.1.4, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf3b/7.2.1.4/exercises/), p. 56 (draft pagination); observed): Answer 31: for 0 \<= r \< k! there is a polynomial f_{k,r}(n) = n^(k-1)/(k!(k-1)!) + O(n^(k-2)) with the count of partitions of n into k parts equal to f_{k, n mod k!}(n) (Hall); equivalently a sum of roots of unity times polynomials in n.
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc3b-ps-gz) p.56
- **formula** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf3b/) [§7.2.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf3b/7.2.1.4/), p. 20 (draft pagination); observed): Exercise 31 (De Morgan 1843): the counts for 2 and 3 parts are floor(n/2) and floor((n^2+6)/12).
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc3b-ps-gz) p.20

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
| pf3b [§7.2.1.4 exercise 31](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf3b/7.2.1.4/exercises/#ex-31-about) | uses | derive | (provisional) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-mcr-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/research/inventory/printed-mcr-concept-locators/) | `research/inventory/printed-mcr-concept-locators/` | 5  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/classifications/msc2020/) | [`05A15`](https://zbmath.org/classification/?q=cc%3A05A15) Exact enumeration problems, generating functions | broader external class | (observed) | code and label 'Exact enumeration problems, generating functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: the form of an enumeration formula; second reading 2026-12-08, [`research/crosswalk/mcr-msc-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mcr-msc-second-reader:) code and label 'Exact enumeration problems, generating functions' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc3b-ps-gz) p.56 (sha256 27406c17…, fetched afresh, digest checked): answer 31: the number of partitions of n into k parts is a polynomial f_{k,r}(n) depending on n mod k!, an exact enumeration formula; match judged agree (match strength remains a classification judgement) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/classifications/msc2020/) | [`11P81`](https://zbmath.org/classification/?q=cc%3A11P81) Elementary theory of partitions | related | (observed) | code and label 'Elementary theory of partitions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: partitions into a fixed number of parts; second reading 2026-12-08, [`research/crosswalk/mcr-msc-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mcr-msc-second-reader:) code and label 'Elementary theory of partitions' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc3b-ps-gz) p.20 (sha256 27406c17…, fetched afresh, digest checked), [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc3b-ps-gz) p.56 (sha256 27406c17…, fetched afresh, digest checked): exercise 31 and answer concern partitions into a fixed number of parts; match judged agree (match strength remains a classification judgement) |
