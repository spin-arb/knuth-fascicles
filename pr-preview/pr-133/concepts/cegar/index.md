# Counterexample-guided abstraction refinement (CEGAR)

> Solve a relaxed problem, inspect the solution for violations, add constraints that exclude them, and repeat.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-133/concepts/cegar/

Concept `cegar`, type technique.

# Counterexample-guided abstraction refinement (CEGAR)

Solve a relaxed problem, inspect the solution for violations, add constraints that exclude them, and repeat.

- **Record**: `cegar` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/cegar.toml))
- **Type**: technique

## Where it is treated

| How | Section |
|---|---|
| occurs | pf8a [§7.2.2.4 Hamiltonian paths and cycles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-133/works/pf8a/7.2.2.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Hamiltonian path and cycle problems](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-133/concepts/hamiltonian-cycle-problem/) | (observed) | pf8a:7.2.2.4 p.40 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-133/sources/#src-fasc8a-ps-gz)) |
| ← implemented by | [Algorithm 7.2.2.4C (CEGAR cuts)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-133/concepts/algorithm-7-2-2-4c/) | (observed) | pf8a:7.2.2.4 p.40 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-133/sources/#src-fasc8a-ps-gz)) algorithm title |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-2-2-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-133/research/crosswalk/wikidata-oeis-7-2-2-backtracking/) | `research/crosswalk/wikidata-oeis-7-2-2-backtracking/` | 5 observation, 1 obstruction | 7 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-133/classifications/wikipedia/) | [`en:Counterexample-guided_abstraction_refinement`](https://en.wikipedia.org/wiki/Counterexample-guided_abstraction_refinement) | exact match | (provisional) | title judgement; verify the article exists and matches |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-133/classifications/wikidata/) | [`Q127513779`](https://www.wikidata.org/wiki/Q127513779) | exact match | (provisional) | Wikidata item 'counterexample-guided abstraction refinement' (technique for symbolic model checking and logic calculi), enwiki sitelink en:Counterexample-guided_abstraction_refinement, fetched from Special:EntityData rev 2565323503 2026-12-08T00:39:59Z ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); match strength is a classification judgement: item of the record's en:Counterexample-guided_abstraction_refinement facet (exactMatch) |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
