# Polarity and Galois connection

> A binary relation between sets A and B induces order-reversing maps between their subsets (X to the elements related to all of X, and back); the closed subsets on the two sides correspond one to one, reversing inclusion. Applied to 'relation preserved by operation' it pairs relational clones with cl

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/galois-connection/

Concept `galois-connection`, type mathematical-object.

# Polarity and Galois connection

A binary relation between sets A and B induces order-reversing maps between their subsets (X to the elements related to all of X, and back); the closed subsets on the two sides correspond one to one, reversing inclusion. Applied to 'relation preserved by operation' it pairs relational clones with clones.

- **Record**: `galois-connection` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/galois-connection.toml))
- **Type**: mathematical-object
- **Aliases**: polarity, Galois correspondence, closure under a polarity, Pol-Inv Galois connection

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/7.2.2.3/), p. 92 (draft pagination); observed): For R between A and B: X up = {y in B : x R y for all x in X}, Y down = {x in A : x R y for all y in Y} (after Birkhoff's Lattice Theory, 1940, section 32). Then X is contained in X up-down, both maps reverse inclusion, X up = X up-down-up, and the closure X up-down is idempotent; closed subsets of A are exactly the sets Y down.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz) p.92; the ground set in the definition was corrected in Volume 4 Fascicle 7 (err4f7.textxt:59)

### How it works

- **construction** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/7.2.2.3/), p. 95 (draft pagination); observed): With 'relation x is preserved by operation y', the polarities are Pol(Gamma) and Inv(O); closed operation sets are exactly the clones and closed relation sets the relational clones, in inclusion-reversing one-to-one correspondence (exercise 429 for the clone direction).
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz) p.95

### Examples

- **example** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/7.2.2.3/), p. 92 (draft pagination); observed): With A = {0,1,2}, B = {0..4} and rows 01010, 10011, 10100, the closed subsets are {}, 0, 1, 2, 01, 12, 012 in A and {}, 0, 3, 02, 13, 034, 01234 in B, seven each; the closure of {0,2} is {0,1,2}.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz) p.92; recomputed in [`research/inventory/pf7a-tractable-csp/data/checks-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf7a-tractable-csp/data/checks-run.txt)
- **example** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/7.2.2.3/), p. 93 (draft pagination); observed): Suggested infinite instances: divisibility on the positive integers, commuting 2 x 2 integer matrices, and real numbers versus integer polynomials vanishing there (exercises 417-418).
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz) p.93

## Where it is treated

| How | Section |
|---|---|
| defined | pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/7.2.2.3/) |
| defined | v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f7/7.2.2.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Theorem 7.2.2.3P (closed sets of a polarity correspond)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/theorem-7-2-2-3p/) | (observed) | pf7a p.93 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz)) |
| → applied-to | [Clone of operations (and relational clone)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/clone-of-operations/) | (observed) | pf7a p.95 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz)) |
| → attributed-to | `person:oystein-ore` (no concept record yet) | (observed) | pf7a p.93: the name 'Galois connection', Trans. Amer. Math. Soc. 55 (1944) ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz)) |
| ← required by | [Clone of operations (and relational clone)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/clone-of-operations/) | (observed) | pf7a p.95 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz)) |
| ← approached by | [Theorem 7.2.2.3P (closed sets of a polarity correspond)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/theorem-7-2-2-3p/) | (observed) | pf7a p.93 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-2-2-3-7-2-1-7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/) | `research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/` | 4 observation | 6 |
| [pf7a-tractable-csp](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/research/inventory/pf7a-tractable-csp/) | `research/inventory/pf7a-tractable-csp/` | 4 observation, 1 operation, 1 counterexample | 4 |
| [printed-pf7a-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/research/inventory/printed-pf7a-concept-locators/) | `research/inventory/printed-pf7a-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/msc2020/) | [`06A15`](https://zbmath.org/classification/?q=cc%3A06A15) Galois correspondences, closure operators (in relation to ordered sets) | broader external class | (observed) | code and label 'Galois correspondences, closure operators (in relation to ordered sets)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…) pp.92-93: polarities, closures and the Galois correspondence of closed sets; match strength is a classification judgement; second reading 2026-12-08, [`research/crosswalk/pf7a-tractable-csp-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-tractable-csp-facets-second-reader:) code and label 'Galois correspondences, closure operators (in relation to ordered sets)' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…, fetched afresh, digest checked) pp.92-93: polarities between subsets of A and B induced by a relation, closures, and the order-reversing correspondence 'called a Galois connection' (p.93); the class also covers closure operators, so it is broader; match judged agree (match strength remains a classification judgement) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/msc2020/) | [`08A70`](https://zbmath.org/classification/?q=cc%3A08A70) Applications of universal algebra in computer science | related | (observed) | code and label 'Applications of universal algebra in computer science' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…) p.95: the Pol-Inv correspondence used for CSP complexity; match strength is a classification judgement; second reading 2026-12-08, [`research/crosswalk/pf7a-tractable-csp-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-tractable-csp-facets-second-reader:) code and label 'Applications of universal algebra in computer science' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…, fetched afresh, digest checked) p.95: the Pol-Inv polarity ('relation x is preserved by operation y') pairs closed sets of relations with clones in the CSP theory; match judged agree (match strength remains a classification judgement) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/wikidata/) | [`Q1491747`](https://www.wikidata.org/wiki/Q1491747) | close match | (provisional) | Wikidata item 'Galois connection' (pair of adjoint functors between two preordered sets seen as categories), enwiki sitelink en:Galois_connection, fetched from Special:EntityData rev 2542201129 2026-12-08T12:02:37Z ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); match strength is a classification judgement: the record's polarity is the antitone Galois connection induced by a relation; the item's article covers both monotone and antitone forms |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/wikipedia/) | [`en:Galois_connection`](https://en.wikipedia.org/wiki/Galois_connection) | close match | (provisional) | enwiki sitelink of Wikidata Q1491747 ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); same match as the item: the record's polarity is the antitone Galois connection induced by a relation; the item's article covers both monotone and antitone forms |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
