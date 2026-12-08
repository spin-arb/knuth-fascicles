# Mobius series (Mobius polynomial) of a graph

> The signed sum of the independent sets of a graph, as products of their letters; its reciprocal is the sum of all traces for the graph.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/mobius-polynomial-of-graph/

Concept `mobius-polynomial-of-graph`, type mathematical-object.

# Mobius series (Mobius polynomial) of a graph

The signed sum of the independent sets of a graph, as products of their letters; its reciprocal is the sum of all traces for the graph.

- **Record**: `mobius-polynomial-of-graph` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/mobius-polynomial-of-graph.toml))
- **Type**: mathematical-object
- **Aliases**: Mobius series, Mobius polynomial, M_G, independence polynomial (signed)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf6a/7.2.2.2/), p. 86 (draft pagination); observed): The Mobius function of a trace: mu_G(alpha) = 0 if h_G(alpha) \> 1, else (-1)^|alpha| (eq. (140)), analogous to the number-theoretic mu(n). The Mobius series M_G = sum over traces of mu_G(alpha) alpha (eq. (141)) has one nonzero term per independent set of G, so it is a polynomial for finite G.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc6a-ps-gz) p.86

### Results

- **formula** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf6a/7.2.2.2/), p. 86 (draft pagination); observed): Recurrence M_G = M_{G\\a} - a M_{G\\N\[a\]}, N\[a\] = {a} plus the neighbours of a, for any vertex a (eq. (142)). For the path a--b--c, M_G = 1 - a - b - c + ac; for the path a--...--f, M_G = 1 - a - b - c - d - e - f + ac + ad + ae + af + bd + be + bf + ce + cf + df - ace - acf - adf - bdf (eq. (143)).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc6a-ps-gz) p.86
- **formula** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf6a/7.2.2.2/), p. 86 (draft pagination); observed): M_G is multilinear, and M_{G\\a}(b,...) = M_G(0,b,...).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc6a-ps-gz) p.86
- **formula** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf6a/7.2.2.2/), p. 87 (draft pagination); observed): Substituting z for every letter: for the 6-vertex path M_G(z) = 1 - 6z + 10z^2 - 4z^3, so the number of traces of length n is \[z^n\] 1/M_G(z) = (1/4)(2+sqrt 2)^(n+2) + (1/4)(2-sqrt 2)^(n+2) - 2^(n+1).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc6a-ps-gz) p.87

### Limitations

- **limitation** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf6a/7.2.2.2/), p. 87 (draft pagination); observed): The degree of M_G is the maximum independent set size, so computing M_G is NP-hard in general; for interval graphs and forests it takes linear time.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc6a-ps-gz) p.87

## Where it is treated

| How | Section |
|---|---|
| defined | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf6a/7.2.2.2/) |
| defined | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f6/7.2.2.2/) |
| defined | v4b [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4b/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Independent sets, vertex covers and cliques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/independent-set/) | (observed) | pf6a p.86 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc6a-ps-gz)) |
| → requires | [Trace (partially commutative word) and its empilement](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/trace-monoid/) | (observed) | pf6a p.86 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc6a-ps-gz)) |
| ← required by | [Lemma 7.2.2.2L (the Local Lemma)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/lemma-7-2-2-2l/) | (observed) | pf6a p.87 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc6a-ps-gz)) |
| ← required by | [Theorem 7.2.2.2F (Cartier-Foata: the sum of all traces is 1/M_G)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/theorem-7-2-2-2f/) | (observed) | pf6a p.86 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc6a-ps-gz)) |
| ← required by | [Theorem 7.2.2.2S (Shearer's exact region for the Local Lemma)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/theorem-7-2-2-2s/) | (observed) | pf6a p.87 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc6a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/msc2020/) | [`05C31`](https://zbmath.org/classification/?q=cc%3A05C31) Graph polynomials | broader external class | (provisional) | code and label 'Graph polynomials' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/msc2020/) | [`05C69`](https://zbmath.org/classification/?q=cc%3A05C69) Vertex subsets with special properties (dominating sets, independent sets, cliques, etc.) | related | (provisional) | code and label 'Vertex subsets with special properties (dominating sets, independent sets, cliques, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/msc2020/) | [`05A15`](https://zbmath.org/classification/?q=cc%3A05A15) Exact enumeration problems, generating functions | related | (provisional) | code and label 'Exact enumeration problems, generating functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/acm-ccs-2012/) | `10002950.10003624.10003625.10003629` | broader external class | (provisional) | concept 'Mathematics of computing → Discrete mathematics → Combinatorics → Generating functions' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-08); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/acm-ccs-2012/) | `10002950.10003624.10003633` | related | (provisional) | concept 'Mathematics of computing → Discrete mathematics → Graph theory' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-08); match strength is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
