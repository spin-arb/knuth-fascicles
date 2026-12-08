# Theorem 7.2.2.3F (one indicator problem decides potency)

> For a set of relations Gamma on a domain of size d >= 3, Gamma is potent iff the indicator problem I_d(Gamma) has exactly d solutions.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-142/concepts/theorem-7-2-2-3f/

Concept `theorem-7-2-2-3f`, type theorem.

# Theorem 7.2.2.3F (one indicator problem decides potency)

For a set of relations Gamma on a domain of size d >= 3, Gamma is potent iff the indicator problem I_d(Gamma) has exactly d solutions.

- **Record**: `theorem-7-2-2-3f` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/theorem-7-2-2-3f.toml))
- **Type**: theorem
- **Aliases**: Theorem F (Section 7.2.2.3)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-142/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-142/works/pf7a/7.2.2.3/), p. 91 (draft pagination); observed): Let Gamma be on D with |D| = d \>= 3. Then Gamma is potent iff I_d(Gamma) has exactly d solutions (only the d projections).
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-142/sources/#src-fasc7a-ps-gz) p.91
- **proof** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-142/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-142/works/pf7a/7.2.2.3/), p. 92 (draft pagination); observed): If some k-ary non-projection polymorphism exists, take k minimal: k \< d is impossible (pad it to a d-ary non-projection); k \> d forces f to be full (else identifying arguments gives a smaller one), and exercise 420 shows a full polymorphism with k \> d has an identification of two arguments with essential arity \>= k - 2 \> 1, again smaller and not a projection.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-142/sources/#src-fasc7a-ps-gz) p.92

### Limitations

- **limitation** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-142/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-142/works/pf7a/7.2.2.3/), p. 91 (draft pagination); observed): Without the theorem, potency needs infinitely many tests (I_k with exactly k solutions for every k); I_6 of the ternary shortcut already has 729 variables.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-142/sources/#src-fasc7a-ps-gz) p.91

## Where it is treated

| How | Section |
|---|---|
| defined | `pf7a:7.2.2.3:thm-F` (no unit record yet) |
| defines (unit record) | pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-142/works/pf7a/7.2.2.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Potent set of relations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-142/concepts/potent-relation-set/) | (observed) | pf7a p.91 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-142/sources/#src-fasc7a-ps-gz)) |
| → requires | [Indicator problem I_k(Gamma)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-142/concepts/csp-indicator-problem/) | (observed) | pf7a p.91 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-142/sources/#src-fasc7a-ps-gz)) |
| ← required by | [Potent set of relations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-142/concepts/potent-relation-set/) | (observed) | pf7a p.91 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-142/sources/#src-fasc7a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-142/classifications/msc2020/) | [`08A40`](https://zbmath.org/classification/?q=cc%3A08A40) Operations and polynomials in algebraic structures, primal algebras | broader external class | (provisional) | code and label 'Operations and polynomials in algebraic structures, primal algebras' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-142/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…) pp.91-92: a finite test for an operation clone to be trivial (projections only); match strength is a classification judgement, no second reader yet |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-142/classifications/msc2020/) | [`68Q17`](https://zbmath.org/classification/?q=cc%3A68Q17) Computational difficulty of problems (lower bounds, completeness, difficulty of approximation, etc.) | related | (provisional) | code and label 'Computational difficulty of problems (lower bounds, completeness, difficulty of approximation, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-142/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…) p.91: deciding NP-hardness of a constraint language; match strength is a classification judgement, no second reader yet |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
