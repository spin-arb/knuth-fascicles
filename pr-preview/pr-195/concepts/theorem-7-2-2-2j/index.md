# Theorem 7.2.2.2J (Shearer's degree bound for the Local Lemma)

> If every vertex of G has degree at most d > 1, then (p,...,p) is in R(G) for p <= (d-1)^(d-1)/d^d.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/theorem-7-2-2-2j/

Concept `theorem-7-2-2-2j`, type theorem.

# Theorem 7.2.2.2J (Shearer's degree bound for the Local Lemma)

If every vertex of G has degree at most d > 1, then (p,...,p) is in R(G) for p <= (d-1)^(d-1)/d^d.

- **Record**: `theorem-7-2-2-2j` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/theorem-7-2-2-2j.toml))
- **Type**: theorem
- **Aliases**: Theorem J (7.2.2.2), symmetric Local Lemma

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf6a/7.2.2.2/), p. 82 (draft pagination); observed): If every vertex of G has degree \<= d, where d \> 1, then (p,...,p) is in R(G) whenever p \<= (d-1)^(d-1)/d^d.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc6a-ps-gz) p.82
- **formula** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf6a/7.2.2.2/), p. 82 (draft pagination); observed): The condition holds whenever p \<= 1/(ed) (exercise 319).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc6a-ps-gz) p.82
- **proof** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf6a/7.2.2.2/), p. 82 (draft pagination); observed): An inductive argument (exercise 317).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc6a-ps-gz) p.82

### History

- **history** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf6a/7.2.2.2/), p. 82 (draft pagination); observed): J. B. Shearer, Combinatorica 5 (1985), 241-245, who also determined the exact extent of R(G) for every graph (Theorem S).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc6a-ps-gz) p.82

## Where it is treated

| How | Section |
|---|---|
| defined | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf6a/7.2.2.2/) |
| defined | `v4f6:7.2.2.2:thm-J` (no unit record yet) |
| defined | `v4b:7.2.2.2:thm-J` (no unit record yet) |
| defines (unit record) | v4b [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4b/7.2.2.2/) |
| defines (unit record) | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4f6/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → specialises | [Lemma 7.2.2.2L (the Local Lemma)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/lemma-7-2-2-2l/) | (observed) | pf6a p.82 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc6a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [concepts-satisfiability-monte-carlo](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/research/inventory/concepts-satisfiability-monte-carlo/) | `research/inventory/concepts-satisfiability-monte-carlo/` | 4 observation | 3 |
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/msc2020/) | [`05D40`](https://zbmath.org/classification/?q=cc%3A05D40) Probabilistic methods in extremal combinatorics, including polynomial methods (combinatorial Nullstellensatz, etc.) | broader external class | (provisional) | code and label 'Probabilistic methods in extremal combinatorics, including polynomial methods (combinatorial Nullstellensatz, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/msc2020/) | [`05C69`](https://zbmath.org/classification/?q=cc%3A05C69) Vertex subsets with special properties (dominating sets, independent sets, cliques, etc.) | related | (provisional) | code and label 'Vertex subsets with special properties (dominating sets, independent sets, cliques, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/wikidata/) | [`Q831721`](https://www.wikidata.org/wiki/Q831721) | narrower external class | (provisional) | Wikidata Query Service 2026-12-08: enwiki article 'Lovász local lemma' is about Q831721 ('Lovász local lemma') ([`research/inventory/concepts-satisfiability-monte-carlo/data/wqs-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-satisfiability-monte-carlo/data/wqs-20261208.json)); match strength is a classification judgement: the symmetric degree form of the lemma |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/wikipedia/) | `en:Lovász local lemma` | narrower external class | (provisional) | enwiki sitelink of Q831721 in the same response ([`research/inventory/concepts-satisfiability-monte-carlo/data/wqs-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-satisfiability-monte-carlo/data/wqs-20261208.json)); the symmetric degree form of the lemma |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
