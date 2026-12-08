# §7.2.2.3 Constraint satisfaction · pf7a

> Section 7.2.2.3, Constraint satisfaction, in Pre-fascicle 7a (pf7a) of The Art of Computer Programming: 20 algorithms, 14 theorems, 19 figures, 3 tables, 486 exercises, with sources and standing.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/

Citation: Donald E. Knuth, The Art of Computer Programming, Pre-fascicle 7a (draft), §7.2.2.3, pp. 1-112. Inventory record pf7a:7.2.2.3: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/

- **Record**: `pf7a:7.2.2.3` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/pf7a/7.2.2.3.toml))
- **Pages**: pp. 1–112 (draft pagination)
- **Exercises**: pp. 113–157 (draft pagination)
- **Answers**: pp. 158–261 (draft pagination)
- **Edition**: pf7a alpha-test pre-fascicle dated December 5, 2024 (title page)
- **Parent**: `pf7a:7.2.2` (no unit record yet); same section number recorded in [pf5b §7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf5b/7.2.2/), [v4b §7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4b/7.2.2/), [v4f5 §7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4f5/7.2.2/)
- **Incorporated into**: v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4f7/7.2.2.3/) — provisional; basis: preface p.iii: 'this portion of fascicle 7 previews Section 7.2.2.3', the first section of Volume 4C.
- **Standing**: (observed)
- **Evidence**: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz); rendering and extraction method: [`research/inventory/prefascicles-5-7/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-5-7/LOG.md)

Located from the freely available alpha-test pre-fascicle on Knuth's site; every page is this draft's own pagination, not the published fascicle's. Algorithms stated inside exercises or answers carry region and are located by their step lists; titles are recorded only where Knuth prints one.

Same section number in other works: v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4f7/7.2.2.3/). A shared number is a navigation aid, not an established correspondence of pages or items.

## Subsections

| Page | Heading | Evidence |
|---|---|---|
| 2 | Related models  | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) contents p.xii-xiii |
| 4 | ‡ Statistical mechanics  | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) contents p.xii-xiii |
| 6 | A simple example  | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) contents p.xii-xiii |
| 7 | Automating automobiles  | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) contents p.xii-xiii |
| 9 | Line labeling in computer vision  | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) contents p.xii-xiii |
| 16 | Graph labeling  | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) contents p.xii-xiii |
| 24 | ‡ Graceful digraphs  | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) contents p.xii-xiii |
| 28 | Graph embedding  | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) contents p.xii-xiii |
| 35 | ‡ Supplemental labels and graphs  | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) contents p.xii-xiii |
| 37 | Special cases of subgraph isomorphism  | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) contents p.xii-xiii |
| 38 | Solving a CSP  | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) contents p.xii-xiii |
| 39 | Translating CSP to SAT  | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) contents p.xii-xiii |
| 46 | SAT encodings of general relations  | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) contents p.xii-xiii |
| 48 | Consistency  | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) contents p.xii-xiii |
| 54 | Efficiency  | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) contents p.xii-xiii |
| 56 | Representing the domains  | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) contents p.xii-xiii |
| 61 | ‡ Dancing cells  | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) contents p.xii-xiii |
| 65 | ‡ Dynamic variable ordering heuristics  | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) contents p.xii-xiii |
| 69 | ‡ Maintaining XCC supports  | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) contents p.xii-xiii |
| 73 | Performance on benchmarks  | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) contents p.xii-xiii |
| 76 | ‡ Sparse-set methods for MCC problems  | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) contents p.xii-xiii |
| 79 | Tractable families of CSPs  | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) contents p.xii-xiii |
| 80 | Implicational constraints  | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) contents p.xii-xiii |
| 82 | Max-closed constraints  | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) contents p.xii-xiii |
| 84 | CRC constraints  | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) contents p.xii-xiii |
| 86 | Polymorphisms  | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) contents p.xii-xiii |
| 87 | The indicator problem  | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) contents p.xii-xiii |
| 90 | NP-complete families of CSPs  | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) contents p.xii-xiii |
| 92 | ‡ Polarities and clones  | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) contents p.xii-xiii |
| 96 | ‡ The dichotomy theorem  | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) contents p.xii-xiii |
| 99 | ‡ Exploiting a polymorphism  | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) contents p.xii-xiii |
| 106 | ‡ Visiting all solutions  | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) contents p.xii-xiii |
| 107 | A brief history  | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) contents p.xii-xiii |
| 111 | For further reading  | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) contents p.xii-xiii |
| 113 | Exercises  | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) contents p.xii-xiii |

‡ marks a heading Knuth stars (material that can be skipped on a first reading).

## Algorithms

| Item | Label | Page | Steps | Standing | Evidence |
|---|---|---|---|---|---|
| [Algorithm D](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/#alg-D) | Domain ﬁltering | 52–53 | D1–D6 (6 steps) | (observed) | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) p.52-53 |
| [Algorithm C](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/#alg-C) | Exact covering with colors | 63–64 | C1–C11 (11 steps) | (observed) | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) p.63-64 |
| [Algorithm S](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/#alg-S) | XCC with supports | 72–73 | S1–S11 (11 steps) | (observed) | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) p.72-73 |
| [Algorithm N](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/#alg-N) | Near unanimity CSP solver | 102 | N1–N5 (5 steps) | (observed) | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) p.102 |
| [Algorithm V](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/#alg-V) | Visiting every solution to a CSP | 106 | V1–V4 (4 steps) | (observed) | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) p.106 |
| [Algorithm Q](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/#alg-Q) | – (in the answers; untitled (stated within an exercise or answer)) | 162 | Q1–Q3 (3 steps) | (observed) | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) p.162 |
| [Algorithm P](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/#alg-P) | – (in the answers; untitled (stated within an exercise or answer)) | 174 | P1–P5 (5 steps) | (observed) | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) p.174 |
| [Algorithm H](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/#alg-H) | – (in the answers; untitled (stated within an exercise or answer)) | 214–215 | H1–H6 (6 steps) | (observed) | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) p.214-215 |
| [Algorithm R](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/#alg-R) | – (in the answers; untitled (stated within an exercise or answer)) | 224 | R1–R7 (7 steps) | (observed) | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) p.224 |
| [Algorithm G](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/#alg-G) | – (in the answers; untitled (stated within an exercise or answer)) | 225 | G1–G7 (7 steps) | (observed) | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) p.225 |
| [Algorithm I](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/#alg-I) | – (in the answers; untitled (stated within an exercise or answer)) | 225–226 | I1–I5 (5 steps) | (observed) | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) p.225-226 |
| [Algorithm B](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/#alg-B) | – (in the answers; untitled (stated within an exercise or answer)) | 227–228 | B1–B16 (16 steps) | (observed) | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) p.227-228 |
| [Algorithm O](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/#alg-O) | – (in the answers; untitled (stated within an exercise or answer)) | 231 | O1–O12 (12 steps) | (observed) | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) p.231 |
| [Algorithm E](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/#alg-E) | – (in the answers; untitled (stated within an exercise or answer)) | 232 | E1–E9 (9 steps) | (observed) | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) p.232 |
| [Algorithm A](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/#alg-A) | – (in the answers; untitled (stated within an exercise or answer)) | 232 | A1–A8 (8 steps) | (observed) | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) p.232 |
| [Algorithm J](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/#alg-J) | – (in the answers; untitled (stated within an exercise or answer)) | 233–234 | J1–J8 (8 steps) | (observed) | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) p.233-234 |
| [Algorithm F](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/#alg-F) | – (in the answers; untitled (stated within an exercise or answer)) | 235–236 | F1–F18 (18 steps) | (observed) | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) p.235-236 |
| [Algorithm M](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/#alg-M) | – (in the answers; untitled (stated within an exercise or answer)) | 258 | M1–M7 (7 steps) | (observed) | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) p.258 |
| [Algorithm C+](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/#alg-C-plus) | – (in the answers; untitled (listed in the draft's Index to Algorithms and Theorems)) | 227 | unknown | (observed) | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) p.262 (Index to Algorithms and Theorems) |
| [Algorithm O+](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/#alg-O-plus) | – (in the answers; untitled (listed in the draft's Index to Algorithms and Theorems)) | 233 | unknown | (observed) | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) p.262 (Index to Algorithms and Theorems) |

## Theorems, lemmas and corollaries

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Lemma O](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/#lemma-O) | – | 22 | (observed) | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) p.22 |
| [Corollary E](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/#cor-E) | – | 22 | (observed) | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) p.22 |
| [Theorem S](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/#thm-S) | – | 23 | (observed) | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) p.23 |
| [Theorem H](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/#thm-H) | – | 26 | (observed) | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) p.26 |
| [Theorem M](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/#thm-M) | – | 28 | (observed) | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) p.28 |
| [Definition V](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/#def-V) | – | 50 | (observed) | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) p.50 |
| [Theorem I](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/#thm-I) | – | 80 | (observed) | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) p.80 |
| [Lemma R](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/#lemma-R) | – | 84 | (observed) | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) p.84 |
| [Theorem R](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/#thm-R) | – | 85 | (observed) | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) p.85 |
| [Theorem F](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/#thm-F) | – | 91 | (observed) | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) p.91 |
| [Theorem P](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/#thm-P) | – | 93 | (observed) | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) p.93 |
| [Theorem D](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/#thm-D) | – | 97 | (observed) | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) p.97 |
| [Lemma N](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/#lemma-N) | – | 99 | (observed) | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) p.99 |
| [Lemma M](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/#lemma-M) | – | 104 | (observed) | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc7a-ps-gz) p.104 |

## Figures

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Fig. 100](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/#fig-100) | – (in the front) | 7 | – | – |
| [Fig. 101](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/#fig-101) | – (in the front) | 9 | – | – |
| [Fig. 102](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/#fig-102) | – (in the front) | 10 | – | – |
| [Fig. 103](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/#fig-103) | – (in the front) | 10 | – | – |
| [Fig. 104](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/#fig-104) | – (in the front) | 11 | – | – |
| [Fig. 105](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/#fig-105) | – (in the front) | 17 | – | – |
| [Fig. 106](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/#fig-106) | – (in the front) | 18 | – | – |
| [Fig. 108](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/#fig-108) | – (in the front) | 22 | – | – |
| [Fig. 109](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/#fig-109) | – (in the front) | 25 | – | – |
| [Fig. 110](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/#fig-110) | – (in the front) | 27 | – | – |
| [Fig. 111](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/#fig-111) | – (in the front) | 31 | – | – |
| [Fig. 112](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/#fig-112) | – (in the front) | 35 | – | – |
| [Fig. 113](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/#fig-113) | – (in the front) | 41 | – | – |
| [Fig. 114](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/#fig-114) | – (in the front) | 45 | – | – |
| [Fig. 115](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/#fig-115) | – (in the front) | 51 | – | – |
| [Fig. 117](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/#fig-117) | – (in the front) | 57 | – | – |
| [Fig. 118](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/#fig-118) | – (in the front) | 60 | – | – |
| [Fig. 119](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/#fig-119) | – (in the front) | 80 | – | – |
| [Fig. 120](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/#fig-120) | – (in the front) | 104 | – | – |

## Tables

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Table 1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/#table-1) | – | 12 | – | – |
| [Table 2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/#table-2) | – | 40 | – | – |
| [Table 3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/#table-3) | – | 61 | – | – |

## Exercises

- **Count**: 486
- **Ranges**: 1-486
- **Recommended (Knuth's ▸ marks)**: 146
- **Numbering gaps**: 0
- **Research-level (rated 40+)**: [37](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/exercises/#ex-37) [HM46], [48](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/exercises/#ex-48) [M46], [66](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/exercises/#ex-66) [HM46], [81](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/exercises/#ex-81) [46], [84](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/exercises/#ex-84) [46], [96](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/exercises/#ex-96) [46], [97](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/exercises/#ex-97) [40], [106](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/exercises/#ex-106) [HM46], [119](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/exercises/#ex-119) [M46], [134](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/exercises/#ex-134) [41], [138](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/exercises/#ex-138) [46], [147](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/exercises/#ex-147) [46], [206](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/exercises/#ex-206) [40], [208](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/exercises/#ex-208) [40], [227](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/exercises/#ex-227) [40], [231](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/exercises/#ex-231) [M46], [233](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/exercises/#ex-233) [40], [278](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/exercises/#ex-278) [M41], [281](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/exercises/#ex-281) [HM41], [296](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/exercises/#ex-296) [HM40], [297](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/exercises/#ex-297) [41], [352](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/exercises/#ex-352) [41], [383](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/exercises/#ex-383) [40], [428](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/exercises/#ex-428) [HM40], [474](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/exercises/#ex-474) [M48], [476](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/exercises/#ex-476) [M46], [486](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/exercises/#ex-486) [40]

Every exercise is listed with its page, rating and answer page on [the exercises page](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/exercises/).

## Concepts

- **Defines**: [Algorithm C (Exact covering with colors, dancing cells)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/algorithm-7-2-2-3c/), [Algorithm D (Domain filtering)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/algorithm-7-2-2-3d/), [Algorithm 7.2.2.3N (near unanimity CSP solver)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/algorithm-7-2-2-3n/), [Algorithm S (XCC with supports)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/algorithm-7-2-2-3s/), [Algorithm 7.2.2.3V (visiting every solution to a CSP)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/algorithm-7-2-2-3v/), [Clone of operations (and relational clone)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/clone-of-operations/), [Connected row convex (CRC) constraint](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/connected-row-convex-constraint/), [Constraint satisfaction problem (CSP)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/constraint-satisfaction-problem/), [Direct encoding (CSP to SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/csp-direct-encoding/), [Indicator problem I_k(Gamma)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/csp-indicator-problem/), [Log encoding (CSP to SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/csp-log-encoding/), [Order encoding (CSP to SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/csp-order-encoding/), [Polymorphism of a relation (or of a CSP)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/csp-polymorphism/), [Translating CSP to SAT (domain encodings)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/csp-sat-translation/), [Support encoding (CSP to SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/csp-support-encoding/), [Dancing cells](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/dancing-cells/), [Definition V (viable and weakly viable bindings; forward and domain consistency)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/definition-7-2-2-3v/), [WTD (weighted) variable ordering, dom/wdeg](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/dom-wdeg-heuristic/), [Domain filtering (constraint propagation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/domain-filtering/), [Polarity and Galois connection](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/galois-connection/), [Domain consistency (DC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/generalized-arc-consistency/), [Implicational (0/1/all) constraint](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/implicational-constraint/), [Lemma 7.2.2.3M (Maltsev seeds: equal forkings suffice)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/lemma-7-2-2-3m/), [Lemma 7.2.2.3N (NU seeds: equal (k-1)-wise projections suffice)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/lemma-7-2-2-3n/), [Lemma 7.2.2.3R (row convex path consistent binary CSPs extend greedily)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/lemma-7-2-2-3r/), [Maltsev operation (and Maltsev stubs)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/maltsev-operation/), [Max-closed constraint](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/max-closed-constraint/), [Sparse-set MCC solving (Algorithm F)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/mcc-sparse-set-method/), [Near-unanimity (NU) operation and its weakenings](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/near-unanimity-operation/), [Path consistency](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/path-consistency/), [Potent set of relations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/potent-relation-set/), [Theorem 7.2.2.3D (the CSP dichotomy theorem)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/theorem-7-2-2-3d/), [Theorem 7.2.2.3F (one indicator problem decides potency)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/theorem-7-2-2-3f/), [Theorem 7.2.2.3I (implicational CSPs are solvable in linear time)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/theorem-7-2-2-3i/), [Theorem 7.2.2.3P (closed sets of a polarity correspond)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/theorem-7-2-2-3p/), [Theorem 7.2.2.3R (path consistency makes CRC CSPs backtrack-free)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/theorem-7-2-2-3r/), [Support matrix and trigger stacks for XCC](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/xcc-supports/)
- **Uses**: [Dynamic ordering of choices (minimum remaining values)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/dynamic-variable-ordering/), [Sparse-set data structures](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/sparse-set/), [Graph coloring](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/graph-coloring/), [Median algebras and the median operation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/median-algebra/), [Monotone Boolean functions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/monotone-boolean-function/), [Satisfiability (SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/satisfiability-problem/), [Strong component](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/strong-component/), [Theorem P (Post: monotone self-dual functions are median compositions)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/theorem-7-1-1p/), [2SAT](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/two-sat/)

Basis of the list: concept records whose defined_in cites this unit or its items

## Knuth's cross-references

| Reference as printed | Inventoried candidates (by edition) |
|---|---|
| algorithm 2.3.3E | v1 [Algorithm E](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v1/2.3.3/#alg-E) in §2.3.3 |
| algorithm 4.6.2N | v2 [Algorithm N](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v2/4.6.2/#alg-N) in §4.6.2 |
| algorithm 5.2.2Q | v3 [Algorithm Q](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v3/5.2.2/#alg-Q) in §5.2.2 |
| algorithm 5.2.5R | v3 [Algorithm R](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v3/5.2.5/#alg-R) in §5.2.5 |
| algorithm 5.2D | v3 [Algorithm D](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v3/5.2/#alg-D) in §5.2 |
| algorithm 7.1.1C | pf0b [Algorithm C](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf0b/7.1.1/#alg-C) in §7.1.1, v4a [Algorithm C](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4a/7.1.1/#alg-C) in §7.1.1 |
| algorithm 7.2.1.6W | pf4a [Algorithm W](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf4a/7.2.1.6/#alg-W) in §7.2.1.6, v4a [Algorithm W](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4a/7.2.1.6/#alg-W) in §7.2.1.6, v4f4 [Algorithm W](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4f4/7.2.1.6/#alg-W) in §7.2.1.6 |
| algorithm 7.2.2.1C | pf5c [Algorithm C](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf5c/7.2.2.1/#alg-C) in §7.2.2.1, v4b [Algorithm C](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4b/7.2.2.1/#alg-C) in §7.2.2.1, v4f5 [Algorithm C](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4f5/7.2.2.1/#alg-C) in §7.2.2.1 |
| algorithm 7.2.2.1M | pf5c [Algorithm M](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf5c/7.2.2.1/#alg-M) in §7.2.2.1, v4b [Algorithm M](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4b/7.2.2.1/#alg-M) in §7.2.2.1, v4f5 [Algorithm M](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4f5/7.2.2.1/#alg-M) in §7.2.2.1 |
| algorithm 7.2.2.1P | pf5c [Algorithm P](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf5c/7.2.2.1/#alg-P) in §7.2.2.1, v4b [Algorithm P](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4b/7.2.2.1/#alg-P) in §7.2.2.1, v4f5 [Algorithm P](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4f5/7.2.2.1/#alg-P) in §7.2.2.1 |
| algorithm 7.2.2.1X | pf5c [Algorithm X](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf5c/7.2.2.1/#alg-X) in §7.2.2.1, v4b [Algorithm X](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4b/7.2.2.1/#alg-X) in §7.2.2.1, v4f5 [Algorithm X](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4f5/7.2.2.1/#alg-X) in §7.2.2.1 |
| algorithm 7.2.2.2C | pf6a [Algorithm C](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf6a/7.2.2.2/#alg-C) in §7.2.2.2, v4b [Algorithm C](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4b/7.2.2.2/#alg-C) in §7.2.2.2, v4f6 [Algorithm C](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4f6/7.2.2.2/#alg-C) in §7.2.2.2 |
| algorithm 7.2.2.2C' | not inventoried |
| algorithm 7.2.2.2L | pf6a [Algorithm L](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf6a/7.2.2.2/#alg-L) in §7.2.2.2, v4b [Algorithm L](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4b/7.2.2.2/#alg-L) in §7.2.2.2, v4f6 [Algorithm L](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4f6/7.2.2.2/#alg-L) in §7.2.2.2 |
| algorithm 7.2.2.2S | pf6a [Algorithm S](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf6a/7.2.2.2/#alg-S) in §7.2.2.2, v4b [Algorithm S](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4b/7.2.2.2/#alg-S) in §7.2.2.2, v4f6 [Algorithm S](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4f6/7.2.2.2/#alg-S) in §7.2.2.2 |
| algorithm 7.2.2.2W | pf6a [Algorithm W](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf6a/7.2.2.2/#alg-W) in §7.2.2.2, v4b [Algorithm W](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4b/7.2.2.2/#alg-W) in §7.2.2.2, v4f6 [Algorithm W](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4f6/7.2.2.2/#alg-W) in §7.2.2.2 |
| algorithm 7.2.2B | pf5b [Algorithm B](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf5b/7.2.2/#alg-B) in §7.2.2, v4b [Algorithm B](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4b/7.2.2/#alg-B) in §7.2.2, v4f5 [Algorithm B](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4f5/7.2.2/#alg-B) in §7.2.2 |
| algorithm 7.2.2E | pf5b [Algorithm E](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf5b/7.2.2/#alg-E) in §7.2.2, v4b [Algorithm E](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4b/7.2.2/#alg-E) in §7.2.2, v4f5 [Algorithm E](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4f5/7.2.2/#alg-E) in §7.2.2 |
| algorithm 7.2.2W | pf5b [Algorithm W](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf5b/7.2.2/#alg-W) in §7.2.2, v4b [Algorithm W](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4b/7.2.2/#alg-W) in §7.2.2, v4f5 [Algorithm W](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4f5/7.2.2/#alg-W) in §7.2.2 |
| algorithm 7.4.1.2T | pf12a [Algorithm T](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf12a/7.4.1.2/#alg-T) in §7.4.1.2, pf7a [Algorithm T](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.4.1.2/#alg-T) in §7.4.1.2, v4f7 [Algorithm T](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4f7/7.4.1.2/#alg-T) in §7.4.1.2 |
| algorithm 7.5.1H | pf14a [Algorithm H](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf14a/7.5.1/#alg-H) in §7.5.1, pf7a [Algorithm H](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.5.1/#alg-H) in §7.5.1, v4f7 [Algorithm H](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4f7/7.5.1/#alg-H) in §7.5.1 |
| section 2.2.5 | v1 [§2.2.5 Doubly Linked Lists](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v1/2.2.5/) |
| section 2.3.2 | v1 [§2.3.2 Binary Tree Representation of Trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v1/2.3.2/) |
| section 4.7 | v2 [§4.7 Manipulation of Power Series](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v2/4.7/) |
| section 5.1.1 | v3 [§5.1.1 Inversions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v3/5.1.1/) |
| section 5.4.2 | v3 [§5.4.2 The Polyphase Merge](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v3/5.4.2/) |
| section 6.3 | v3 [§6.3 Digital Searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v3/6.3/) |
| section 7.1.1 | pf0b [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf0b/7.1.1/), v4a [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4a/7.1.1/), v4f0 [§7.1.1 Boolean basics (with the opening of Section 7.1)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4f0/7.1.1/) |
| section 7.1.3 | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf1a/7.1.3/), v4a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4a/7.1.3/), v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4f1/7.1.3/) |
| section 7.2.1.1 | pf2a [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf2a/7.2.1.1/), v4a [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4a/7.2.1.1/), v4f2 [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4f2/7.2.1.1/) |
| section 7.2.1.5 | pf3b [§7.2.1.5 Generating all set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf3b/7.2.1.5/), v4a [§7.2.1.5 Generating all set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4a/7.2.1.5/), v4f3 [§7.2.1.5 Generating all set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4f3/7.2.1.5/) |
| section 7.2.2 | pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf5b/7.2.2/), v4b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4b/7.2.2/), v4f5 [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4f5/7.2.2/) |
| section 7.2.2.1 | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf5c/7.2.2.1/), v4b [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4b/7.2.2.1/), v4f5 [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4f5/7.2.2.1/) |
| section 7.2.2.2 | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf6a/7.2.2.2/), v4b [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4b/7.2.2.2/), v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4f6/7.2.2.2/) |
| section 7.2.2.4 | pf8a [§7.2.2.4 Hamiltonian paths and cycles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf8a/7.2.2.4/) |
| section 7.2.2.5 | pf8b [§7.2.2.5 Cliques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf8b/7.2.2.5/) |
| section 7.2.3 | not inventoried |
| section 7.4.1.1 | pf12a [§7.4.1.1 Union-find algorithms](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf12a/7.4.1.1/) |
| section 7.4.1.2 | pf12a [§7.4.1.2 Depth-first search](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf12a/7.4.1.2/), pf7a [§7.4.1.2 Depth-first search](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.4.1.2/), v4f7 [§7.4.1.2 Depth-first search](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4f7/7.4.1.2/) |
| section 7.5.1 | pf14a [§7.5.1 Bipartite matching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf14a/7.5.1/), pf7a [§7.5.1 Bipartite matching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.5.1/), v4f7 [§7.5.1 Bipartite matching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4f7/7.5.1/) |
| section 7.5.5 | not inventoried |
| section 7.7 | not inventoried |
| theorem 2.3.4.1A | v1 [Theorem A](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v1/2.3.4.1/#thm-A) in §2.3.4.1 |
| theorem 7.1.1H | pf0b [Theorem H](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf0b/7.1.1/#thm-H) in §7.1.1, v4a [Theorem H](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4a/7.1.1/#thm-H) in §7.1.1 |
| theorem 7.1.1P | pf0b [Theorem P](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf0b/7.1.1/#thm-P) in §7.1.1, v4a [Theorem P](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4a/7.1.1/#thm-P) in §7.1.1 |
| theorem 7.1.1Q | pf0b [Theorem Q](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf0b/7.1.1/#thm-Q) in §7.1.1, v4a [Theorem Q](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4a/7.1.1/#thm-Q) in §7.1.1 |
| theorem 7.2.2.2B | pf6a [Theorem B](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf6a/7.2.2.2/#thm-B) in §7.2.2.2, v4b [Theorem B](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4b/7.2.2.2/#thm-B) in §7.2.2.2, v4f6 [Theorem B](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4f6/7.2.2.2/#thm-B) in §7.2.2.2 |
| theorem 7.2.2.2F | pf6a [Theorem F](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf6a/7.2.2.2/#thm-F) in §7.2.2.2, v4b [Theorem F](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4b/7.2.2.2/#thm-F) in §7.2.2.2, v4f6 [Theorem F](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4f6/7.2.2.2/#thm-F) in §7.2.2.2 |
| theorem 7.2.2.2R | pf6a [Theorem R](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf6a/7.2.2.2/#thm-R) in §7.2.2.2, v4b [Theorem R](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4b/7.2.2.2/#thm-R) in §7.2.2.2, v4f6 [Theorem R](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4f6/7.2.2.2/#thm-R) in §7.2.2.2 |
| theorem 7.4.1.2S | not inventoried |
| theorem 7.4.1.2T | pf12a [Theorem T](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf12a/7.4.1.2/#thm-T) in §7.4.1.2, pf7a [Theorem T](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.4.1.2/#thm-T) in §7.4.1.2, v4f7 [Theorem T](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4f7/7.4.1.2/#thm-T) in §7.4.1.2 |
| theorem 7.5.1H | pf14a [Theorem H](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf14a/7.5.1/#thm-H) in §7.5.1, pf7a [Theorem H](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.5.1/#thm-H) in §7.5.1, v4f7 [Theorem H](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4f7/7.5.1/#thm-H) in §7.5.1 |
| theorem 7.5.1K | not inventoried |

Knuth cites by section number, not by edition; every inventoried edition carrying the number is offered.

## Cited from

| Section | Reference as printed |
|---|---|
| pf8a [§7.2.2.4 Hamiltonian paths and cycles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf8a/7.2.2.4/) | section 7.2.2.3 |
| pf7a [§7.4.1.2 Depth-first search](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.4.1.2/) | section 7.2.2.3 |
| v4f7 [§7.4.1.2 Depth-first search](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4f7/7.4.1.2/) | section 7.2.2.3 |
| pf7a [§7.5.1 Bipartite matching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.5.1/) | section 7.2.2.3 |
| v4f7 [§7.5.1 Bipartite matching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4f7/7.5.1/) | section 7.2.2.3 |

[pf7a contents](@works/pf7a/#contents) · [§7.4.1.2 Depth-first search](@works/pf7a/7.4.1.2/) →
