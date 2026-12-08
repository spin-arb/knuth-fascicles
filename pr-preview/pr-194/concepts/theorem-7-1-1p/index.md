# Theorem P (Post: monotone self-dual functions are median compositions)

> Every monotone self-dual Boolean function can be written using the median operation alone; the proof builds it by nesting medians over the prime implicants.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/concepts/theorem-7-1-1p/

Concept `theorem-7-1-1p`, type theorem.

# Theorem P (Post: monotone self-dual functions are median compositions)

Every monotone self-dual Boolean function can be written using the median operation alone; the proof builds it by nesting medians over the prime implicants.

- **Record**: `theorem-7-1-1p` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/theorem-7-1-1p.toml))
- **Type**: theorem
- **Aliases**: Post's median theorem

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### How it works

- **construction** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf0b/7.1.1/), p. 18 (draft pagination); observed): With prime implicants t1..tm (Corollary Q; any two share a variable, else self-duality fails), set g0 = x1 and gj = h(variables of tj; g(j-1)) with h the nest of (47) (48); then f \<= gm and both are self-dual, so f = gm.
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc0b-ps-gz) p.18

### Results

- **theorem** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf0b/7.1.1/), p. 17 (draft pagination); observed): Every monotone self-dual f(x1..xn) can be expressed entirely with \<xyz\> (Emil Post, thesis 1920; Annals of Math. Studies 5 (1941)).
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc0b-ps-gz) p.17
- **formula** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf0b/7.1.1/), p. 18 (draft pagination); observed): (47): \<x1 y \<x2 y ... y \<x(s-1) y xs\>...\>\> = ((x1 OR ... OR xs) AND y) OR (x1 AND ... AND xs), by induction on s; (65) the same nest is the median of 2s-1 values of which s-1 equal y.
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc0b-ps-gz) p.18

### Examples

- **example** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf0b/7.1.1/), p. 18 (draft pagination); observed): For the median of five, \<vwxyz\>, the ten prime implicants give g10 with 2,046 median-of-3 operations, while (49) \<vwxyz\> = \<v \<xyz\> \<wx \<wyz\>\>\> needs four (Miiller and Winder 1962).
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc0b-ps-gz) p.18
- **example** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf0b/7.1.1/), p. 18 (draft pagination); observed): Executed: the nested construction equals \<vwxyz\> on all 32 inputs and, as a formula, has 2046 = 2^11 - 2 median nodes (each step costs 2 + 2\*size of the previous one); (49), (47) for s \<= 6 and (65) checked exhaustively.
  Evidence: [`research/inventory/pf0b-boolean-basics/data/readback-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0b-boolean-basics/data/readback-output.txt) (tools/readback.py); second reading 2026-12-08: g10 = <vwxyz> on all 32 inputs, 2046 printed on p.18 and reproduced, (47), (49), (65) checked ([`research/verify/pf0b-content-second-reader/data/readback2-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf0b-content-second-reader/data/readback2-output.txt))

## Where it is treated

| How | Section |
|---|---|
| defined | pf0b [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf0b/7.1.1/) |
| defined | v4f0 [§7.1.1 Boolean basics (with the opening of Section 7.1)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/v4f0/7.1.1/) |
| defined | `v4a:7.1.1:thm-P` (no unit record yet) |
| occurs | pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf7a/7.2.2.3/) |
| defines (unit record) | v4a [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/v4a/7.1.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → proves | [Self-dual Boolean functions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/concepts/self-dual-boolean-function/) | (observed) | pf0b p.17 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc0b-ps-gz)) |
| → requires | [Corollary Q (recognising a monotone prime form)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/concepts/corollary-7-1-1q/) | (observed) | pf0b p.18 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc0b-ps-gz)) |
| → requires | [Median algebras and the median operation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/concepts/median-algebra/) | (observed) | pf0b p.17 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc0b-ps-gz)) |
| ← generalised by | [Clone of operations (and relational clone)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/concepts/clone-of-operations/) | (observed) | pf7a p.95: Theorem 7.1.1P recast as the clone of the median ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc7a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [pf0b-boolean-basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/research/inventory/pf0b-boolean-basics/) | `research/inventory/pf0b-boolean-basics/` | 6 observation, 4 next, 2 operation | 12 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |
| [pf0b-content-second-reader](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/research/verify/pf0b-content-second-reader/) | `research/verify/pf0b-content-second-reader/` | 3 observation | 5 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/classifications/msc2020/) | [`06E30`](https://zbmath.org/classification/?q=cc%3A06E30) Boolean functions | broader external class | (observed) | code and label 'Boolean functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched again 2026-12-06 with the same digest); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): code and label 'Boolean functions' re-read in the pinned MSC_2020.csv (sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/classifications/msc2020/) | [`08A40`](https://zbmath.org/classification/?q=cc%3A08A40) Operations and polynomials in algebraic structures, primal algebras | related | (observed) | code and label 'Operations and polynomials in algebraic structures, primal algebras' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched again 2026-12-06 with the same digest); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): code and label 'Operations and polynomials in algebraic structures, primal algebras' re-read in the pinned MSC_2020.csv (sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
