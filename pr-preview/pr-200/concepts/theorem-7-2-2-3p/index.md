# Theorem 7.2.2.3P (closed sets of a polarity correspond)

> For a relation between sets A and B, the polarity maps give an inclusion-reversing one-to-one correspondence between the closed subsets of A and those of B.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/theorem-7-2-2-3p/

Concept `theorem-7-2-2-3p`, type theorem.

# Theorem 7.2.2.3P (closed sets of a polarity correspond)

For a relation between sets A and B, the polarity maps give an inclusion-reversing one-to-one correspondence between the closed subsets of A and those of B.

- **Record**: `theorem-7-2-2-3p` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/theorem-7-2-2-3p.toml))
- **Type**: theorem
- **Aliases**: Theorem P (Section 7.2.2.3)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf7a/7.2.2.3/), p. 93 (draft pagination); observed): The closed subsets of A and of B are in one-to-one correspondence by X -\> X up and Y -\> Y down, which are mutually inverse on closed sets, and X_0 is contained in X_1 iff their images satisfy the reverse inclusion.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz) p.93

### Examples

- **example** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf7a/7.2.2.3/), p. 93 (draft pagination); observed): In the 3 x 5 example both sides have seven closed sets with mirror-image inclusion diagrams (173); the argument works for infinite A and B alike.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz) p.93; bijection recomputed in [`research/inventory/pf7a-tractable-csp/data/checks-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf7a-tractable-csp/data/checks-run.txt)

## Where it is treated

| How | Section |
|---|---|
| defined | `pf7a:7.2.2.3:thm-P` (no unit record yet) |
| defined | `v4f7:7.2.2.3:thm-P` (no unit record yet) |
| defines (unit record) | pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf7a/7.2.2.3/) |
| defines (unit record) | v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/v4f7/7.2.2.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Polarity and Galois connection](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/galois-connection/) | (observed) | pf7a p.93 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz)) |
| ← required by | [Polarity and Galois connection](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/galois-connection/) | (observed) | pf7a p.93 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-2-2-3-7-2-1-7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/) | `research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/` | 4 observation | 6 |
| [pf7a-tractable-csp](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/research/inventory/pf7a-tractable-csp/) | `research/inventory/pf7a-tractable-csp/` | 4 observation, 1 operation, 1 counterexample | 4 |
| [printed-pf7a-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/research/inventory/printed-pf7a-concept-locators/) | `research/inventory/printed-pf7a-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/msc2020/) | [`06A15`](https://zbmath.org/classification/?q=cc%3A06A15) Galois correspondences, closure operators (in relation to ordered sets) | broader external class | (observed) | code and label 'Galois correspondences, closure operators (in relation to ordered sets)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…) p.93: the correspondence theorem for Galois connections; match strength is a classification judgement; second reading 2026-12-08, [`research/crosswalk/pf7a-tractable-csp-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-tractable-csp-facets-second-reader:) code and label 'Galois correspondences, closure operators (in relation to ordered sets)' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…, fetched afresh, digest checked) p.93: one-to-one inclusion-reversing correspondence between closed subsets of A and of B, 'called a Galois connection'; match judged agree (match strength remains a classification judgement) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/wikidata/) | [`Q1491747`](https://www.wikidata.org/wiki/Q1491747) | related | (provisional) | Wikidata item 'Galois connection' (pair of adjoint functors between two preordered sets seen as categories), enwiki sitelink en:Galois_connection, fetched from Special:EntityData rev 2542201129 2026-12-08T12:02:37Z ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); match strength is a classification judgement: the theorem is the closed-set correspondence of a polarity (Galois connection) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/wikipedia/) | [`en:Galois_connection`](https://en.wikipedia.org/wiki/Galois_connection) | related | (provisional) | enwiki sitelink of Wikidata Q1491747 ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); same match as the item: the theorem is the closed-set correspondence of a polarity (Galois connection) |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
