# Corollary 7.1.3L (binary logarithm needs Omega(log log n) steps)

> Computing floor(lg x) with n-bit broadword chains, n = d 2^d > 2, needs more than lg d steps that are not shifts.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/concepts/corollary-7-1-3l/

Concept `corollary-7-1-3l`, type theorem.

# Corollary 7.1.3L (binary logarithm needs Omega(log log n) steps)

Computing floor(lg x) with n-bit broadword chains, n = d 2^d > 2, needs more than lg d steps that are not shifts.

- **Record**: `corollary-7-1-3l` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/corollary-7-1-3l.toml))
- **Type**: theorem
- **Aliases**: Corollary L (7.1.3)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/works/pf1a/7.1.3/), p. 25 (draft pagination); observed): Statement (pf1a p.25): if n = d 2^d \> 2, every n-bit broadword chain that computes lambda x for 0 \< x \< 2^n has more than lg d steps that are not shifts; the proof of Theorem R carries over. Brodal's Algorithm B (O(log log n) steps) shows the order is right.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/sources/#src-fasc1a-ps-gz) p.25

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/works/pf1a/7.1.3/) |
| defines (unit record) | v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/works/v4f1/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Theorem 7.1.3R (ruler function needs Omega(log log n) steps)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/concepts/theorem-7-1-3r/) | (observed) | pf1a p.25 (same proof) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/sources/#src-fasc1a-ps-gz)) |
| → analyses | [Binary logarithm lambda x = floor(lg x)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/concepts/binary-logarithm-function/) | (observed) | pf1a p.25 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-1-boolean](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/research/crosswalk/wikidata-oeis-7-1-boolean/) | `research/crosswalk/wikidata-oeis-7-1-boolean/` | 4 observation | 10 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/classifications/msc2020/) | [`68Q17`](https://zbmath.org/classification/?q=cc%3A68Q17) Computational difficulty of problems (lower bounds, completeness, difficulty of approximation, etc.) | related | (observed) | code and label 'Computational difficulty of problems (lower bounds, completeness, difficulty of approximation, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.25: Corollary L: computing floor(lg x) needs Omega(log log n) non-shift broadword steps, a lower bound; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'Computational difficulty of problems (lower bounds, completeness, difficulty of approximation, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/classifications/wikidata/) | [`Q581168`](https://www.wikidata.org/wiki/Q581168) | related | (provisional) | Wikidata item 'binary logarithm' (mathematical function), enwiki sitelink en:Binary_logarithm, fetched from Special:EntityData rev 2519354821 2026-12-08T05:24:30Z ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); match strength is a classification judgement: a lower bound for computing floor(lg x), the binary logarithm |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/classifications/wikipedia/) | [`en:Binary_logarithm`](https://en.wikipedia.org/wiki/Binary_logarithm) | related | (provisional) | enwiki sitelink of Wikidata Q581168 ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); same match as the item: a lower bound for computing floor(lg x), the binary logarithm |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
