# Algorithm 7.2.2.2W (WalkSAT)

> Named on Knuth's programs page as 'WalkSAT'; his implementation is SAT8.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-137/concepts/algorithm-7-2-2-2w/

Concept `algorithm-7-2-2-2w`, type algorithm.

# Algorithm 7.2.2.2W (WalkSAT)

Named on Knuth's programs page as 'WalkSAT'; his implementation is SAT8.

- **Record**: `algorithm-7-2-2-2w` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-2-2w.toml))
- **Type**: algorithm

## Where it is treated

| How | Section |
|---|---|
| defined | v4b [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-137/works/v4b/7.2.2.2/) |
| defines (unit record) | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-137/works/pf6a/7.2.2.2/) |
| defines (unit record) | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-137/works/v4f6/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Satisfiability (SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-137/concepts/satisfiability-problem/) | (observed) | programs.html entry SAT8 ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-137/sources/#src-programs-html)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f6.textxt:160`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-137/errata/#err4f6-textxt-160) | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-137/works/v4f6/) | p. 242, in answer 302 | algorithm | Replaces the end of answer 302 with a rewritten step W4 [Choose l] of Algorithm W, computing the choice with g <- [U >= p] and a running minimum. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-2-2-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-137/research/crosswalk/wikidata-oeis-7-2-2-backtracking/) | `research/crosswalk/wikidata-oeis-7-2-2-backtracking/` | 5 observation, 1 obstruction | 7 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-137/classifications/wikipedia/) | [`en:WalkSAT`](https://en.wikipedia.org/wiki/WalkSAT) | close match | (provisional) | title judgement; verify the article exists and matches |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-137/classifications/wikidata/) | [`Q7961996`](https://www.wikidata.org/wiki/Q7961996) | close match | (provisional) | Wikidata item 'WalkSAT' (local search algorithm solving boolean satisfiability), enwiki sitelink en:WalkSAT, fetched from Special:EntityData rev 1622963979 2026-12-08T00:39:59Z ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); match strength is a classification judgement: item of the record's en:WalkSAT facet (closeMatch) |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
