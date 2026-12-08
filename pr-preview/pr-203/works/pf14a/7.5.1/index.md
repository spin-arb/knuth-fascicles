# §7.5.1 Bipartite matching · pf14a

> Section 7.5.1, Bipartite matching, in Pre-fascicle 14a (pf14a) of The Art of Computer Programming: 1 algorithm, 2 theorems, 18 exercises, with sources and standing.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf14a/7.5.1/

Citation: Donald E. Knuth, The Art of Computer Programming, Pre-fascicle 14a (draft), §7.5.1, pp. 0-10. Inventory record pf14a:7.5.1: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf14a/7.5.1/

- **Record**: `pf14a:7.5.1` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/pf14a/7.5.1.toml))
- **Pages**: pp. 0–10 (draft pagination)
- **Exercises**: pp. 8–10 (draft pagination)
- **Answers**: pp. 11–14 (draft pagination)
- **Edition**: pf14a zeroth printing (revision -88), 18 Sep 2026
- **Parent**: pf14a [§7.5 Graphs and optimization](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf14a/7.5/)
- **Incorporated into**: pending (announced, not yet published) — observed: taocp.html (sources/registry.tsv, sha256 bf8700b1): 7.5.1 is in the outline of 'the remaining subvolumes, currently in preparation'; no printed fascicle contains it; its excerpt v4f7:7.5.1 is printed but the section is not; was unknown before 2026-12-08 (research/ontology/unit-lineage)
- **Standing**: (observed)
- **Evidence**: [fasc14a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc14a-ps-gz); [`research/inventory/prefascicles-8b-9c-12a-14a/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-8b-9c-12a-14a/LOG.md)

Maximum bipartite matching, built around Algorithm H (17 steps: steps H2-H10 build a layered dag, H11-H17 find paths in it and augment), Theorem H and Corollary K on its result and running time, and historical remarks. The historical remarks also name Theorems 7.5.1H, 7.5.1E and 7.5.1L as labels for classical results (no separate heads); how that 7.5.1H relates to the Theorem H head on p.5 is not settled here. Exercise 6 (p.8) refers to it as Hopcroft and Karp's Algorithm H. Knuth's programs page lists a CWEB program HOPCROFT-KARP for maximum-cardinality bipartite matching; this draft does not cite it, so no implements relation is recorded. Dummy exercises 99 and 999 not counted.

Same section number in other works: pf7a [§7.5.1 Bipartite matching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf7a/7.5.1/), v4f7 [§7.5.1 Bipartite matching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f7/7.5.1/). A shared number is a navigation aid, not an established correspondence of pages or items.

## Subsections

| Page | Heading | Evidence |
|---|---|---|
| 7 | Historical remarks  | – |
| 8 | Exercises  | – |

## Algorithms

| Item | Label | Page | Steps | Standing | Evidence |
|---|---|---|---|---|---|
| [Algorithm H](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf14a/7.5.1/#alg-H) | Maximum bipartite matching | 4 | H1–H17 (17 steps) | (observed) | [fasc14a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc14a-ps-gz) p.4 |

## Theorems, lemmas and corollaries

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Theorem H](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf14a/7.5.1/#thm-H) | – | 5 | (observed) | [fasc14a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc14a-ps-gz) p.5 |
| [Corollary K](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf14a/7.5.1/#cor-K) | – | 5 | (observed) | [fasc14a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc14a-ps-gz) p.5 |

## Exercises

- **Count**: 18
- **Ranges**: 1-19
- **Recommended (Knuth's ▸ marks)**: 9
- **Numbering gaps**: 1
- **Research-level (rated 40+)**: [16](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf14a/7.5.1/exercises/#ex-16) [46]
- **Dummy exercises not counted**: [99, 999]

Every exercise is listed with its page, rating and answer page on [the exercises page](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf14a/7.5.1/exercises/).

## Concepts

- **Defines**: [Maximum bipartite matching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/bipartite-matching/), [Augmenting paths](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/augmenting-path/), [Algorithm 7.5.1H (Maximum bipartite matching)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-5-1h/), [Theorem 7.5.1H (shortest augmenting paths are good augmenters)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-5-1h/), [Corollary 7.5.1K (running time of Algorithm H)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/corollary-7-5-1k/)
- **Uses**: [Marriage theorem (Hall)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/halls-marriage-theorem/)

Basis of the list: concept records: research/inventory/concepts-graph-traversal-matching; the marriage theorem is announced in a placeholder paragraph (p.6), not yet stated as an item; see halls-marriage-theorem's occurs_in

## Knuth's cross-references

| Reference as printed | Inventoried candidates (by edition) |
|---|---|
| section 7.3 | not inventoried |
| theorem 7.5.1E | not inventoried |
| theorem 7.5.1H | pf14a [Theorem H](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf14a/7.5.1/#thm-H) in §7.5.1, pf7a [Theorem H](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf7a/7.5.1/#thm-H) in §7.5.1, v4f7 [Theorem H](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f7/7.5.1/#thm-H) in §7.5.1 |
| theorem 7.5.1L | not inventoried |

Knuth cites by section number, not by edition; every inventoried edition carrying the number is offered.

## Cited from

| Section | Reference as printed |
|---|---|
| pf0a [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/) | section 7.5.1 |
| pf0c [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0c/7.1.2/) | section 7.5.1 |
| pf1b [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/) | section 7.5.1 |
| pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/) | section 7.5.1 |
| pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/) | theorem 7.5.1L |
| pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/) | theorem 7.5.1M |
| v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f6/7.2.2.2/) | section 7.5.1 |
| v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f6/7.2.2.2/) | theorem 7.5.1L |
| v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f6/7.2.2.2/) | theorem 7.5.1M |
| pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf7a/7.2.2.3/) | algorithm 7.5.1H |
| pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf7a/7.2.2.3/) | section 7.5.1 |
| pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf7a/7.2.2.3/) | theorem 7.5.1H |
| pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf7a/7.2.2.3/) | theorem 7.5.1K |
| v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f7/7.2.2.3/) | algorithm 7.5.1H |
| v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f7/7.2.2.3/) | section 7.5.1 |
| v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f7/7.2.2.3/) | theorem 7.5.1H |
| v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f7/7.2.2.3/) | theorem 7.5.1K |

← [§7.5 Graphs and optimization](@works/pf14a/7.5/) · [pf14a contents](@works/pf14a/#contents)
