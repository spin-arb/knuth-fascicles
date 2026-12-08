# Theorem 7.2.2.2S (Shearer's exact region for the Local Lemma)

> Under (133), membership of p in R(G) gives Pr(no bad event) >= M_G(p) > 0, and outside R(G) the bound is unattainable: some events meeting (133) with equality all occur together.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/concepts/theorem-7-2-2-2s/

Concept `theorem-7-2-2-2s`, type theorem.

# Theorem 7.2.2.2S (Shearer's exact region for the Local Lemma)

Under (133), membership of p in R(G) gives Pr(no bad event) >= M_G(p) > 0, and outside R(G) the bound is unattainable: some events meeting (133) with equality all occur together.

- **Record**: `theorem-7-2-2-2s` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/theorem-7-2-2-2s.toml))
- **Type**: theorem
- **Aliases**: Theorem S (7.2.2.2), Shearer's theorem

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf6a/7.2.2.2/), p. 87 (draft pagination); observed): Under condition (133), (p1,...,pm) in R(G) implies Pr(~A1 ∩ ... ∩ ~Am) \>= M_G(p1,...,pm) \> 0 (eq. (146)). Conversely, if p is not in R(G), there are events B1...Bm with Pr(Bi | ~Bj1 ∩ ... ∩ ~Bjk) = pi whenever i is adjacent to none of j1...jk (eq. (147)) and Pr(~B1 ∩ ... ∩ ~Bm) = 0.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc6a-ps-gz) p.87
- **proof** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf6a/7.2.2.2/), p. 87 (draft pagination); observed): For p in R(G) there is a unique 'extreme' distribution of events B satisfying (147) with Pr(∩_{j in J} ~Aj) \>= Pr(∩_{j in J} ~Bj) = M_G(p1\[1 in J\],...,pm\[m in J\]) for every J (eq. (148), exercise 344); in it Pr(Bi ∩ Bj) = 0 whenever i -- j. Exercise 345 proves the converse.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc6a-ps-gz) p.87

### History

- **history** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf6a/7.2.2.2/), p. 82 (draft pagination); observed): J. B. Shearer (Combinatorica 5 (1985), 241-245) determined the exact maximum extent of R(G) for all graphs; the characterization is attributed to him again on p.87.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc6a-ps-gz) p.82

## Where it is treated

| How | Section |
|---|---|
| defined | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf6a/7.2.2.2/) |
| defined | `v4f6:7.2.2.2:thm-S` (no unit record yet) |
| defined | `v4b:7.2.2.2:thm-S` (no unit record yet) |
| defines (unit record) | v4b [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/v4b/7.2.2.2/) |
| defines (unit record) | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/v4f6/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → generalises | [Theorem 7.2.2.2L (Lovasz's local condition)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/concepts/theorem-7-2-2-2l/) | (provisional) | judgement: Theorem S gives the exact region that Theorem L's local condition only bounds (pf6a p.82, 87) |
| → requires | [Mobius series (Mobius polynomial) of a graph](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/concepts/mobius-polynomial-of-graph/) | (observed) | pf6a p.87 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc6a-ps-gz)) |
| → specialises | [Lemma 7.2.2.2L (the Local Lemma)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/concepts/lemma-7-2-2-2l/) | (provisional) | judgement: Theorem S settles Lemma L's set R(G) exactly (pf6a p.87) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/classifications/msc2020/) | [`05D40`](https://zbmath.org/classification/?q=cc%3A05D40) Probabilistic methods in extremal combinatorics, including polynomial methods (combinatorial Nullstellensatz, etc.) | broader external class | (provisional) | code and label 'Probabilistic methods in extremal combinatorics, including polynomial methods (combinatorial Nullstellensatz, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/classifications/msc2020/) | [`05C31`](https://zbmath.org/classification/?q=cc%3A05C31) Graph polynomials | related | (provisional) | code and label 'Graph polynomials' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/classifications/msc2020/) | [`60C05`](https://zbmath.org/classification/?q=cc%3A60C05) Combinatorial probability | related | (provisional) | code and label 'Combinatorial probability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); match strength is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
