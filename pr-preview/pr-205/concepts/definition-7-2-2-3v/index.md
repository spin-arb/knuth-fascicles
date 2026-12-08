# Definition V (viable and weakly viable bindings; forward and domain consistency)

> Knuth's Definition V: a binding (v, a) is viable at a search node when every constraint on v has a tuple with v = a whose other values all lie in current domains, and weakly viable when this holds for the constraints in which v is the only active variable; forward consistency and domain consistency 

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/definition-7-2-2-3v/

Concept `definition-7-2-2-3v`, type mathematical-object.

# Definition V (viable and weakly viable bindings; forward and domain consistency)

Knuth's Definition V: a binding (v, a) is viable at a search node when every constraint on v has a tuple with v = a whose other values all lie in current domains, and weakly viable when this holds for the constraints in which v is the only active variable; forward consistency and domain consistency require every active binding to be weakly viable, respectively viable.

- **Record**: `definition-7-2-2-3v` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/definition-7-2-2-3v.toml))
- **Type**: mathematical-object
- **Aliases**: Definition 7.2.2.3V, viable binding, forward consistency, FC

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/7.2.2.3/), p. 50 (draft pagination); observed): Definition V: (v, a) is viable in subproblem alpha when every constraint involving v contains a tuple with v = a and every other variable's value in its current domain; weakly viable when this holds for the constraints in which v is the only active variable. A non-viable value can be deleted from D_v without losing solutions.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz) p.50
- **definition** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/7.2.2.3/), p. 51 (draft pagination); observed): Forward consistency (FC) holds at a node iff every active binding is weakly viable: a constraint with a single active variable restricts that variable to values consistent with the values already assigned.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz) p.51
- **definition** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/7.2.2.3/), p. 51 (draft pagination); observed): Domain consistency (DC) holds at a node iff every active binding is viable; equivalently no value of an active variable would wipe out (empty) another active variable's domain; equivalently every binding has a supporting tuple in every constraint on its variable; equivalently domain filtering changes nothing (exercise 263).
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz) p.51

### Results

- **theorem** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/7.2.2.3/), p. 54 (draft pagination); observed): Algorithm 7.2.2.1X essentially maintains forward consistency, and so does Algorithm 7.2.2.1C for any XCC problem viewed as a CSP: covering, hiding and purifying remove exactly the options incompatible with the chosen one, leaving every active binding weakly viable; LEN(i) is the number of active bindings of item i.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz) p.54

### Cost and measurements

- **cost** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/7.2.2.3/), p. 51 (draft pagination); observed): FC is cheap to maintain: after v = a only constraints with exactly one remaining active variable w need examining, and w's domain is restricted to the values completing an allowed tuple. DC is harder because constraints not involving the newly assigned variable can also lose supports (p.52).
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz) p.51

### Examples

- **example** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/7.2.2.3/), p. 51 (draft pagination); observed): Eight queens as a 16-variable CSP (r_i = j and c_j = i for a queen at row i, column j): from a three-queen position FC must branch through subproblems (b)-(e) before finding the extension impossible (Fig. 115), while DC detects impossibility without branching (Fig. 116), e.g. binding (r6, 5) would wipe out r3.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz) p.51

## Where it is treated

| How | Section |
|---|---|
| defined | pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/7.2.2.3/) |
| defined | `v4f7:7.2.2.3:def-V` (no unit record yet) |
| defines (unit record) | v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f7/7.2.2.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Constraint satisfaction problem (CSP)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/constraint-satisfaction-problem/) | (observed) | pf7a p.50 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz)) |
| ← required by | [Domain consistency (DC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/generalized-arc-consistency/) | (observed) | pf7a p.51 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz)) |
| ← generalised by | [Path consistency](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/path-consistency/) | (provisional) | judgement: pf7a p.84 calls path consistency a stronger condition than domain consistency (Definition V, p.51) |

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
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/msc2020/) | [`68T20`](https://zbmath.org/classification/?q=cc%3A68T20) Problem solving in the context of artificial intelligence (heuristics, search strategies, etc.) | broader external class | (observed) | code and label 'Problem solving in the context of artificial intelligence (heuristics, search strategies, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…) p.50: viable and weakly viable bindings, the basis of forward and domain consistency in CSP search; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf7a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-facets-second-reader)) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/acm-ccs-2012/) | `10003752.10003790.10003795` | broader external class | (observed) | concept 'Theory of computation → Logic → Constraint and logic programming' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…); basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…) pp.50-51: a definition of constraint consistency (FC, DC) used by CSP solvers; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf7a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-facets-second-reader)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/wikidata/) | [`Q3407510`](https://www.wikidata.org/wiki/Q3407510) | related | (provisional) | Wikidata item 'local consistency' (no English description), enwiki sitelink en:Local_consistency, fetched from Special:EntityData rev 2577669908 2026-12-08T12:02:37Z ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); match strength is a classification judgement: forward and domain consistency are local consistency conditions; the record does not name the general notion, so not broadMatch |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/wikipedia/) | [`en:Local_consistency`](https://en.wikipedia.org/wiki/Local_consistency) | related | (provisional) | enwiki sitelink of Wikidata Q3407510 ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); same match as the item: forward and domain consistency are local consistency conditions; the record does not name the general notion, so not broadMatch |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/wikidata/) | [`Q1128326`](https://www.wikidata.org/wiki/Q1128326) | related | (provisional) | Wikidata item 'constraint satisfaction problem' (mathematical problems defined as a set of objects whose state must satisfy a number of constraints or limitations), enwiki sitelink en:Constraint_satisfaction_problem, fetched from Special:EntityData rev 2552335332 2026-12-08T12:02:37Z ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); match strength is a classification judgement: a definition about CSP search |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/wikipedia/) | [`en:Constraint_satisfaction_problem`](https://en.wikipedia.org/wiki/Constraint_satisfaction_problem) | related | (provisional) | enwiki sitelink of Wikidata Q1128326 ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); same match as the item: a definition about CSP search |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
