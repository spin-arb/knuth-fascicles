# Christmas tree pattern

> An arrangement of all 2^n bit strings into binom(n,floor(n/2)) centred rows (saturated chains) and n+1 columns (by weight), built by a two-rows-from-one growth rule; it proves Sperner's theorem, underlies Hansel's monotone-function learner, and is described exactly by free parentheses.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/concepts/christmas-tree-pattern/

Concept `christmas-tree-pattern`, type mathematical-object.

# Christmas tree pattern

An arrangement of all 2^n bit strings into binom(n,floor(n/2)) centred rows (saturated chains) and n+1 columns (by weight), built by a two-rows-from-one growth rule; it proves Sperner's theorem, underlies Hansel's monotone-function learner, and is described exactly by free parentheses.

- **Record**: `christmas-tree-pattern` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/christmas-tree-pattern.toml))
- **Type**: mathematical-object
- **Aliases**: symmetric chain decomposition of the Boolean lattice (de Bruijn, van Ebbenhorst Tengbergen, Kruyswijk)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### How it works

- **construction** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/works/pf4a/7.2.1.6/), p. 17 (draft pagination); observed): Order 1 is the single row 0 1. Each row s1 s2 ... ss of order n yields two rows of order n+1: s2 0 ... ss 0 (omitted when s = 1) and s1 0, s1 1, s2 1, ..., ss 1.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/sources/#src-fasc4a-ps-gz) p.17; eqs. (35)-(36); R: n <= 10

### Results

- **theorem** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/works/pf4a/7.2.1.6/), p. 17 (draft pagination); observed): Every n-bit string occurs once; strings of weight k share column k; consecutive strings in a row differ by turning one 0 into 1 (each row is a saturated chain). Hence there are M_n = binom(n,floor(n/2)) rows, and exactly binom(n,k) - binom(n,k-1) = C_k(n-k) rows of length n+1-2k for 0 \<= k \<= n/2 (order 8: 1, 7, 20, 28, 14 rows of lengths 9, 7, 5, 3, 1).
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/sources/#src-fasc4a-ps-gz) p.17; properties (i)-(iii) p.17; p.19; R
- **theorem** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/works/pf4a/7.2.1.6/), p. 19 (draft pagination); observed): Parenthesis description (Greene-Kleitman 1976): read 1 as '(' and 0 as ')'; any string factors uniquely as alpha0 ) ... alpha_{p-1} ) alpha_p ( alpha_{p+1} ... ( alpha_q with nested alpha's; its row is the chain obtained by turning the q free parentheses from all ')' to all '(' one at a time.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/sources/#src-fasc4a-ps-gz) p.19; eqs. (37)-(39)
- **theorem** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/works/pf4a/7.2.1.6/), p. 19 (draft pagination); observed): The rightmost elements of the rows are in lexicographic order (bottom to top in Table 4) and are exactly the strings with a1 + ... + ak \>= k/2 for all k (exercise 77, whose Algorithm X generates them like Algorithm P); for n = 8 the fourteen rows of length 1 correspond to the fourteen nested strings of Table 1.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/sources/#src-fasc4a-ps-gz) p.19; exercise 77 p.39; answer 77
- **theorem** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/works/pf4a/) [§7.2.1.6, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/works/pf4a/7.2.1.6/exercises/), p. 40 (draft pagination); observed): Further uses in the exercises: strings are concordant under 010 \<-\> 100 and 101 \<-\> 110 iff they share a column and lie in rows of equal length (exercise 80); Kleitman's bound that at most M_n 0-1 combinations Ax of unit-length columns lie within 1/2 of any b (exercise 84); Golle's bound of M_n 0-1 vectors in a subspace avoiding the unit vectors (exercise 85).
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/sources/#src-fasc4a-ps-gz) p.40; exercises 80, 84, 85 p.40

### Cost and measurements

- **data** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/works/pf4a/7.2.1.6/), p. 18 (draft pagination); observed): Table 4 prints the pattern of order 8 (70 rows).
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/sources/#src-fasc4a-ps-gz) p.18; Table 4

### History

- **history** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/works/pf4a/7.2.1.6/), p. 17 (draft pagination); observed): de Bruijn, van Ebbenhorst Tengbergen and Kruyswijk, Nieuw Archief voor Wiskunde (2) 23 (1951); the name is from Knuth's ninth Christmas Tree Lecture, December 2002.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/sources/#src-fasc4a-ps-gz) p.17

## Where it is treated

