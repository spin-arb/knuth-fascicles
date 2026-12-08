# Domain filtering (constraint propagation)

> Repeatedly delete from a variable's domain the values that have no supporting tuple in some constraint, until nothing changes (domain consistency) or a domain empties (wipeout).

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/domain-filtering/

Concept `domain-filtering`, type technique.

# Domain filtering (constraint propagation)

Repeatedly delete from a variable's domain the values that have no supporting tuple in some constraint, until nothing changes (domain consistency) or a domain empties (wipeout).

- **Record**: `domain-filtering` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/domain-filtering.toml))
- **Type**: technique
- **Aliases**: constraint propagation, propagation, revise

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/7.2.2.3/), p. 52 (draft pagination); observed): revise(c, v): delete from D_v every value a for which constraint c has no tuple with v = a and all other variables in their current domains (eq. (90)); applying it to all (c, v) until no change yields domain consistency.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz) p.52

### How it works

- **method** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/7.2.2.3/), p. 53 (draft pagination); observed): Stronger filters: making the hidden variables mutually domain consistent (exercise 271); singleton domain consistency removes a from D_v when assigning v = a gives a subproblem that cannot be made DC (exercise 275); path consistency deletes a pair ab from a binary constraint R_uv when no value c has ac in R_uw and bc in R_vw, adding binary rather than unary constraints (exercise 276).
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz) p.53
- **construction** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/7.2.2.3/), p. 49 (draft pagination); observed): Each binary relation R(u,v) gives |D_u| + |D_v| definite (in fact dual) Horn clauses: if v takes none of the values compatible with a then u != a, and symmetrically (eq. (89)), omitting those with impossible premises; filtering is then exactly the Horn-core computation of Algorithm 7.1.1C, which is efficient.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz) p.49

### Examples

- **example** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/7.2.2.3/), p. 49 (draft pagination); observed): In the four-variable example (87) filtering alone determines the unique solution 1212; Knuth names this process domain filtering.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz) p.49
- **example** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/7.2.2.3/), p. 52 (draft pagination); observed): Line labelling of the histoscape (26 variables with four labels each, 6 binary and 13 ternary constraints): filtering fixes every interior line and leaves two labels on each boundary line (eq. (91)), essentially finding the four solutions without search; FC does badly here unless ternary constraints become binary through hidden variables (exercises 270, 273, 274).
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz) p.52

### History

- **history** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/7.2.2.3/), p. 48 (draft pagination); observed): Consistency was championed by A. K. Mackworth (Artificial Intelligence 8, 1977) and extended by many others.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz) p.48

## Where it is treated

| How | Section |
|---|---|
| defined | pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/7.2.2.3/) |
| defined | v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f7/7.2.2.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Constraint satisfaction problem (CSP)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/constraint-satisfaction-problem/) | (observed) | pf7a pp.49-53 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz)) |
| → requires | [Algorithm C (Core computation for definite Horn clauses)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/algorithm-7-1-1c/) | (observed) | pf7a p.49 (filtering is the Horn core computation) ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz)) |
| → requires | [Horn clauses and Horn functions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/horn-function/) | (provisional) | judgement: filtering is stated as Horn-clause propagation, pf7a p.49; second reading 2026-12-08, [`research/crosswalk/pf7a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-facets-second-reader), p.49: kept provisional: p.49 offers Horn clauses as 'one way to understand such propagations' (and they are dual Horn clauses), and identifies filtering with the Horn core computation of Algorithm 7.1.1C, already recorded as observed; an aid to understanding, not stated as a prerequisite |
| ← implemented by | [Algorithm D (Domain filtering)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/algorithm-7-2-2-3d/) | (observed) | pf7a pp.52-53 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-2-2-3-7-2-1-7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/) | `research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/` | 4 observation | 6 |
| [printed-pf7a-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/inventory/printed-pf7a-concept-locators/) | `research/inventory/printed-pf7a-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/msc2020/) | [`68T20`](https://zbmath.org/classification/?q=cc%3A68T20) Problem solving in the context of artificial intelligence (heuristics, search strategies, etc.) | broader external class | (observed) | code and label 'Problem solving in the context of artificial intelligence (heuristics, search strategies, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…) p.49: propagating constraints to prune domains before or during search; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf7a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-facets-second-reader)) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/acm-ccs-2012/) | `10003752.10003790.10003795` | broader external class | (observed) | concept 'Theory of computation → Logic → Constraint and logic programming' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…); basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…) pp.49, 52: constraint propagation, revise(c, v) over a constraint's scope; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf7a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-facets-second-reader)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/wikidata/) | [`Q3407510`](https://www.wikidata.org/wiki/Q3407510) | related | (provisional) | Wikidata item 'local consistency' (no English description), enwiki sitelink en:Local_consistency, fetched from Special:EntityData rev 2577669908 2026-12-08T12:02:37Z ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); match strength is a classification judgement: the record's alias; enwiki 'Constraint propagation' redirects to the item's article |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/wikipedia/) | [`en:Local_consistency`](https://en.wikipedia.org/wiki/Local_consistency) | related | (provisional) | enwiki sitelink of Wikidata Q3407510 ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); same match as the item: the record's alias; enwiki 'Constraint propagation' redirects to the item's article |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/wikidata/) | [`Q1128326`](https://www.wikidata.org/wiki/Q1128326) | related | (provisional) | Wikidata item 'constraint satisfaction problem' (mathematical problems defined as a set of objects whose state must satisfy a number of constraints or limitations), enwiki sitelink en:Constraint_satisfaction_problem, fetched from Special:EntityData rev 2552335332 2026-12-08T12:02:37Z ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); match strength is a classification judgement: a CSP technique |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/wikipedia/) | [`en:Constraint_satisfaction_problem`](https://en.wikipedia.org/wiki/Constraint_satisfaction_problem) | related | (provisional) | enwiki sitelink of Wikidata Q1128326 ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); same match as the item: a CSP technique |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
