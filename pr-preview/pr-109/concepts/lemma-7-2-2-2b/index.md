# Lemma 7.2.2.2B (Ben-Sasson-Wigderson: wide refutations imply long ones)

> Refutation length is at least exponential in the square of (refutation width - 1) over 8n, when the axioms are narrow.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-109/concepts/lemma-7-2-2-2b/

Concept `lemma-7-2-2-2b`, type theorem.

# Lemma 7.2.2.2B (Ben-Sasson-Wigderson: wide refutations imply long ones)

Refutation length is at least exponential in the square of (refutation width - 1) over 8n, when the axioms are narrow.

- **Record**: `lemma-7-2-2-2b` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/lemma-7-2-2-2b.toml))
- **Type**: theorem
- **Aliases**: Lemma B (7.2.2.2), size-width tradeoff

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-109/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-109/works/pf6a/7.2.2.2/), p. 58 (draft pagination); observed): ||alpha0 |- eps|| \>= e^((w(alpha0 |- eps) - 1)^2 / (8n)) - 2 for clauses in n \>= w(alpha0)^2 variables; so refutation length grows exponentially when w(alpha0) = O(1) and w(alpha0 |- eps) = Omega(n).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-109/sources/#src-fasc6a-ps-gz) p.58
- **proof** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-109/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-109/works/pf6a/7.2.2.2/), p. 58 (draft pagination); observed): Call a clause fat if its length is at least W (W \>= w(alpha0), chosen later). If a shortest refutation has f fat derived clauses, some literal l occurs in at least Wf/(2n) of them, and conditioning the chain on l leaves a refutation of alpha0|l with at most floor(rho f) fat clauses, rho = 1 - W/(2n). Induction on b (and on total clause length): if f \< rho^(-b) there is a refutation of width \<= W + b; for b \> 0 refute alpha0|l within width W + b - 1, reinsert ~l to derive ~l from alpha0 (width +1), derive alpha0|~l from alpha0 and ~l, and refute alpha0|~l within W + b by induction. Choosing W (exercise 238) gives the bound.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-109/sources/#src-fasc6a-ps-gz) p.58

### History

- **history** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-109/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-109/works/pf6a/7.2.2.2/), p. 57 (draft pagination); observed): E. Ben-Sasson and A. Wigderson, JACM 48 (2001), 149-169: a width-based method that simplified Haken's pigeonhole proof and applies to many other axiom sets.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-109/sources/#src-fasc6a-ps-gz) p.57

## Where it is treated

| How | Section |
|---|---|
| defined | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-109/works/pf6a/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → analyses | [Resolution refutation (proof of unsatisfiability by resolution)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-109/concepts/resolution-refutation/) | (observed) | pf6a p.58 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-109/sources/#src-fasc6a-ps-gz)) |
| ← required by | [Theorem 7.2.2.2B (restricted pigeonhole axioms need refutation width m/6000)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-109/concepts/theorem-7-2-2-2b/) | (observed) | pf6a p.58 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-109/sources/#src-fasc6a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-109/classifications/msc2020/) | [`03F20`](https://zbmath.org/classification/?q=cc%3A03F20) Complexity of proofs | broader external class | (observed) | code and label 'Complexity of proofs' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p58, match agreed |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-109/classifications/acm-ccs-2012/) | `10003752.10003777.10003785` | broader external class | (observed) | concept 'Theory of computation → Computational complexity and cryptography → Proof complexity' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p58, match agreed |
