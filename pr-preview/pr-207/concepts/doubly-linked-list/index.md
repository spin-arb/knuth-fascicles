# Doubly linked list

> A list whose nodes each carry links to both predecessor and successor (LLINK and RLINK), so a node can be removed or reinserted in constant time given only its address; Knuth's 'old standby' from Section 2.2.5, the substrate of dancing links.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/doubly-linked-list/

Concept `doubly-linked-list`, type data-structure.

# Doubly linked list

A list whose nodes each carry links to both predecessor and successor (LLINK and RLINK), so a node can be removed or reinserted in constant time given only its address; Knuth's 'old standby' from Section 2.2.5, the substrate of dancing links.

- **Record**: `doubly-linked-list` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/doubly-linked-list.toml))
- **Type**: data-structure
- **Aliases**: two-way linked list

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf5c/7.2.2.1/), p. 1 (draft pagination); observed): Each node X has predecessor LLINK(X) and successor RLINK(X); deleting X sets RLINK(LLINK(X)) to RLINK(X) and LLINK(RLINK(X)) to LLINK(X), and the point of 7.2.2.1 is that X's own links can then restore it.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc5c-ps-gz) p.1

### How it works

- **construction** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf4a/7.2.1.6/), p. 24 (draft pagination); observed): Arc lists of a graph made doubly linked so that arcs can be deleted and restored; arc number v-1 is the header node of vertex v's list.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc4a-ps-gz) p.24
- **construction** ([pf3a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf3a/) [§7.2.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf3a/7.2.1.3/), p. 27 (draft pagination); observed): Combinations represented indirectly in a doubly linked list with arrays l\[0..n\] and r\[0..n\] to speed up a generation step.
  Evidence: [fasc3a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc3a-ps-gz) p.27
- **construction** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf7a/7.2.2.3/), p. 58 (draft pagination); observed): For CSP domains it is one of three natural representations, with bit vectors and sparse sets; Knuth calls it 'our old standby from Section 2.2.5'.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc7a-ps-gz) p.58

### Limitations

- **limitation** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf7a/7.2.2.3/), p. 60 (draft pagination); observed): A sequentially accessed DOM array is more cache-friendly than a doubly linked list.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc7a-ps-gz) p.60
- **limitation** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf7a/7.2.2.3/), p. 61 (draft pagination); observed): Sparse-set arrays can do many of the jobs of doubly linked lists without more space, which motivates dancing cells.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc7a-ps-gz) p.61

## Where it is treated

| How | Section |
|---|---|
| occurs | pf3a [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf3a/7.2.1.3/) |
| occurs | pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf4a/7.2.1.6/) |
| occurs | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf5c/7.2.2.1/) |
| occurs | pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf7a/7.2.2.3/) |
| occurs | v4f3 [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f3/7.2.1.3/) |
| occurs | v4a [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4a/7.2.1.3/) |
| occurs | v4f4 [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f4/7.2.1.6/) |
| occurs | v4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4a/7.2.1.6/) |
| occurs | v4f5 [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f5/7.2.2.1/) |
| occurs | v4b [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4b/7.2.2.1/) |
| occurs | v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f7/7.2.2.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| ← required by | [Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/dancing-links/) | (observed) | pf5c:7.2.2.1 p.1 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc5c-ps-gz)): builds on the deletion operation of Eq. 2.2.5 |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-pf3b-pf0a-v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/) | `research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/` | 4 observation | 12 |
| [printed-mcr-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/inventory/printed-mcr-concept-locators/) | `research/inventory/printed-mcr-concept-locators/` | 5  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/msc2020/) | [`68P05`](https://zbmath.org/classification/?q=cc%3A68P05) Data structures | broader external class | (observed) | code and label 'Data structures' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: a pointer data structure (pf5c p.1, pf7a p.58); second reading 2026-12-08, [`research/crosswalk/mcr-msc-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mcr-msc-second-reader:) code and label 'Data structures' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc5c-ps-gz) p.1 (sha256 1d0cb9e9…, fetched afresh, digest checked), [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc7a-ps-gz) p.58 (sha256 24ab2d89…, fetched afresh, digest checked): Knuth introduces the doubly linked list (LLINK, RLINK) as a data structure and lists it among three candidate data structures for domains; match judged agree (match strength remains a classification judgement) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikidata/) | [`Q5300179`](https://www.wikidata.org/wiki/Q5300179) | exact match | (provisional) | Wikidata item 'doubly linked list' (linked list in which each node references both its successor and its predecessor), enwiki sitelink en:Doubly_linked_list, fetched from Special:EntityData rev 2474833409 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: same concept |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikipedia/) | [`en:Doubly_linked_list`](https://en.wikipedia.org/wiki/Doubly_linked_list) | exact match | (provisional) | enwiki sitelink of Wikidata Q5300179 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: same concept |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
