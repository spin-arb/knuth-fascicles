# Reachability problem in a digraph

> Finding every vertex reachable from a given set in a digraph, as in garbage-collection marking.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-110/concepts/reachability-problem/

Concept `reachability-problem`, type problem.

# Reachability problem in a digraph

Finding every vertex reachable from a given set in a digraph, as in garbage-collection marking.

- **Record**: `reachability-problem` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/reachability-problem.toml))
- **Type**: problem
- **Aliases**: transitive closure from a set, marking

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-110/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-110/works/pf1a/7.1.3/), p. 27 (draft pagination); observed): Given a digraph on V and a set Q of vertices, find R = {v : u -\>\* v for some u in Q}, where u -\>\* v means an oriented path of t \>= 0 arcs (pf1a p.27, eqs. (107)-(108)). Arises in garbage collection (marking all non-garbage list elements, Section 2.3.5, Algorithm 2.3.5E). For |V| \<= 64 it is natural to work with vertex sets as words: successor sets S\[u\] = {v : u -\> v} (eq. (109)) are the rows of the adjacency matrix in little-endian order.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-110/sources/#src-fasc1a-ps-gz) p.27

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-110/works/pf1a/7.1.3/) |
| defines (unit record) | v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-110/works/v4f1/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| ← solved by | [Algorithm 7.1.3R (Reachability via bit sets)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-110/concepts/algorithm-7-1-3r/) | (observed) | pf1a p.27 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-110/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f1.textxt:15`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-110/errata/#err4f1-textxt-15) | [v4f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-110/works/v4f1/) | p. 27, line 8 | bibliography | Corrects the last page of a citation in the discussion of reachability (a Lecture Notes in Computer Science volume of 1996). | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf1a-bitwise](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-110/research/inventory/pf1a-bitwise/) | `research/inventory/pf1a-bitwise/` | 6 observation, 3 next, 1 obstruction | 9 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-110/classifications/msc2020/) | [`05C85`](https://zbmath.org/classification/?q=cc%3A05C85) Graph algorithms (graph-theoretic aspects) | related | (provisional) | code and label 'Graph algorithms (graph-theoretic aspects)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-110/classifications/msc2020/) | [`05C38`](https://zbmath.org/classification/?q=cc%3A05C38) Paths and cycles | related | (provisional) | code and label 'Paths and cycles' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-110/classifications/acm-ccs-2012/) | `10002950.10003624.10003633.10003640` | related | (provisional) | concept 'Mathematics of computing → Discrete mathematics → Graph theory → Paths and connectivity problems' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-110/classifications/wikidata/) | [`Q1361526`](https://www.wikidata.org/wiki/Q1361526) | exact match | (provisional) | Wikidata Query Service 2026-12-04: the English Wikipedia article 'Reachability' is about Q1361526 ('reachability') ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-110/classifications/wikipedia/) | [`en:Reachability`](https://en.wikipedia.org/wiki/Reachability) | exact match | (provisional) | article title confirmed to exist by the same query ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-110/classifications/wikidata/) | [`Q1501387`](https://www.wikidata.org/wiki/Q1501387) | related | (provisional) | Wikidata Query Service 2026-12-04: the English Wikipedia article 'Transitive closure' is about Q1501387 ('transitive closure') ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-110/classifications/wikipedia/) | [`en:Transitive_closure`](https://en.wikipedia.org/wiki/Transitive_closure) | related | (provisional) | article title confirmed to exist by the same query ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
