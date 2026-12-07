# Algorithm 7.2.2.2S (survey propagation SAT solver)

> Named on Knuth's programs page as 'survey propagation SAT solver'; his implementation is SAT9.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/concepts/algorithm-7-2-2-2s/

Concept `algorithm-7-2-2-2s`, type algorithm.

# Algorithm 7.2.2.2S (survey propagation SAT solver)

Named on Knuth's programs page as 'survey propagation SAT solver'; his implementation is SAT9.

- **Record**: `algorithm-7-2-2-2s` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-2-2s.toml))
- **Type**: algorithm

## Where it is treated

| How | Section |
|---|---|
| defined | v4b [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/works/v4b/7.2.2.2/) |
| defines (unit record) | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/works/pf6a/7.2.2.2/) |
| defines (unit record) | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/works/v4f6/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Satisfiability (SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/concepts/satisfiability-problem/) | (observed) | programs.html entry SAT9 ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/sources/#src-programs-html)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f6.textxt:54`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/errata/#err4f6-textxt-54) | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/works/v4f6/) | p. 94, new paragraph at bottom of page | new-text | Adds a paragraph: results improve further if step S8 may backtrack, resetting less-biased variables, citing Marino, Parisi and Ricci-Tersenghi (Nature Communications, 2016). | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [facetless-first-placements: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/research/crosswalk/facetless-first-placements/) | `research/crosswalk/facetless-first-placements/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/classifications/msc2020/) | [`68R07`](https://zbmath.org/classification/?q=cc%3A68R07) Computational aspects of satisfiability | broader external class | (provisional) | code and label 'Computational aspects of satisfiability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-07); placement is a classification judgement: a SAT-solving algorithm (programs.html SAT9, already the record's relation) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/classifications/msc2020/) | [`68T20`](https://zbmath.org/classification/?q=cc%3A68T20) Problem solving in the context of artificial intelligence (heuristics, search strategies, etc.) | related | (provisional) | code and label 'Problem solving in the context of artificial intelligence (heuristics, search strategies, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-07); placement is a classification judgement: a message-passing heuristic, not a complete search |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/classifications/acm-ccs-2012/) | `10003752.10003790.10003794` | broader external class | (provisional) | concept 'Theory of computation → Logic → Automated reasoning' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-07); match strength is a classification judgement: SAT solving under automated reasoning, as for satisfiability-problem |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/classifications/wikidata/) | [`Q875276`](https://www.wikidata.org/wiki/Q875276) | related | (provisional) | Wikidata Query Service 2026-12-07: the English Wikipedia article 'Boolean satisfiability problem' is about Q875276 ('boolean satisfiability problem') ([`research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json)); match strength is a judgement: the problem the algorithm addresses; no Wikidata item for survey propagation as a method was found (entity search hits are untitled items, data/wikidata-entitysearch-2026-12-07.json) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/classifications/wikidata/) | [`Q4060686`](https://www.wikidata.org/wiki/Q4060686) | related | (provisional) | Wikidata Query Service 2026-12-07: the English Wikipedia article 'Belief propagation' is about Q4060686 ('belief propagation') ([`research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json)); match strength is a judgement: survey propagation is a message-passing method of the belief-propagation family; our judgement, not a located statement of Knuth's |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/classifications/wikipedia/) | `en:Boolean satisfiability problem` | related | (provisional) | article title confirmed as the enwiki sitelink of Q875276 by the Wikidata Query Service, 2026-12-07 ([`research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json)); match strength is a judgement: enwiki sitelink of Q875276 |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
