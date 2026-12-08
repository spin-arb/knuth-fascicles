# Polymorphism of a relation (or of a CSP)

> A k-ary operation f on the domain is a polymorphism of an m-ary relation R if applying f to the columns of any k x m matrix whose rows lie in R yields a row in R; polymorphisms explain every tractable CSP family in the section and are computed as solutions of the indicator problem.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/concepts/csp-polymorphism/

Concept `csp-polymorphism`, type mathematical-object.

# Polymorphism of a relation (or of a CSP)

A k-ary operation f on the domain is a polymorphism of an m-ary relation R if applying f to the columns of any k x m matrix whose rows lie in R yields a row in R; polymorphisms explain every tractable CSP family in the section and are computed as solutions of the indicator problem.

- **Record**: `csp-polymorphism` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/csp-polymorphism.toml))
- **Type**: mathematical-object
- **Aliases**: polymorphism, Pol(Gamma), relation-preserving operation, endomorphism of a relation set

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf7a/7.2.2.3/), p. 86 (draft pagination); observed): f(x_1..x_k) is a polymorphism of R if for any k tuples of R (repetitions allowed) the tuple of f-values taken column by column is in R; of a set of relations if of each; of a CSP if of every constraint relation. Unary polymorphisms are the endomorphisms (exercise 442).
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc7a-ps-gz) p.86

### How it works

- **method** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf7a/7.2.2.3/), p. 99 (draft pagination); observed): Data compression: polymorphisms let a few seed tuples generate a relation; e.g. a max-closed m x n relation is fixed by m + n row and column minima.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc7a-ps-gz) p.99

### Results

- **theorem** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf7a/7.2.2.3/), p. 86 (draft pagination); observed): The four tractable families met so far are each characterised by a ternary polymorphism: max for max-closed, median for CRC, a ternary operation for implicational (exercise 391), and (x - y + z) mod d for linear equations mod d (exercise 392).
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc7a-ps-gz) p.86
- **theorem** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf7a/7.2.2.3/), p. 87 (draft pagination); observed): The polymorphisms of the relation x \<= y on {0,1} are exactly the monotone Boolean functions, counted by Dedekind's problem.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc7a-ps-gz) p.87; k <= 4 recomputed in [`research/inventory/pf7a-tractable-csp/data/checks-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf7a-tractable-csp/data/checks-run.txt) (3, 6, 20, 168)
- **theorem** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf7a/7.2.2.3/), p. 88 (draft pagination); observed): Projections x_j are polymorphisms of every relation, so the indicator problem I_k always has at least k solutions; compositions of polymorphisms are polymorphisms, so Pol(Gamma) is a clone.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc7a-ps-gz) p.88

### Cost and measurements

- **data** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf7a/7.2.2.3/), p. 87 (draft pagination); observed): The OR relation {01,10,11} has 2, 6, 40, 1376, 1314816 k-ary polymorphisms for k = 1..5; for k = 3 these are twice the solutions of a six-clause 2SAT formula on the values f(001)..f(110) (f(111) = 1, f(000) free).
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc7a-ps-gz) p.87; recomputed in [`research/inventory/pf7a-tractable-csp/data/checks-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf7a-tractable-csp/data/checks-run.txt) by the indicator problem for k <= 4 and by counting independent sets of the covering graph for k = 4, 5
- **data** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf7a/7.2.2.3/), p. 87 (draft pagination); observed): Ternary OR {001,...,111} has 38 ternary polymorphisms, not 40: two solutions for binary OR fail (exercise 395).
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc7a-ps-gz) p.87; recomputed in [`research/inventory/pf7a-tractable-csp/data/checks-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf7a-tractable-csp/data/checks-run.txt)
- **data** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf7a/7.2.2.3/), p. 87 (draft pagination); observed): Search spaces: 2^9 = 512 binary relations on {0,1,2}, each ternary operation a table of 27 values, 3^27 (about 7.6 x 10^12) candidates.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc7a-ps-gz) p.87

### History

- **history** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf7a/7.2.2.3/), p. 86 (draft pagination); observed): Footnote: the word also names polymorphic function symbols in programming languages, a different notion credited to Christopher Strachey; independently Bodnarchuk, Kaluzhnin, Kotov and Romov used 'polymorphism' for relation-preserving functions.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc7a-ps-gz) p.86; the language named on p.86 was corrected from ML to CPL in Volume 4 Fascicle 7 (err4f7.textxt:56)

## Where it is treated

