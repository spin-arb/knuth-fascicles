# Algorithm 7.2.2.2M (Local resampling)

> Moser and Tardos's constructive Local Lemma: while some bad event holds, resample the variables it depends on.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-2-2m/

Concept `algorithm-7-2-2-2m`, type algorithm.

# Algorithm 7.2.2.2M (Local resampling)

Moser and Tardos's constructive Local Lemma: while some bad event holds, resample the variables it depends on.

- **Record**: `algorithm-7-2-2-2m` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-2-2m.toml))
- **Type**: algorithm
- **Aliases**: Algorithm M (7.2.2.2), Moser-Tardos algorithm, algorithmic Local Lemma

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/), p. 82 (draft pagination); observed): Input: events A1...Am, each a function of the variables {xk : k in Xi_j} for a given subset Xi_j of {1,...,n}, and probabilities pi_k. Output: x1...xn making no event true; it may loop forever.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz) p.82
- **assumption** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/), p. 83 (draft pagination); observed): Each Ai holds with probability \<= pi under the given distribution (for the event 'x3 != x5', pi \>= pi_3(1-pi_5) + (1-pi_3)pi_5), and (133) holds for a graph G with i -- j whenever Xi_i ∩ Xi_j is nonempty; a lopsidependency graph may need fewer edges (exercise 351).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz) p.83

### How it works

- **method** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/), p. 83 (draft pagination); observed): M1-M3: set each xk to 1 with probability pi_k independently; while some event Aj is true (chosen in any way), resample every xk with k in Xi_j; stop when no event holds. Binary variables are only a convenience: any independent discrete distributions work.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz) p.83

### Results

- **formula** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/), p. 89 (draft pagination); observed): When p is in R(G) the running time is maximized by events B1...Bm with the extreme distribution (148), for which sum_N Pr(N resamplings) z^N = M\*_G(1)/M\*_G(z) with M\*_G(z) = M_G(p1 z,...,pm z) (eqs. (149), (151)).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz) p.89

### Cost and measurements

- **cost** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/), p. 89 (draft pagination); observed): Case 1 runs much faster than Case 2 although each diagram has the same probability (1/2)^7 (1/4)^8: in Case 2 competing true events make any particular diagram less likely. Worst-case bounds come from situations like Case 1; an empilement occurs with probability at most the product of the events' bounds (using the FKG inequality for positively correlated events in one layer).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz) p.89

### Examples

- **example** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/), p. 88 (draft pagination); observed): Two case studies with m = 6 events A-F on n = 7 fair bits, Aj depending on two adjacent bits and true with probability 1/4: Case 1 bad when the pair is '10' (solutions: sorted bit strings), Case 2 when it is '11' (no two consecutive 1s). The resampling sequence BCEBAFDC is an empilement (150) and equals EFBCDBCA as a trace if each variable has its own random stream.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz) p.88

### History

- **history** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/), p. 82 (draft pagination); observed): R. Moser and G. Tardos, JACM 57 (2010), 11:1-11:15: the Local Lemma's patterns can be computed efficiently by an algorithm analogous to WalkSAT.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz) p.82

## Where it is treated

| How | Section |
|---|---|
| defined | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/) |
| defined | `v4f6:7.2.2.2:alg-M` (no unit record yet) |
| defined | `v4b:7.2.2.2:alg-M` (no unit record yet) |
| defines (unit record) | v4b [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4b/7.2.2.2/) |
| defines (unit record) | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f6/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Lemma 7.2.2.2L (the Local Lemma)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/lemma-7-2-2-2l/) | (provisional) | judgement: the algorithm constructs the outcome whose existence Lemma L asserts (pf6a p.82-83); recorded with solves as the nearest relation |
| → variant-of | [Algorithm 7.2.2.2W (WalkSAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-2-2w/) | (provisional) | judgement: the text calls it analogous to WalkSAT (p.82) |
| → requires | [Trace (partially commutative word) and its empilement](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/trace-monoid/) | (observed) | pf6a p.83, 88 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz)) |
| → requires | [FKG inequality](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/fkg-inequality/) | (observed) | pf6a p.89 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz)) |
| ← analysed by | [Theorem 7.2.2.2K (Kolipaka-Szegedy bound for local resampling)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-2-2-2k/) | (observed) | pf6a p.90 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz)) |
| ← analysed by | [Theorem 7.2.2.2M (Moser-Tardos bound)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-2-2-2m/) | (observed) | pf6a p.83 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [concepts-satisfiability-monte-carlo](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/concepts-satisfiability-monte-carlo/) | `research/inventory/concepts-satisfiability-monte-carlo/` | 4 observation | 3 |
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`68W20`](https://zbmath.org/classification/?q=cc%3A68W20) Randomized algorithms | broader external class | (provisional) | code and label 'Randomized algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`05D40`](https://zbmath.org/classification/?q=cc%3A05D40) Probabilistic methods in extremal combinatorics, including polynomial methods (combinatorial Nullstellensatz, etc.) | related | (provisional) | code and label 'Probabilistic methods in extremal combinatorics, including polynomial methods (combinatorial Nullstellensatz, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/acm-ccs-2012/) | `10002950.10003648.10003671` | broader external class | (provisional) | concept 'Mathematics of computing → Probability and statistics → Probabilistic algorithms' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-08); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/acm-ccs-2012/) | `10003752.10010061` | related | (provisional) | concept 'Theory of computation → Randomness, geometry and discrete structures' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-08); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikidata/) | [`Q4724359`](https://www.wikidata.org/wiki/Q4724359) | exact match | (provisional) | Wikidata Query Service 2026-12-08: enwiki article 'Algorithmic Lovász local lemma' is about Q4724359 ('algorithmic Lovász local lemma') ([`research/inventory/concepts-satisfiability-monte-carlo/data/wqs-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-satisfiability-monte-carlo/data/wqs-20261208.json)); match strength is a classification judgement: the Moser-Tardos resampling algorithm, credited on p.82 |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikipedia/) | `en:Algorithmic Lovász local lemma` | exact match | (provisional) | enwiki sitelink of Q4724359 in the same response ([`research/inventory/concepts-satisfiability-monte-carlo/data/wqs-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-satisfiability-monte-carlo/data/wqs-20261208.json)); the Moser-Tardos resampling algorithm, credited on p.82 |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
