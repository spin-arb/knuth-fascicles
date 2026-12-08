# Theorem 7.2.2.2L (Lovasz's local condition)

> A probability vector is in R(G) when pi = theta_i times the product of (1 - theta_j) over neighbours j, for some 0 <= theta < 1.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/theorem-7-2-2-2l/

Concept `theorem-7-2-2-2l`, type theorem.

# Theorem 7.2.2.2L (Lovasz's local condition)

A probability vector is in R(G) when pi = theta_i times the product of (1 - theta_j) over neighbours j, for some 0 <= theta < 1.

- **Record**: `theorem-7-2-2-2l` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/theorem-7-2-2-2l.toml))
- **Type**: theorem
- **Aliases**: Theorem L (7.2.2.2), asymmetric Local Lemma

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf6a/7.2.2.2/), p. 82 (draft pagination); observed): (p1,...,pm) is in R(G) when there are numbers 0 \<= theta_1,...,theta_m \< 1 with pi = theta_i \* prod_{j -- i in G} (1 - theta_j) (eq. (134)).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc6a-ps-gz) p.82
- **proof** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf6a/7.2.2.2/), p. 82 (draft pagination); observed): Exercise 344(e) proves Pr(~A1 ∩ ... ∩ ~Am) \>= (1 - theta_1)...(1 - theta_m).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc6a-ps-gz) p.82

### History

- **history** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf6a/7.2.2.2/), p. 82 (draft pagination); observed): Lovasz's local condition; see J. Spencer, Discrete Math. 20 (1977), 69-76.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc6a-ps-gz) p.82

## Where it is treated

| How | Section |
|---|---|
| defined | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf6a/7.2.2.2/) |
| defined | `v4f6:7.2.2.2:thm-L` (no unit record yet) |
| defined | `v4b:7.2.2.2:thm-L` (no unit record yet) |
| defines (unit record) | v4b [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4b/7.2.2.2/) |
| defines (unit record) | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f6/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → specialises | [Lemma 7.2.2.2L (the Local Lemma)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/lemma-7-2-2-2l/) | (observed) | pf6a p.82 (a sufficient condition for membership in R(G)) ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc6a-ps-gz)) |
| ← required by | [Theorem 7.2.2.2M (Moser-Tardos bound)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/theorem-7-2-2-2m/) | (observed) | pf6a p.83 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc6a-ps-gz)) |
| ← generalised by | [Theorem 7.2.2.2S (Shearer's exact region for the Local Lemma)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/theorem-7-2-2-2s/) | (provisional) | judgement: Theorem S gives the exact region that Theorem L's local condition only bounds (pf6a p.82, 87) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [concepts-satisfiability-monte-carlo](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/inventory/concepts-satisfiability-monte-carlo/) | `research/inventory/concepts-satisfiability-monte-carlo/` | 4 observation | 3 |
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/msc2020/) | [`05D40`](https://zbmath.org/classification/?q=cc%3A05D40) Probabilistic methods in extremal combinatorics, including polynomial methods (combinatorial Nullstellensatz, etc.) | broader external class | (provisional) | code and label 'Probabilistic methods in extremal combinatorics, including polynomial methods (combinatorial Nullstellensatz, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/msc2020/) | [`60C05`](https://zbmath.org/classification/?q=cc%3A60C05) Combinatorial probability | related | (provisional) | code and label 'Combinatorial probability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikidata/) | [`Q831721`](https://www.wikidata.org/wiki/Q831721) | narrower external class | (provisional) | Wikidata Query Service 2026-12-08: enwiki article 'Lovász local lemma' is about Q831721 ('Lovász local lemma') ([`research/inventory/concepts-satisfiability-monte-carlo/data/wqs-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-satisfiability-monte-carlo/data/wqs-20261208.json)); match strength is a classification judgement: the asymmetric form is one statement of the lemma the article covers |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikipedia/) | `en:Lovász local lemma` | narrower external class | (provisional) | enwiki sitelink of Q831721 in the same response ([`research/inventory/concepts-satisfiability-monte-carlo/data/wqs-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-satisfiability-monte-carlo/data/wqs-20261208.json)); the asymmetric form is one statement of the lemma the article covers |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
