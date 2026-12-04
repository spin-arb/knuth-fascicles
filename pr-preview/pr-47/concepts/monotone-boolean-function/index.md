# Monotone Boolean functions

> Boolean functions nondecreasing in every variable; along each Christmas-tree row such a function is a step function, so it is determined by one threshold per row, which Hansel's algorithm finds with at most two evaluations per row and which bounds their number by 3^{M_n}.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-47/concepts/monotone-boolean-function/

Concept `monotone-boolean-function`, type mathematical-object.

# Monotone Boolean functions

Boolean functions nondecreasing in every variable; along each Christmas-tree row such a function is a step function, so it is determined by one threshold per row, which Hansel's algorithm finds with at most two evaluations per row and which bounds their number by 3^{M_n}.

- **Record**: `monotone-boolean-function` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/monotone-boolean-function.toml))
- **Type**: mathematical-object
- **Aliases**: nondecreasing Boolean functions

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-47/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-47/works/pf4a/7.2.1.6/), p. 20 (draft pagination); observed): On any chain sigma1 \<= ... \<= sigma_s of the Christmas tree pattern, 0 \<= f(sigma1) \<= ... \<= f(sigma_s) \<= 1, so each row m has a threshold t(m) with f(sigma) = 1 iff nu(sigma) \>= t(r(sigma)), r(sigma) the row of sigma.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-47/sources/#src-fasc4a-ps-gz) p.20; eqs. (40), (43)
- **theorem** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-47/works/pf4a/) [§7.2.1.6, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-47/works/pf4a/7.2.1.6/exercises/), p. 40 (draft pagination); observed): Exercise 83 (G. Hansel): there are at most 3^{M_n} monotone Boolean functions of n variables, since step H4 has at most three outcomes per row (two for rows of size 1); the exact counts are the Dedekind numbers (answer 83 cites exercise 5.3.4-31).
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-47/sources/#src-fasc4a-ps-gz) p.40; exercise 83 p.40; answer 83

### Limitations

- **limitation** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-47/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-47/works/pf4a/7.2.1.6/), p. 21 (draft pagination); observed): Learning lower bound: for the majority-type threshold f(sigma) = \[nu(sigma) \> n/2\] any algorithm must evaluate f in column floor(n/2) of every row and column floor(n/2)+1 of every row longer than 1 (V. K. Korobkov 1965), which makes Algorithm H worst-case optimal.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-47/sources/#src-fasc4a-ps-gz) p.21; eq. (45)

## Where it is treated

| How | Section |
|---|---|
| defined | pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-47/works/pf4a/7.2.1.6/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Christmas tree pattern](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-47/concepts/christmas-tree-pattern/) | (observed) | pf4a p.20 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-47/sources/#src-fasc4a-ps-gz)) |
| → requires | [Sideways addition nu x (population count)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-47/concepts/sideways-addition/) | (observed) | pf4a p.20 eq. (43): nu(sigma) ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-47/sources/#src-fasc4a-ps-gz)) |
| ← solved by | [Algorithm 7.2.1.6H (Learning a monotone Boolean function)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-47/concepts/algorithm-7-2-1-6h/) | (observed) | pf4a p.20 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-47/sources/#src-fasc4a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-47/classifications/msc2020/) | [`06E30`](https://zbmath.org/classification/?q=cc%3A06E30) | broader external class | (provisional) | code and label 'Boolean functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-47/classifications/msc2020/) | [`68Q32`](https://zbmath.org/classification/?q=cc%3A68Q32) | related | (provisional) | code and label 'Computational learning theory' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-47/classifications/acm-ccs-2012/) | `10003752.10010070.10010071.10010073` | related | (provisional) | concept 'Theory of computation → Theory and algorithms for application domains → Machine learning theory → Boolean function learning' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-47/classifications/oeis/) | [`A000372`](https://oeis.org/A000372) | related | (provisional) | entry name 'Dedekind numbers or Dedekind's problem: number of monotone Boolean functions of n variables, number of antichains of sub' read at oeis.org (JSON, 2026-12-04); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-47/classifications/wikidata/) | [`Q5249753`](https://www.wikidata.org/wiki/Q5249753) | related | (provisional) | Wikidata item for the English Wikipedia article 'Dedekind number' (Wikidata Query Service, [`research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json)); match strength is a classification judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-47/classifications/wikipedia/) | `en:Dedekind number` | related | (provisional) | article title confirmed as a sitelink of Q5249753 in [`research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json); match strength is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
