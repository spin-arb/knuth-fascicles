# Theorem 7.2.2.2U (random walk on satisfiable 3SAT)

> On satisfiable clauses of length at most 3, a run of Algorithm P with N = n succeeds with probability Omega((3/4)^n / n).

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/concepts/theorem-7-2-2-2u/

Concept `theorem-7-2-2-2u`, type theorem.

# Theorem 7.2.2.2U (random walk on satisfiable 3SAT)

On satisfiable clauses of length at most 3, a run of Algorithm P with N = n succeeds with probability Omega((3/4)^n / n).

- **Record**: `theorem-7-2-2-2u` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/theorem-7-2-2-2u.toml))
- **Type**: theorem
- **Aliases**: Theorem U (7.2.2.2), Schoening's theorem

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf6a/7.2.2.2/), p. 78 (draft pagination); observed): If the clauses are satisfiable and each has at most three literals, Algorithm P succeeds with probability Omega((3/4)^n/n) after at most n flips.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc6a-ps-gz) p.78
- **formula** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf6a/7.2.2.2/), p. 78 (draft pagination); observed): Walks from Y_0 = q to a first zero after p ups and p+q downs are counted by the ballot number C_{p,p+q-1} = (q/(2p+q)) binom(2p+q, p) (eq. (128), from Eq. 7.2.1.6-(23)); hence the probability f(p,q) = 2^-n binom(n,q) (q/(2p+q)) binom(2p+q,p) (1/3)^(p+q) (2/3)^p (eq. (129)).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc6a-ps-gz) p.78
- **proof** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf6a/7.2.2.2/), p. 78 (draft pagination); observed): Complement variables so that 0...0 is a solution (every clause then has a negative literal); X_t = number of 1s after t flips. Dominate X_t by a walk Y_t that steps down only when the flipped literal is the lowest-subscript negative one (penalising shorter clauses further), so X_t \<= Y_t and Pr(X_t = 0) \>= Pr(Y_t = 0), with Pr(down) = 1/3, Pr(up) = 2/3 while Y_t \> 0.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc6a-ps-gz) p.78
- **proof** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf6a/7.2.2.2/), p. 79 (draft pagination); observed): Each (p,q) gives a lower bound; exercise 296 obtains Theorem U by taking p = q close to n/3.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc6a-ps-gz) p.79

### Cost and measurements

- **cost** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf6a/7.2.2.2/), p. 79 (draft pagination); observed): Repeating Algorithm P K n (4/3)^n times, for large enough K, almost surely finds a solution of satisfiable ternary clauses.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc6a-ps-gz) p.79

### History

- **history** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf6a/7.2.2.2/), p. 78 (draft pagination); observed): U. Schoning, Algorithmica 32 (2002), 615-623, found that the walk does surprisingly well on 3SAT.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc6a-ps-gz) p.78

## Where it is treated

| How | Section |
|---|---|
| defined | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf6a/7.2.2.2/) |
| defined | `v4f6:7.2.2.2:thm-U` (no unit record yet) |
| defined | `v4b:7.2.2.2:thm-U` (no unit record yet) |
| defines (unit record) | v4b [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/v4b/7.2.2.2/) |
| defines (unit record) | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/v4f6/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → analyses | [Algorithm 7.2.2.2P (Satisfiability by random walk)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/concepts/algorithm-7-2-2-2p/) | (observed) | pf6a p.78 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc6a-ps-gz)) |
| → requires | [Ballot numbers C_pq (Catalan triangle)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/concepts/ballot-number/) | (observed) | pf6a p.78 (eq. (128)) ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc6a-ps-gz)) |
| ← generalised by | [Corollary 7.2.2.2W (repeated random walks on 3SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/concepts/corollary-7-2-2-2w/) | (provisional) | judgement: the corollary sharpens Theorem U's single-run bound into a bound for repeated runs (pf6a p.79) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/classifications/msc2020/) | [`68W40`](https://zbmath.org/classification/?q=cc%3A68W40) Analysis of algorithms | broader external class | (provisional) | code and label 'Analysis of algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/classifications/msc2020/) | [`60G50`](https://zbmath.org/classification/?q=cc%3A60G50) Sums of independent random variables; random walks | related | (provisional) | code and label 'Sums of independent random variables; random walks' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/classifications/msc2020/) | [`68R07`](https://zbmath.org/classification/?q=cc%3A68R07) Computational aspects of satisfiability | related | (provisional) | code and label 'Computational aspects of satisfiability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/classifications/acm-ccs-2012/) | `10003752.10010061.10010065` | broader external class | (provisional) | concept 'Theory of computation → Randomness, geometry and discrete structures → Random walks and Markov chains' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-08); match strength is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
