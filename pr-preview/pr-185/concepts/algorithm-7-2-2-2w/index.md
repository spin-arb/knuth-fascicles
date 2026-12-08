# Algorithm 7.2.2.2W (WalkSAT)

> Stochastic local search that flips a literal of a random unsatisfied clause, choosing greedily by break count unless a nongreedy move is taken with probability p. Knuth's implementation, per his programs page, is SAT8.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/algorithm-7-2-2-2w/

Concept `algorithm-7-2-2-2w`, type algorithm.

# Algorithm 7.2.2.2W (WalkSAT)

Stochastic local search that flips a literal of a random unsatisfied clause, choosing greedily by break count unless a nongreedy move is taken with probability p. Knuth's implementation, per his programs page, is SAT8.

- **Record**: `algorithm-7-2-2-2w` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-2-2w.toml))
- **Type**: algorithm
- **Aliases**: Algorithm W (7.2.2.2), WalkSAT

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf6a/7.2.2.2/), p. 79 (draft pagination); observed): The cost or break count c_i of variable x_i is the number of clauses that would become false if x_i were flipped: the clauses whose only true literal is x_i or ~x_i. k_j counts true literals of C_j; f lists the r unsatisfied clauses and w_j is C_j's position in f.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc6a-ps-gz) p.79
- **contract** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf6a/7.2.2.2/), p. 79 (draft pagination); observed): Input: m nonempty clauses on x1...xn, a greed-avoidance parameter p and a trial limit N. Output: a solution, or unsuccessful termination after N flips. Auxiliary arrays c1...cn, f0...f(m-1), k1...km, w1...wm.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc6a-ps-gz) p.79

### How it works

- **method** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf6a/7.2.2.2/), p. 79 (draft pagination); observed): W1-W5: random initial assignment and initial counts; succeed when r = 0, fail when t = N; choose an unsatisfied clause uniformly from f; among its literals take the minimum cost c; if c = 0, or with probability 1 - p otherwise, flip a random literal of cost c (a greedy choice), else flip a random literal of the clause; update all arrays (exercise 302 gives an efficient scheme).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc6a-ps-gz) p.79

### Cost and measurements

- **data** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf6a/7.2.2.2/), p. 80 (draft pagination); observed): Seitz, Alava and Orponen (J. Statistical Mechanics (June 2005), P06006) found p = .57 best for large random 3SAT; with m = 4.2n it finds solutions in fewer than 10000n flips for n = 10^4 and fewer than 2500n flips for 10^5 \<= n \<= 10^6.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc6a-ps-gz) p.80
- **data** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf6a/7.2.2.2/), p. 94 (draft pagination); observed): On random 3SAT with 10,000 variables and 42,000 clauses, WalkSAT alone (p = .57) needed more than 31 million steps and 3.4 Gmu; on n = 10^6, m = 4.2n it needed 237 Gmu and 2.1 billion steps; it failed with 4,250,000 clauses on a million variables.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc6a-ps-gz) p.94

### Examples

- **example** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf6a/7.2.2.2/), p. 80 (draft pagination); observed): On the clauses of (7) with x1x2x3x4 = 0110 the violated clause leads to costs c1c2c3c4 = 0110, so x4 is flipped, giving the solution 0111 (exercise 303).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc6a-ps-gz) p.80

### Limitations

- **limitation** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf6a/7.2.2.2/), p. 80 (draft pagination); observed): The best cutoff N is unclear (2n for 3SAT with Algorithm P, n^2 for 2SAT, 2500n here); exercise 306 shows an optimum cutoff N\* exists for restarts, possibly infinite, but it needs perfect knowledge of the algorithm's behaviour; reluctant doubling is the practical remedy.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc6a-ps-gz) p.80

### History

- **history** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf6a/7.2.2.2/), p. 79 (draft pagination); observed): Devised by B. Selman, H. A. Kautz and B. Cohen (Nat. Conf. Artificial Intelligence 12 (1994), 337-343); popularly called WalkSAT.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc6a-ps-gz) p.79

## Where it is treated

| How | Section |
|---|---|
| defined | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf6a/7.2.2.2/) |
| defined | v4b [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4b/7.2.2.2/) |
| defined | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4f6/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Satisfiability (SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/satisfiability-problem/) | (observed) | pf6a p.79 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc6a-ps-gz)) |
| → variant-of | [Algorithm 7.2.2.2P (Satisfiability by random walk)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/algorithm-7-2-2-2p/) | (observed) | pf6a p.79 (a walk that chooses its flips intelligently) ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc6a-ps-gz)) |
| → implements | [Reluctant doubling (Luby-Sinclair-Zuckerman restart sequence)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/reluctant-doubling/) | (provisional) | judgement: reluctant doubling is presented as the restart schedule for Algorithm W (pf6a p.80-81) |
| ← has variant | [Algorithm 7.2.2.2M (Local resampling)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/algorithm-7-2-2-2m/) | (provisional) | judgement: the text calls it analogous to WalkSAT (p.82) |
| ← required by | [Algorithm 7.2.2.2S (Survey propagation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/algorithm-7-2-2-2s/) | (observed) | pf6a p.93-94 (finishes the residual problem) ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc6a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f6.textxt:160`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/errata/#err4f6-textxt-160) | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4f6/) | p. 242, in answer 302 | algorithm | Replaces the end of answer 302 with a rewritten step W4 [Choose l] of Algorithm W, computing the choice with g <- [U >= p] and a running minimum. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-2-2-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/research/crosswalk/wikidata-oeis-7-2-2-backtracking/) | `research/crosswalk/wikidata-oeis-7-2-2-backtracking/` | 5 observation, 1 obstruction | 7 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/wikipedia/) | [`en:WalkSAT`](https://en.wikipedia.org/wiki/WalkSAT) | close match | (provisional) | title judgement; verify the article exists and matches |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/wikidata/) | [`Q7961996`](https://www.wikidata.org/wiki/Q7961996) | close match | (provisional) | Wikidata item 'WalkSAT' (local search algorithm solving boolean satisfiability), enwiki sitelink en:WalkSAT, fetched from Special:EntityData rev 1622963979 2026-12-08T00:39:59Z ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); match strength is a classification judgement: item of the record's en:WalkSAT facet (closeMatch) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/msc2020/) | [`68R07`](https://zbmath.org/classification/?q=cc%3A68R07) Computational aspects of satisfiability | broader external class | (provisional) | code and label 'Computational aspects of satisfiability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/msc2020/) | [`68W20`](https://zbmath.org/classification/?q=cc%3A68W20) Randomized algorithms | related | (provisional) | code and label 'Randomized algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/acm-ccs-2012/) | `10003752.10003809.10003716.10011136.10011797.10011801` | broader external class | (provisional) | concept 'Theory of computation → Design and analysis of algorithms → Mathematical optimization → Discrete optimization → Optimization with randomized search heuristics → Randomized local search' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-08); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/acm-ccs-2012/) | `10010583.10010717.10010721.10010727` | related | (provisional) | concept 'Hardware → Hardware validation → Functional verification → Theorem proving and SAT solving' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-08); match strength is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