| How | Section |
|---|---|
| defined | pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf7a/7.2.2.3/) |
| defined | v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/v4f7/7.2.2.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Constraint satisfaction problem (CSP)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/concepts/constraint-satisfaction-problem/) | (observed) | pf7a p.86 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc7a-ps-gz)) |
| → requires | [Monotone Boolean functions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/concepts/monotone-boolean-function/) | (observed) | pf7a p.87: polymorphisms of x <= y ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc7a-ps-gz)) |
| → requires | [Indicator problem I_k(Gamma)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/concepts/csp-indicator-problem/) | (observed) | pf7a p.87 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc7a-ps-gz)) |
| ← required by | [Clone of operations (and relational clone)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/concepts/clone-of-operations/) | (observed) | pf7a p.95 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc7a-ps-gz)) |
| ← solved by | [Indicator problem I_k(Gamma)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/concepts/csp-indicator-problem/) | (observed) | pf7a p.87: its solutions are the k-ary polymorphisms ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc7a-ps-gz)) |
| ← required by | [Implicational (0/1/all) constraint](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/concepts/implicational-constraint/) | (observed) | pf7a p.86: characterised by a ternary polymorphism, exercise 391 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc7a-ps-gz)) |
| ← specialised by | [Maltsev operation (and Maltsev stubs)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/concepts/maltsev-operation/) | (observed) | pf7a p.103 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc7a-ps-gz)) |
| ← required by | [Max-closed constraint](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/concepts/max-closed-constraint/) | (observed) | pf7a p.86: preserved by the max function ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc7a-ps-gz)) |
| ← specialised by | [Near-unanimity (NU) operation and its weakenings](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/concepts/near-unanimity-operation/) | (observed) | pf7a p.97 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc7a-ps-gz)) |
| ← required by | [Theorem 7.2.2.3D (the CSP dichotomy theorem)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/concepts/theorem-7-2-2-3d/) | (observed) | pf7a p.97 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc7a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf7a-tractable-csp](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/research/inventory/pf7a-tractable-csp/) | `research/inventory/pf7a-tractable-csp/` | 4 observation, 1 operation, 1 counterexample | 4 |
| [printed-pf7a-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/research/inventory/printed-pf7a-concept-locators/) | `research/inventory/printed-pf7a-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/classifications/msc2020/) | [`08A70`](https://zbmath.org/classification/?q=cc%3A08A70) Applications of universal algebra in computer science | broader external class | (observed) | code and label 'Applications of universal algebra in computer science' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…) pp.86-88: operations preserving relations, the universal-algebra tool for CSP complexity; match strength is a classification judgement; second reading 2026-12-08, [`research/crosswalk/pf7a-tractable-csp-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-tractable-csp-facets-second-reader:) code and label 'Applications of universal algebra in computer science' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…, fetched afresh, digest checked) pp.86-88: operations preserving the relations of a CSP, which 'give us a key to understanding why CSPs can sometimes be solved efficiently' (p.86); match judged agree (match strength remains a classification judgement) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/classifications/msc2020/) | [`08A40`](https://zbmath.org/classification/?q=cc%3A08A40) Operations and polynomials in algebraic structures, primal algebras | related | (observed) | code and label 'Operations and polynomials in algebraic structures, primal algebras' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…) p.86: k-ary operations on a finite domain; match strength is a classification judgement; second reading 2026-12-08, [`research/crosswalk/pf7a-tractable-csp-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-tractable-csp-facets-second-reader:) code and label 'Operations and polynomials in algebraic structures, primal algebras' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…, fetched afresh, digest checked) pp.86, 95: a polymorphism is a k-ary operation on D (p.86) and Pol(Gamma) is a clone (p.95); relatedMatch is a defensible conservative call, broadMatch also defensible (the record clone-of-operations takes 08A40 as broadMatch); match judged agree (match strength remains a classification judgement) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/classifications/acm-ccs-2012/) | `10003752.10003790.10003795` | broader external class | (observed) | concept 'Theory of computation → Logic → Constraint and logic programming': ACM CCS 2012 concept id and label as already used and verified in the pinned SKOS file by earlier records (e.g. [`inventory/concepts/definition-7-2-2-3v.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/definition-7-2-2-3v.toml)); not re-read here; basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc7a-ps-gz)) p.86: polymorphisms of constraint languages; match strength is a classification judgement; second reading 2026-12-08, [`research/crosswalk/pf7a-tractable-csp-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-tractable-csp-facets-second-reader:) concept 'Theory of computation → Logic → Constraint and logic programming' re-read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, fetched afresh, digest checked); read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…, fetched afresh, digest checked) p.86: polymorphisms of a CSP: every constraint of the CSP is preserved; match judged agree (match strength remains a classification judgement) |
