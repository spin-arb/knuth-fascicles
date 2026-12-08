# Path consistency

> For binary CSPs, the condition (and the filtering that enforces it) that every allowed pair of values of two variables extends to every third variable; stronger and costlier than domain consistency because it removes pairs from relations, including relations between unconstrained pairs.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/path-consistency/

Concept `path-consistency`, type technique.

# Path consistency

For binary CSPs, the condition (and the filtering that enforces it) that every allowed pair of values of two variables extends to every third variable; stronger and costlier than domain consistency because it removes pairs from relations, including relations between unconstrained pairs.

- **Record**: `path-consistency` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/path-consistency.toml))
- **Type**: technique
- **Aliases**: path consistent CSP, Montanari's path consistency

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf7a/7.2.2.3/), p. 84 (draft pagination); observed): With binary relations R_uv, R_uw, R_vw, a pair ab in R_uv is kept only if some c has ac in R_uw and bc in R_vw; otherwise u = a, v = b would wipe out w, so ab is removed, possibly triggering further removals. A CSP is path consistent when no such removal applies to any triple.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc7a-ps-gz) p.84

### Cost and measurements

- **cost** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf7a/7.2.2.3/), p. 84 (draft pagination); observed): An Algorithm-D-like process makes any binary CSP path consistent in polynomial time but can be slow: it deletes pairs from relations rather than values from domains and must consider all n^2 relations, including complete relations between variables the given problem does not constrain directly.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc7a-ps-gz) p.84

### History

- **history** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf7a/7.2.2.3/), p. 107 (draft pagination); observed): Montanari's 1974 refinement R_ij \<- R_ij ∩ R_ik R_kk R_kj (Boolean matrix products), iterated to a fixed point, achieves a form of path consistency; it was modelled on Floyd's all-shortest-paths algorithm (exercise 479).
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc7a-ps-gz) p.107

## Where it is treated

| How | Section |
|---|---|
| defined | pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf7a/7.2.2.3/) |
| defined | v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f7/7.2.2.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → generalises | [Definition V (viable and weakly viable bindings; forward and domain consistency)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/definition-7-2-2-3v/) | (provisional) | judgement: pf7a p.84 calls path consistency a stronger condition than domain consistency (Definition V, p.51) |
| → applied-to | [Connected row convex (CRC) constraint](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/connected-row-convex-constraint/) | (observed) | pf7a pp.84-85 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc7a-ps-gz)) |
| → attributed-to | `person:ugo-montanari` (no concept record yet) | (observed) | pf7a p.107 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc7a-ps-gz)) |
| ← required by | [Connected row convex (CRC) constraint](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/connected-row-convex-constraint/) | (observed) | pf7a pp.84-85 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc7a-ps-gz)) |
| ← required by | [Lemma 7.2.2.3R (row convex path consistent binary CSPs extend greedily)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/lemma-7-2-2-3r/) | (observed) | pf7a p.84 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc7a-ps-gz)) |
| ← required by | [Theorem 7.2.2.3R (path consistency makes CRC CSPs backtrack-free)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-2-2-3r/) | (observed) | pf7a p.85 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc7a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-2-2-3-7-2-1-7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/) | `research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/` | 4 observation | 6 |
| [printed-pf7a-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/printed-pf7a-concept-locators/) | `research/inventory/printed-pf7a-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`68T20`](https://zbmath.org/classification/?q=cc%3A68T20) Problem solving in the context of artificial intelligence (heuristics, search strategies, etc.) | broader external class | (observed) | code and label 'Problem solving in the context of artificial intelligence (heuristics, search strategies, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…) p.84: a consistency technique for pruning CSP search; match strength is a classification judgement; second reading 2026-12-08, [`research/crosswalk/pf7a-tractable-csp-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-tractable-csp-facets-second-reader:) code and label 'Problem solving in the context of artificial intelligence (heuristics, search strategies, etc.)' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…, fetched afresh, digest checked) p.84: a consistency condition and filtering procedure ('analogous to Algorithm D') for binary CSPs, stronger than domain consistency; match judged agree (match strength remains a classification judgement) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/acm-ccs-2012/) | `10003752.10003790.10003795` | broader external class | (observed) | concept 'Theory of computation → Logic → Constraint and logic programming': ACM CCS 2012 concept id and label as already used and verified in the pinned SKOS file by earlier records (e.g. [`inventory/concepts/definition-7-2-2-3v.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/definition-7-2-2-3v.toml)); not re-read here; basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc7a-ps-gz)) p.84: constraint propagation; match strength is a classification judgement; second reading 2026-12-08, [`research/crosswalk/pf7a-tractable-csp-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-tractable-csp-facets-second-reader:) concept 'Theory of computation → Logic → Constraint and logic programming' re-read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, fetched afresh, digest checked); read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…, fetched afresh, digest checked) p.84: constraint propagation on binary relations between every pair of variables; match judged agree (match strength remains a classification judgement) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikidata/) | [`Q3407510`](https://www.wikidata.org/wiki/Q3407510) | related | (provisional) | Wikidata item 'local consistency' (no English description), enwiki sitelink en:Local_consistency, fetched from Special:EntityData rev 2577669908 2026-12-08T12:02:37Z ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); match strength is a classification judgement: enwiki 'Path consistency' redirects to the item's article, which treats it as one local consistency; the redirect is not used as an exact match |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikipedia/) | [`en:Local_consistency`](https://en.wikipedia.org/wiki/Local_consistency) | related | (provisional) | enwiki sitelink of Wikidata Q3407510 ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); same match as the item: enwiki 'Path consistency' redirects to the item's article, which treats it as one local consistency; the redirect is not used as an exact match |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
