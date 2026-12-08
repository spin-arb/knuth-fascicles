# Probabilistic method

> Prove that a combinatorial object exists by showing that a random one has the desired property with positive probability.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/probabilistic-method/

Concept `probabilistic-method`, type technique.

# Probabilistic method

Prove that a combinatorial object exists by showing that a random one has the desired property with positive probability.

- **Record**: `probabilistic-method` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/probabilistic-method.toml))
- **Type**: technique
- **Aliases**: Erdos's probabilistic method

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf6a/7.2.2.2/), p. 81 (draft pagination); observed): If Pr(X) \> 0 in some probability space, X holds in at least one case; a nonconstructive existence technique pioneered by P. Erdos.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc6a-ps-gz) p.81

### Cost and measurements

- **cost** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf6a/7.2.2.2/), p. 81 (draft pagination); observed): The argument is turned into a search: at most 1/(1 - binom(n,k) 2^(1-k(k-1)/2)) random trials on average, if all binom(n,k) subgraphs can be tested.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc6a-ps-gz) p.81

### Examples

- **example** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf6a/7.2.2.2/), p. 81 (draft pagination); observed): Erdos (Bull. Amer. Math. Soc. 53 (1947), 292-294): some n-vertex graph G has neither G nor its complement containing a k-clique whenever binom(n,k) \< 2^(k(k-1)/2 - 1) (eq. (132)); in a uniform random graph a fixed k-set is a clique of G or of its complement with probability 2/2^(k(k-1)/2).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc6a-ps-gz) p.81

### Limitations

- **limitation** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf6a/7.2.2.2/), p. 81 (draft pagination); observed): Dependencies between events (overlapping cliques) complicate the probabilities; the Local Lemma handles dependencies that are localized.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc6a-ps-gz) p.81

## Where it is treated

| How | Section |
|---|---|
| defined | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf6a/7.2.2.2/) |
| defined | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4f6/7.2.2.2/) |
| defined | v4b [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4b/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Probability space (discrete)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/probability-space/) | (observed) | pf6a p.81 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc6a-ps-gz)) |
| ← generalised by | [Lemma 7.2.2.2L (the Local Lemma)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/lemma-7-2-2-2l/) | (provisional) | judgement: the Local Lemma extends the positive-probability argument of p.81 to dependent events |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [concepts-satisfiability-monte-carlo](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/research/inventory/concepts-satisfiability-monte-carlo/) | `research/inventory/concepts-satisfiability-monte-carlo/` | 4 observation | 3 |
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/msc2020/) | [`05D40`](https://zbmath.org/classification/?q=cc%3A05D40) Probabilistic methods in extremal combinatorics, including polynomial methods (combinatorial Nullstellensatz, etc.) | broader external class | (provisional) | code and label 'Probabilistic methods in extremal combinatorics, including polynomial methods (combinatorial Nullstellensatz, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/msc2020/) | [`05D10`](https://zbmath.org/classification/?q=cc%3A05D10) Ramsey theory | related | (provisional) | code and label 'Ramsey theory' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/acm-ccs-2012/) | `10002950.10003624.10003633.10003646` | related | (provisional) | concept 'Mathematics of computing → Discrete mathematics → Graph theory → Extremal graph theory' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-08); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/wikidata/) | [`Q3333679`](https://www.wikidata.org/wiki/Q3333679) | exact match | (provisional) | Wikidata Query Service 2026-12-08: enwiki article 'Probabilistic method' is about Q3333679 ('probabilistic method') ([`research/inventory/concepts-satisfiability-monte-carlo/data/wqs-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-satisfiability-monte-carlo/data/wqs-20261208.json)); match strength is a classification judgement: the same technique, credited to Erdos on p.81 |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/wikipedia/) | `en:Probabilistic method` | exact match | (provisional) | enwiki sitelink of Q3333679 in the same response ([`research/inventory/concepts-satisfiability-monte-carlo/data/wqs-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-satisfiability-monte-carlo/data/wqs-20261208.json)); the same technique, credited to Erdos on p.81 |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
