# Theorem 7.2.2.2B (restricted pigeonhole axioms need refutation width m/6000)

> For a bounded-degree bipartite expander G0, the pigeonhole clauses restricted to G0's edges have refutation width at least m/6000; with Lemma B this gives exponential refutation length and Haken's theorem.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/concepts/theorem-7-2-2-2b/

Concept `theorem-7-2-2-2b`, type theorem.

# Theorem 7.2.2.2B (restricted pigeonhole axioms need refutation width m/6000)

For a bounded-degree bipartite expander G0, the pigeonhole clauses restricted to G0's edges have refutation width at least m/6000; with Lemma B this gives exponential refutation length and Haken's theorem.

- **Record**: `theorem-7-2-2-2b` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/theorem-7-2-2-2b.toml))
- **Type**: theorem
- **Aliases**: Theorem B (7.2.2.2), restricted pigeonhole principle

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### How it works

- **construction** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/works/pf6a/7.2.2.2/), p. 58 (draft pagination); observed): Read x_jk as an edge a_j - b_k of a bipartite graph on A = {a0..am}, B = {b1..bm}. Take G0 with every a_j of degree \<= 5 and the expansion property (108): every A' subset of A with |A'| \<= m/3000 has |boundary(A')| \>= |A'|, the boundary being the b_k with exactly one neighbour in A' (such G0 exists, nonconstructively, exercise 240). alpha(G0) is (106)-(107) conditioned on ~x_jk for every non-edge: width \<= 5 and at most 5m + 5 variables.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/sources/#src-fasc6a-ps-gz) p.58

### Results

- **theorem** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/works/pf6a/7.2.2.2/), p. 59 (draft pagination); observed): w(alpha(G0) |- eps) \>= m/6000 (eq. (109)).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/sources/#src-fasc6a-ps-gz) p.59
- **theorem** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/works/pf6a/7.2.2.2/), p. 58 (draft pagination); observed): Consequence with Lemma B: every refutation chain of alpha(G0) has length exp(Omega(m)); and since conditioning a refutation of the full pigeonhole clauses on the non-edges gives one of alpha(G0), Haken's exponential lower bound for (106)-(107) follows.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/sources/#src-fasc6a-ps-gz) p.58
- **proof** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/works/pf6a/7.2.2.2/), p. 59 (draft pagination); observed): Measure mu(C) = min{|A'| : A' subset of A and alpha(A') |- C} (110), alpha(A') being the pigeon axioms of A' plus all hole axioms: mu = 1 on pigeon axioms, 0 on hole axioms, and mu(C' \<\> C'') \<= mu(C') + mu(C'') (111). Since mu(empty) \> m/3000 by expansion (exercise 241), the first clause with mu \>= m/6000 has m/6000 \<= mu(C) \< m/3000. For a minimal A' and any boundary hole b_k with unique neighbour a_j in A', some assignment satisfies alpha(A' minus a_j) but falsifies C and pigeon j; if C mentioned no variable of hole k, moving pigeon j into hole k would satisfy alpha(A') yet leave C false. So C meets every boundary hole: w(C) \>= |boundary(A')| \>= |A'| \>= m/6000 (assuming m \>= 6000).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/sources/#src-fasc6a-ps-gz) p.59

### History

- **history** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/works/pf6a/7.2.2.2/), p. 58 (draft pagination); observed): Ben-Sasson and Wigderson observed that this 5SAT restriction of the pigeonhole axioms is already intractable.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/sources/#src-fasc6a-ps-gz) p.58

## Where it is treated

| How | Section |
|---|---|
| defined | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/works/pf6a/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → analyses | [Resolution refutation (proof of unsatisfiability by resolution)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/concepts/resolution-refutation/) | (observed) | pf6a p.59 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/sources/#src-fasc6a-ps-gz)) |
| → requires | [Lemma 7.2.2.2B (Ben-Sasson-Wigderson: wide refutations imply long ones)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/concepts/lemma-7-2-2-2b/) | (observed) | pf6a p.58 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/sources/#src-fasc6a-ps-gz)) |
| → requires | [Maximum bipartite matching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/concepts/bipartite-matching/) | (provisional) | judgement: pigeons and holes as a bipartite graph whose matchings are pigeon placements (pf6a p.58) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/classifications/msc2020/) | [`03F20`](https://zbmath.org/classification/?q=cc%3A03F20) Complexity of proofs | broader external class | (observed) | code and label 'Complexity of proofs' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p59, match agreed |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/classifications/msc2020/) | [`05C70`](https://zbmath.org/classification/?q=cc%3A05C70) Edge subsets with special properties (factorization, matching, partitioning, covering and packing, etc.) | related | (observed) | code and label 'Edge subsets with special properties (factorization, matching, partitioning, covering and packing, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p59, match agreed |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/classifications/acm-ccs-2012/) | `10003752.10003777.10003785` | broader external class | (observed) | concept 'Theory of computation → Computational complexity and cryptography → Proof complexity' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p59, match agreed |
