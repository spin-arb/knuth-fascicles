# Potent set of relations

> Knuth's term for a set of relations on D whose only polymorphisms are projections; its indicator problems give a universal gadget expressing every relation on D, so CSPs over it are NP-complete.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/potent-relation-set/

Concept `potent-relation-set`, type mathematical-object.

# Potent set of relations

Knuth's term for a set of relations on D whose only polymorphisms are projections; its indicator problems give a universal gadget expressing every relation on D, so CSPs over it are NP-complete.

- **Record**: `potent-relation-set` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/potent-relation-set.toml))
- **Type**: mathematical-object
- **Aliases**: potent relation, potency, universal gadget, essential arity, ternary shortcut

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/7.2.2.3/), p. 90 (draft pagination); observed): Gamma is potent for D if its only polymorphisms are the projections; then any m-ary relation with k tuples on D is expressible from m columns of I_k(Gamma), read off a k x m matrix listing its tuples.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz) p.90
- **definition** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/7.2.2.3/), p. 91 (draft pagination); observed): Essential arity ea(f): the number of arguments f depends on; f is full if ea(f) = k, and f has essential arity r iff it equals a full r-ary function of r of its arguments. Example: (x_1 + 2x_2 + ... + kx_k) mod d depends on x_j iff d does not divide j, so ea = k - floor(k/d); for k = 7, d = 3 it is 5.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz) p.91; recomputed in [`research/inventory/pf7a-tractable-csp/data/checks-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf7a-tractable-csp/data/checks-run.txt)

### Results

- **theorem** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/7.2.2.3/), p. 90 (draft pagination); observed): S = {001,010,100} is potent for {0,1} (exercise 400), so every Boolean CSP, in particular 3SAT through four clause gadgets, rewrites to CSPs over S alone with constant-factor growth: CSP(S) is NP-complete, matching the NP-completeness of one-in-three SAT (exercise 7.2.2.2-517).
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz) p.90; I_k({S}) has exactly k solutions for k <= 4 in [`research/inventory/pf7a-tractable-csp/data/checks-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf7a-tractable-csp/data/checks-run.txt)
- **theorem** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/7.2.2.3/), p. 91 (draft pagination); observed): x != y on d values is not potent but yields NP-complete CSPs (3-colouring for d = 3); it has k d! k-ary polymorphisms (exercise 401), and adding all constant unary relations makes the set potent when d \> 2.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz) p.91; k <= 3, d = 3 recomputed in [`research/inventory/pf7a-tractable-csp/data/checks-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf7a-tractable-csp/data/checks-run.txt); the count is restricted to d > 2 in Volume 4 Fascicle 7 (err4f7.textxt:58)

### Examples

- **example** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/7.2.2.3/), p. 90 (draft pagination); observed): The ternary shortcut {01,12,20,02} is the simplest potent relation for {0,1,2} (exercise 412); I_3 has only three solutions, and columns \[122\]\[012\]\[012\]\[102\]\[010\] express the relation {10010,21101,22220} with 23 auxiliaries.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz) p.90; recomputed in [`research/inventory/pf7a-tractable-csp/data/checks-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf7a-tractable-csp/data/checks-run.txt)

## Where it is treated

| How | Section |
|---|---|
| defined | pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/7.2.2.3/) |
| defined | v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f7/7.2.2.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Indicator problem I_k(Gamma)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/csp-indicator-problem/) | (observed) | pf7a p.90 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz)) |
| → requires | [Theorem 7.2.2.3F (one indicator problem decides potency)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/theorem-7-2-2-3f/) | (observed) | pf7a p.91 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz)) |
| → reduces-to | [Satisfiability (SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/satisfiability-problem/) | (provisional) | judgement on pf7a p.90: 3SAT reduces to CSP(S) through gadgets; the relation records the reduction's direction loosely |
| → applied-to | [Graph coloring](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/graph-coloring/) | (observed) | pf7a p.91: 3-colouring via a gadget for x != y ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz)) |
| ← generalised by | [Theorem 7.2.2.3D (the CSP dichotomy theorem)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/theorem-7-2-2-3d/) | (provisional) | judgement: potency (no non-projection polymorphism, p.90) is an extreme case of having no LWNU polymorphism |
| ← approached by | [Theorem 7.2.2.3F (one indicator problem decides potency)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/theorem-7-2-2-3f/) | (observed) | pf7a p.91 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-2-2-3-7-2-1-7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/) | `research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/` | 4 observation | 6 |
| [pf7a-tractable-csp](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/inventory/pf7a-tractable-csp/) | `research/inventory/pf7a-tractable-csp/` | 4 observation, 1 operation, 1 counterexample | 4 |
| [printed-pf7a-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/inventory/printed-pf7a-concept-locators/) | `research/inventory/printed-pf7a-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/msc2020/) | [`68Q17`](https://zbmath.org/classification/?q=cc%3A68Q17) Computational difficulty of problems (lower bounds, completeness, difficulty of approximation, etc.) | broader external class | (observed) | code and label 'Computational difficulty of problems (lower bounds, completeness, difficulty of approximation, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…) pp.90-91: NP-completeness of CSPs over relation sets with only projection polymorphisms; match strength is a classification judgement; second reading 2026-12-08, [`research/crosswalk/pf7a-tractable-csp-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-tractable-csp-facets-second-reader:) code and label 'Computational difficulty of problems (lower bounds, completeness, difficulty of approximation, etc.)' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…, fetched afresh, digest checked) pp.90-91: a set of relations whose only polymorphisms are projections gives a universal gadget, so 'the family of all CSPs based on S is NP-complete' (p.90; also p.91 for the ternary shortcut); match judged agree (match strength remains a classification judgement) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/msc2020/) | [`08A70`](https://zbmath.org/classification/?q=cc%3A08A70) Applications of universal algebra in computer science | related | (observed) | code and label 'Applications of universal algebra in computer science' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…) p.90: universal-algebraic criterion for hardness; match strength is a classification judgement; second reading 2026-12-08, [`research/crosswalk/pf7a-tractable-csp-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-tractable-csp-facets-second-reader:) code and label 'Applications of universal algebra in computer science' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…, fetched afresh, digest checked) p.90: defined through polymorphisms and indicator problems: a universal-algebraic criterion for hardness; match judged agree (match strength remains a classification judgement) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/wikidata/) | [`Q875276`](https://www.wikidata.org/wiki/Q875276) | related | (provisional) | Wikidata item 'boolean satisfiability problem' (problem of determining if a Boolean formula could be made true), enwiki sitelink en:Boolean_satisfiability_problem, fetched from Special:EntityData rev 2572851062 2026-12-08T12:02:37Z ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); match strength is a classification judgement: CSPs over a potent set are NP-complete through 3SAT gadgets |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/wikipedia/) | [`en:Boolean_satisfiability_problem`](https://en.wikipedia.org/wiki/Boolean_satisfiability_problem) | related | (provisional) | enwiki sitelink of Wikidata Q875276 ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); same match as the item: CSPs over a potent set are NP-complete through 3SAT gadgets |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
