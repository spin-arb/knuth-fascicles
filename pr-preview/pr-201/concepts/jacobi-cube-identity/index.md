# Jacobi's identity for prod (1 - z^k)^3

> prod_{k>=1} (1 - z^k)^3 = 1 - 3z + 5z^3 - 7z^6 + 9z^10 - ... = sum_n (-1)^n (2n+1) z^(n(n+1)/2), another formula of Jacobi's, derived from the triple product identity.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/concepts/jacobi-cube-identity/

Concept `jacobi-cube-identity`, type theorem.

# Jacobi's identity for prod (1 - z^k)^3

prod_{k>=1} (1 - z^k)^3 = 1 - 3z + 5z^3 - 7z^6 + 9z^10 - ... = sum_n (-1)^n (2n+1) z^(n(n+1)/2), another formula of Jacobi's, derived from the triple product identity.

- **Record**: `jacobi-cube-identity` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/jacobi-cube-identity.toml))
- **Type**: theorem
- **Aliases**: Jacobi's cube identity

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **formula** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf3b/) [§7.2.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf3b/7.2.1.4/), p. 20 (draft pagination); observed): Exercise 23: prod (1 - z^k)^3 = sum_{n\>=0} (-1)^n (2n+1) z^(n(n+1)/2).
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc3b-ps-gz) p.20
- **proof** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf3b/) [§7.2.1.4, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf3b/7.2.1.4/exercises/), p. 54 (draft pagination); observed): Answer 23: set u = w, v = z/w in (19), divide by 1 - w, and let w tend to 1 (legitimate for |z| \< 1 and w near 1).
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc3b-ps-gz) p.54

## Where it is treated

| How | Section |
|---|---|
| occurs | pf3b [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf3b/7.2.1.4/) |
| occurs | v4f3 [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/v4f3/7.2.1.4/) |
| occurs | v4a [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/v4a/7.2.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Jacobi's triple product identity](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/concepts/jacobi-triple-product/) | (observed) | pf3b:7.2.1.4 p.20 ([fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc3b-ps-gz)): derived from (19) |
| ← required by | [Ramanujan's congruences for p(n)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/concepts/ramanujan-congruences/) | (observed) | pf3b:7.2.1.4 p.55 ([fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc3b-ps-gz)): used in part (a) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Exercises

Exercises that the inventory's exercise-semantics records link to this concept, with what each asks. Problems and results are summarised on the exercise pages, in the inventory's own words.

| Exercise | Link | Task | Standing |
|---|---|---|---|
| pf3b [§7.2.1.4 exercise 23](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf3b/7.2.1.4/exercises/#ex-23-about) | establishes | prove | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-mcr-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/research/inventory/printed-mcr-concept-locators/) | `research/inventory/printed-mcr-concept-locators/` | 5  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/classifications/msc2020/) | [`11P84`](https://zbmath.org/classification/?q=cc%3A11P84) Partition identities; identities of Rogers-Ramanujan type | broader external class | (observed) | code and label 'Partition identities; identities of Rogers-Ramanujan type' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: a partition identity; second reading 2026-12-08, [`research/crosswalk/mcr-msc-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mcr-msc-second-reader:) code and label 'Partition identities; identities of Rogers-Ramanujan type' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc3b-ps-gz) p.20 (sha256 27406c17…, fetched afresh, digest checked): exercise 23 derives the identity from the triple product identity; match judged agree (match strength remains a classification judgement) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/classifications/msc2020/) | [`11F20`](https://zbmath.org/classification/?q=cc%3A11F20) Dedekind eta function, Dedekind sums | related | (observed) | code and label 'Dedekind eta function, Dedekind sums' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: the product is the cube of the Dedekind eta function up to a power of z; second reading 2026-12-08, [`research/crosswalk/mcr-msc-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mcr-msc-second-reader:) code and label 'Dedekind eta function, Dedekind sums' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc3b-ps-gz) p.8 (sha256 27406c17…, fetched afresh, digest checked), [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc3b-ps-gz) p.20 (sha256 27406c17…, fetched afresh, digest checked): p.8 records Dedekind's eta(tau) as z^(1/24)/P(z), i.e. z^(1/24) times prod (1 - z^k); exercise 23's product is the cube of that product; match judged agree (match strength remains a classification judgement) |
