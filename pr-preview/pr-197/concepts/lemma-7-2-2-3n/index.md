# Lemma 7.2.2.3N (NU seeds: equal (k-1)-wise projections suffice)

> If R has a k-ary near-unanimity polymorphism f, any subset with the same (k-1)-wise projections as R generates R under f; such subsets (stubs) need at most C(m,k-1) d^(k-1) tuples.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/concepts/lemma-7-2-2-3n/

Concept `lemma-7-2-2-3n`, type theorem.

# Lemma 7.2.2.3N (NU seeds: equal (k-1)-wise projections suffice)

If R has a k-ary near-unanimity polymorphism f, any subset with the same (k-1)-wise projections as R generates R under f; such subsets (stubs) need at most C(m,k-1) d^(k-1) tuples.

- **Record**: `lemma-7-2-2-3n` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/lemma-7-2-2-3n.toml))
- **Type**: theorem
- **Aliases**: Lemma N (Section 7.2.2.3), stub, minimal stub, compact stub

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf7a/7.2.2.3/), p. 99 (draft pagination); observed): \<R\>_f is the least f-closed relation containing R; R' is a seed of R if \<R'\>_f = R; the k-wise projections of an m-ary R are its projections onto k increasing coordinates.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc7a-ps-gz) p.99
- **definition** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf7a/7.2.2.3/), p. 101 (draft pagination); observed): A stub ordered as a list is compact if each tuple contributes a projection absent from earlier ones; compact and minimal stubs have at most C(m,k-1) d^(k-1) tuples, e.g. 1,140,000 for d = 10, m = 20, k = 4 against up to 10^20 tuples.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc7a-ps-gz) p.101

### How it works

- **method** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf7a/7.2.2.3/), p. 101 (draft pagination); observed): Restricting to tuples beginning with 0 needs care: by \<pi R\>_f = pi \<R\>_f, complete the 123-projections of R' (13 triples, completion adds 001, 002, 003, 120, 123) to find witnesses; this yields a 21-tuple stub (196) for the 56 such tuples, compact in its printed order but not minimal (four tuples can go).
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc7a-ps-gz) p.101; recomputed in [`research/inventory/pf7a-tractable-csp/data/stubs-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf7a-tractable-csp/data/stubs-run.txt)

### Results

- **theorem** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf7a/7.2.2.3/), p. 99 (draft pagination); observed): If f is a k-ary NU polymorphism of R and R' has the same (k-1)-wise projections as R, then R' is a seed of R (proof: the NU identities lift equality of (k-1)-wise projections to k-wise, ..., m-wise; exercise 455).
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc7a-ps-gz) p.99

### Examples

- **example** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf7a/7.2.2.3/), p. 100 (draft pagination); observed): With D = {0..3}, k = 3 and f = (x, y, z distinct? 0 : median), a 108-tuple 9-ary relation R closed under f is seeded by nine 9-digit blocks of pi in radix 4 (3.02100333...), and by a 17-tuple minimal stub R' with the same 36 pairwise projections; a tuple is in R iff all its pairwise projections are in R's.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc7a-ps-gz) p.100; all recomputed in [`research/inventory/pf7a-tractable-csp/data/stubs-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf7a-tractable-csp/data/stubs-run.txt), including the pi blocks and minimality

### Limitations

- **limitation** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf7a/7.2.2.3/), p. 100 (draft pagination); observed): 'near uniform polymorphism' on p.100 is corrected to 'near unanimity' in Volume 4 Fascicle 7.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc7a-ps-gz) p.100; err4f7.textxt:60

## Where it is treated

| How | Section |
|---|---|
| defined | `pf7a:7.2.2.3:lemma-N` (no unit record yet) |
| defined | `v4f7:7.2.2.3:lemma-N` (no unit record yet) |
| defines (unit record) | pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf7a/7.2.2.3/) |
| defines (unit record) | v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/v4f7/7.2.2.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Near-unanimity (NU) operation and its weakenings](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/concepts/near-unanimity-operation/) | (observed) | pf7a p.99 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc7a-ps-gz)) |
| → applied-to | [Algorithm 7.2.2.3N (near unanimity CSP solver)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/concepts/algorithm-7-2-2-3n/) | (observed) | pf7a pp.101-102 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc7a-ps-gz)) |
| ← required by | [Algorithm 7.2.2.3N (near unanimity CSP solver)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/concepts/algorithm-7-2-2-3n/) | (observed) | pf7a pp.99-102 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc7a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf7a-tractable-csp](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/research/inventory/pf7a-tractable-csp/) | `research/inventory/pf7a-tractable-csp/` | 4 observation, 1 operation, 1 counterexample | 4 |
| [printed-pf7a-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/research/inventory/printed-pf7a-concept-locators/) | `research/inventory/printed-pf7a-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/classifications/msc2020/) | [`08A70`](https://zbmath.org/classification/?q=cc%3A08A70) Applications of universal algebra in computer science | broader external class | (observed) | code and label 'Applications of universal algebra in computer science' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…) pp.99-101: generating relations from small seeds under a polymorphism; match strength is a classification judgement; second reading 2026-12-08, [`research/crosswalk/pf7a-tractable-csp-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-tractable-csp-facets-second-reader:) code and label 'Applications of universal algebra in computer science' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…, fetched afresh, digest checked) pp.99-101: if R has a k-ary NU polymorphism, any subset with the same (k-1)-wise projections is a seed (p.99); basis of stubs and Algorithm N (pp.100-102); match judged agree (match strength remains a classification judgement) |