| How | Section |
|---|---|
| defined | pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/works/pf4a/7.2.1.6/) |
| defined | v4f4 [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/works/v4f4/7.2.1.6/) |
| defined | v4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/works/v4a/7.2.1.6/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Strings of nested parentheses and their encodings](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/concepts/nested-parentheses/) | (observed) | pf4a p.19 eqs. (37)-(39) ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/sources/#src-fasc4a-ps-gz)) |
| → counts | [Ballot numbers C_pq (Catalan triangle)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/concepts/ballot-number/) | (observed) | pf4a p.19: row-length counts are C_k(n-k) ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/sources/#src-fasc4a-ps-gz)) |
| ← required by | [Algorithm 7.2.1.6H (Learning a monotone Boolean function)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/concepts/algorithm-7-2-1-6h/) | (observed) | pf4a p.20 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/sources/#src-fasc4a-ps-gz)) |
| ← solved by | [Algorithm 7.2.1.6X (Christmas tree row ends, answer 77)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/concepts/algorithm-7-2-1-6x/) | (observed) | pf4a exercise 77 p.40 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/sources/#src-fasc4a-ps-gz)) |
| ← required by | [Monotone Boolean functions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/concepts/monotone-boolean-function/) | (observed) | pf4a p.20 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/sources/#src-fasc4a-ps-gz)) |
| ← required by | [Sperner's theorem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/concepts/sperners-theorem/) | (observed) | pf4a p.19 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/sources/#src-fasc4a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all4a-pre.ps.gz:205`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/errata/#all4a-pre-ps-gz-205) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/works/v4a/) | p. 461, new paragraph before `Oriented trees and forests' | new-text | A new paragraph cites P. Gregor, O. Micka and T. Mutze (arXiv 2019) for a reordering of the Christmas tree pattern that reads as a Gray code for binary n-tuples. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf4a-facets-confirm: second reading of the pf4a (7.2.1.6) facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/research/crosswalk/pf4a-facets-confirm/) | `research/crosswalk/pf4a-facets-confirm/` | 3 observation, 1 obstruction | 1 |
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [wikidata-7-2-1-generation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/research/crosswalk/wikidata-7-2-1-generation/) | `research/crosswalk/wikidata-7-2-1-generation/` | 3 observation | 4 |
| [printed-v4f4-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/research/inventory/printed-v4f4-concept-locators/) | `research/inventory/printed-v4f4-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/classifications/msc2020/) | [`06A07`](https://zbmath.org/classification/?q=cc%3A06A07) Combinatorics of partially ordered sets | broader external class | (observed) | code and label 'Combinatorics of partially ordered sets' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: code and label re-read in the pinned file (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/classifications/msc2020/) | [`05D05`](https://zbmath.org/classification/?q=cc%3A05D05) Extremal set theory | related | (observed) | code and label 'Extremal set theory' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: code and label re-read in the pinned file (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/classifications/acm-ccs-2012/) | `10002950.10003624.10003625.10003628` | related | (observed) | concept 'Mathematics of computing → Discrete mathematics → Combinatorics → Combinatorial algorithms' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: concept id and prefLabel path re-read in the pinned file (ACM CCS 2012 SKOS sha256 49f791172553…, fetched afresh, digest checked) and the match judged agree-with-note ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/classifications/oeis/) | [`A001405`](https://oeis.org/A001405) | related | (observed) | entry name 'a(n) = binomial(n, floor(n/2)).' read at oeis.org (JSON, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: entry and name re-read in the pinned file (oeis.org entry JSON, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/classifications/wikidata/) | [`Q2226786`](https://www.wikidata.org/wiki/Q2226786) | related | (observed) | Wikidata item 'Sperner's theorem' (theorem on the largest antichain of sets), enwiki sitelink en:Sperner's_theorem, fetched from the Wikidata Query Service 2026-12-07T21:21:15Z ([`research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json)); match strength is a classification judgement: the record's summary: the pattern proves Sperner's theorem; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item 'Sperner's theorem' (theorem on the largest antichain of sets), enwiki sitelink Sperner's theorem, not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/classifications/wikipedia/) | [`en:Sperner's_theorem`](https://en.wikipedia.org/wiki/Sperner's_theorem) | related | (observed) | enwiki sitelink of Wikidata Q2226786 ([`research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json)); same match as the item: the record's summary: the pattern proves Sperner's theorem; match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page 'Sperner's theorem' is an article, not a redirect, with wikibase_item=Q2226786 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-1.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-1.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
