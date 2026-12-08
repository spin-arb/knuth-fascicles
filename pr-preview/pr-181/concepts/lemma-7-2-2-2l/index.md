# Lemma 7.2.2.2L (the Local Lemma)

> If each bad event has small probability given the avoidance of any set of events it is not adjacent to in a graph G, all bad events can be avoided simultaneously when the bounds lie in R(G).

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/lemma-7-2-2-2l/

Concept `lemma-7-2-2-2l`, type theorem.

# Lemma 7.2.2.2L (the Local Lemma)

If each bad event has small probability given the avoidance of any set of events it is not adjacent to in a graph G, all bad events can be avoided simultaneously when the bounds lie in R(G).

- **Record**: `lemma-7-2-2-2l` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/lemma-7-2-2-2l.toml))
- **Type**: theorem
- **Aliases**: Lemma L (7.2.2.2), Lovasz Local Lemma, lopsided Local Lemma, LLL

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf6a/7.2.2.2/), p. 82 (draft pagination); observed): The Aj are 'bad' events; G is a lopsidependency graph. Lovasz's original dependency graph required equality '= pi' in (133).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc6a-ps-gz) p.82
- **definition** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf6a/7.2.2.2/), p. 87 (draft pagination); observed): Exact form: R(G) is the set of nonnegative vectors (p1,...,pm) with M_G(p'1,...,p'm) \> 0 for all 0 \<= p'j \<= pj, where M_G is the Mobius polynomial of G; consistent with Lemma L by Theorem S.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc6a-ps-gz) p.87
- **definition** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf6a/7.2.2.2/), p. 88 (draft pagination); observed): The slack delta of p with respect to G: 1 + delta is the smallest real root of M_G(p1 z,...,pm z) = 0. p is in R(G) iff the slack is positive, and then (1+eps)p stays in R(G) for eps \< delta.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc6a-ps-gz) p.88

### Results

- **theorem** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf6a/7.2.2.2/), p. 82 (draft pagination); observed): Let A1...Am be events, G a graph on {1,...,m}, and p1...pm numbers with Pr(Ai | ~Aj1 ∩ ... ∩ ~Ajk) \<= pi whenever k \>= 0 and i is adjacent to none of j1...jk (eq. (133)). Then Pr(~A1 ∩ ... ∩ ~Am) \> 0 whenever (p1,...,pm) lies in a set R(G).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc6a-ps-gz) p.82
- **formula** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf6a/7.2.2.2/), p. 82 (draft pagination); observed): For G = K_m, R(G) = {p \>= 0 : p1 + ... + pm \< 1}, the smallest possible; for the empty graph, R(G) = {0 \<= pj \< 1}, the largest. Adding an edge shrinks R(G); R(G) is closed under decreasing coordinates.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc6a-ps-gz) p.82
- **proof** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf6a/7.2.2.2/), p. 88 (draft pagination); observed): By Pringsheim's theorem (exercise 348) the series 1/M_G(pz), with nonnegative coefficients summing traces of length n, converges for z \< 1 + delta.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc6a-ps-gz) p.88

### History

- **history** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf6a/7.2.2.2/), p. 81 (draft pagination); observed): Introduced by L. Lovasz early in the 1970s; first published as a lemma on pp.616-617 of Erdos and Lovasz, Infinite and Finite Sets, Colloq. Math. Soc. Janos Bolyai 10 (1975), 609-627; the lopsided form is due to P. Erdos and J. Spencer, Discrete Applied Math. 30 (1991), 151-154.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc6a-ps-gz) p.81

## Where it is treated

| How | Section |
|---|---|
| defined | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf6a/7.2.2.2/) |
| defined | `v4f6:7.2.2.2:lemma-L` (no unit record yet) |
| defined | `v4b:7.2.2.2:lemma-L` (no unit record yet) |
| defines (unit record) | v4b [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/v4b/7.2.2.2/) |
| defines (unit record) | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/v4f6/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → generalises | [Probabilistic method](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/probabilistic-method/) | (provisional) | judgement: the Local Lemma extends the positive-probability argument of p.81 to dependent events |
| → requires | [Conditional probability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/conditional-probability/) | (observed) | pf6a p.82 (eq. (133)) ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc6a-ps-gz)) |
| → requires | [Mobius series (Mobius polynomial) of a graph](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/mobius-polynomial-of-graph/) | (observed) | pf6a p.87 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc6a-ps-gz)) |
| ← solved by | [Algorithm 7.2.2.2M (Local resampling)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/algorithm-7-2-2-2m/) | (provisional) | judgement: the algorithm constructs the outcome whose existence Lemma L asserts (pf6a p.82-83); recorded with solves as the nearest relation |
| ← specialised by | [Theorem 7.2.2.2J (Shearer's degree bound for the Local Lemma)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/theorem-7-2-2-2j/) | (observed) | pf6a p.82 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc6a-ps-gz)) |
| ← specialised by | [Theorem 7.2.2.2L (Lovasz's local condition)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/theorem-7-2-2-2l/) | (observed) | pf6a p.82 (a sufficient condition for membership in R(G)) ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc6a-ps-gz)) |
| ← specialised by | [Theorem 7.2.2.2S (Shearer's exact region for the Local Lemma)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/theorem-7-2-2-2s/) | (provisional) | judgement: Theorem S settles Lemma L's set R(G) exactly (pf6a p.87) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [concepts-satisfiability-monte-carlo](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/research/inventory/concepts-satisfiability-monte-carlo/) | `research/inventory/concepts-satisfiability-monte-carlo/` | 4 observation | 3 |
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/classifications/msc2020/) | [`05D40`](https://zbmath.org/classification/?q=cc%3A05D40) Probabilistic methods in extremal combinatorics, including polynomial methods (combinatorial Nullstellensatz, etc.) | broader external class | (provisional) | code and label 'Probabilistic methods in extremal combinatorics, including polynomial methods (combinatorial Nullstellensatz, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/classifications/msc2020/) | [`60C05`](https://zbmath.org/classification/?q=cc%3A60C05) Combinatorial probability | related | (provisional) | code and label 'Combinatorial probability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/classifications/acm-ccs-2012/) | `10002950.10003624.10003633.10003646` | related | (provisional) | concept 'Mathematics of computing → Discrete mathematics → Graph theory → Extremal graph theory' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-08); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/classifications/wikidata/) | [`Q831721`](https://www.wikidata.org/wiki/Q831721) | exact match | (provisional) | Wikidata Query Service 2026-12-08: enwiki article 'Lovász local lemma' is about Q831721 ('Lovász local lemma') ([`research/inventory/concepts-satisfiability-monte-carlo/data/wqs-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-satisfiability-monte-carlo/data/wqs-20261208.json)); match strength is a classification judgement: the lemma as stated on p.82 in its lopsided form |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/classifications/wikipedia/) | `en:Lovász local lemma` | exact match | (provisional) | enwiki sitelink of Q831721 in the same response ([`research/inventory/concepts-satisfiability-monte-carlo/data/wqs-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-satisfiability-monte-carlo/data/wqs-20261208.json)); the lemma as stated on p.82 in its lopsided form |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
