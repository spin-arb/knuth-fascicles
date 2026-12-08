# Lemma 7.2.2.3R (row convex path consistent binary CSPs extend greedily)

> A binary CSP with nonempty domains and path consistent relations among all pairs of variables, each given by a row convex matrix with no all-zero row, has a solution found in O(n^2) steps by extending any locally consistent partial assignment one variable at a time.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/lemma-7-2-2-3r/

Concept `lemma-7-2-2-3r`, type theorem.

# Lemma 7.2.2.3R (row convex path consistent binary CSPs extend greedily)

A binary CSP with nonempty domains and path consistent relations among all pairs of variables, each given by a row convex matrix with no all-zero row, has a solution found in O(n^2) steps by extending any locally consistent partial assignment one variable at a time.

- **Record**: `lemma-7-2-2-3r` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/lemma-7-2-2-3r.toml))
- **Type**: theorem
- **Aliases**: Lemma R (Section 7.2.2.3)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf7a/7.2.2.3/), p. 84 (draft pagination); observed): Given n variables with domains of sizes d_1..d_n \>= 1 and path consistent relations R_ij for all i \< j, given by d_i x d_j matrices that are row convex and have no all-zero rows, a global solution exists and is found in O(n^2) steps.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc7a-ps-gz) p.84
- **proof** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf7a/7.2.2.3/), p. 84 (draft pagination); observed): Any locally consistent a_1..a_k extends: row convexity makes the values of v_(k+1) compatible with a_i an interval \[l_i, r_i\]; path consistency makes every two of these intervals intersect, so l_i \<= r_j for all i, j, and a_(k+1) = max l_i \<= min r_i works.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc7a-ps-gz) p.84

## Where it is treated

| How | Section |
|---|---|
| defined | `pf7a:7.2.2.3:lemma-R` (no unit record yet) |
| defined | `v4f7:7.2.2.3:lemma-R` (no unit record yet) |
| defines (unit record) | pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf7a/7.2.2.3/) |
| defines (unit record) | v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f7/7.2.2.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Path consistency](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/path-consistency/) | (observed) | pf7a p.84 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc7a-ps-gz)) |
| → requires | [Connected row convex (CRC) constraint](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/connected-row-convex-constraint/) | (observed) | pf7a p.84: row convex matrices ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc7a-ps-gz)) |
| ← required by | [Theorem 7.2.2.3R (path consistency makes CRC CSPs backtrack-free)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/theorem-7-2-2-3r/) | (observed) | pf7a p.85 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc7a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-2-2-3-7-2-1-7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/) | `research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/` | 4 observation | 6 |
| [printed-pf7a-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/inventory/printed-pf7a-concept-locators/) | `research/inventory/printed-pf7a-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/msc2020/) | [`68Q25`](https://zbmath.org/classification/?q=cc%3A68Q25) Analysis of algorithms and problem complexity | broader external class | (observed) | code and label 'Analysis of algorithms and problem complexity' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…) p.84: a polynomial-time solvability lemma for a CSP class; match strength is a classification judgement; second reading 2026-12-08, [`research/crosswalk/pf7a-tractable-csp-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-tractable-csp-facets-second-reader:) code and label 'Analysis of algorithms and problem complexity' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…, fetched afresh, digest checked) p.84: path consistent row convex binary CSPs have a global solution 'found in O(n^2) steps'; match judged agree (match strength remains a classification judgement) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikidata/) | [`Q3407510`](https://www.wikidata.org/wiki/Q3407510) | related | (provisional) | Wikidata item 'local consistency' (no English description), enwiki sitelink en:Local_consistency, fetched from Special:EntityData rev 2577669908 2026-12-08T12:02:37Z ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); match strength is a classification judgement: the lemma's hypothesis is path consistency, one of the item's local consistency conditions |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikipedia/) | [`en:Local_consistency`](https://en.wikipedia.org/wiki/Local_consistency) | related | (provisional) | enwiki sitelink of Wikidata Q3407510 ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); same match as the item: the lemma's hypothesis is path consistency, one of the item's local consistency conditions |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
