# §7.2.2.2 Satisfiability · pf6a

> Section 7.2.2.2, Satisfiability, in Pre-fascicle 6a (pf6a) of The Art of Computer Programming: 22 algorithms, 1 program, 16 theorems, 23 figures, 7 tables, 526 exercises, with sources and standing.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/

Citation: Donald E. Knuth, The Art of Computer Programming, Pre-fascicle 6a (draft), §7.2.2.2, pp. 1-132. Inventory record pf6a:7.2.2.2: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/

- **Record**: `pf6a:7.2.2.2` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/pf6a/7.2.2.2.toml))
- **Pages**: pp. 1–132 (draft pagination)
- **Exercises**: pp. 133–184 (draft pagination)
- **Answers**: pp. 185–291 (draft pagination)
- **Edition**: pf6a alpha-test pre-fascicle dated September 23, 2015 (title page)
- **Parent**: `pf6a:7.2.2` (no unit record yet); same section number recorded in [pf5b §7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf5b/7.2.2/), [v4b §7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4b/7.2.2/), [v4f5 §7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f5/7.2.2/)
- **Incorporated into**: v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f6/7.2.2.2/) — provisional; basis: preface p.iii: 'this long pre-fascicle contains Section 7.2.2.2'; contents p.viii. The fascicle-6 identifier is by section number and date (provisional).
- **Standing**: (observed)
- **Evidence**: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz); rendering and extraction method: [`research/inventory/prefascicles-5-7/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-5-7/LOG.md)

Located from the freely available alpha-test pre-fascicle on Knuth's site; every page is this draft's own pagination, not the published fascicle's. Preface lists (pp.iii-vi) end with '. . .' and are partial by Knuth's own statement. Algorithms stated inside exercises or answers carry region and are located by their step lists; titles are recorded only where Knuth prints one.

Same section number in other works: v4b [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4b/7.2.2.2/), v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f6/7.2.2.2/). A shared number is a navigation aid, not an established correspondence of pages or items.

## Subsections

| Page | Heading | Evidence |
|---|---|---|
| 4 | Example applications  | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) contents p.viii |
| 4 | A simple example  | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) run-in heading p.4 |
| 5 | Exact covering  | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) run-in heading p.5 |
| 6 | Coloring a graph  | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) run-in heading p.6 |
| 8 | Factoring integers  | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) run-in heading p.8 |
| 10 | Fault testing  | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) run-in heading p.10 |
| 14 | Learning a Boolean function  | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) run-in heading p.14 |
| 16 | Bounded model checking  | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) run-in heading p.16 |
| 20 | Applications to mutual exclusion  | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) run-in heading p.20 |
| 24 | Digital tomography  | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) run-in heading p.24 |
| 26 | SAT examples—summary  | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) run-in heading p.26 |
| 27 | Backtracking algorithms  | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) contents p.viii |
| 27 | Backtracking for SAT  | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) run-in heading p.27 |
| 30 | Lazy data structures  | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) run-in heading p.30 |
| 31 | Forced moves from unit clauses  | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) run-in heading p.31 |
| 34 | Comparison of the algorithms  | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) run-in heading p.34 |
| 35 | ‡ Speeding up by working harder  | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) run-in heading p.35 |
| 39 | ‡ Speeding up by looking ahead  | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) run-in heading p.39 |
| 45 | ‡ Looking even further ahead  | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) run-in heading p.45 |
| 47 | Random clauses  | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) contents p.viii |
| 47 | Random satisfiability  | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) run-in heading p.47 |
| 51 | Analysis of random 2SAT  | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) run-in heading p.51 |
| 54 | Resolution of clauses  | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) contents p.viii |
| 54 | Resolution  | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) run-in heading p.54 |
| 57 | ‡ Lower bounds for general resolution  | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) run-in heading p.57 |
| 60 | Clause-learning algorithms  | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) contents p.viii |
| 60 | SAT solving via resolution  | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) run-in heading p.60 |
| 62 | Conflict driven clause learning  | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) run-in heading p.62 |
| 69 | Certificates of unsatisfiability  | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) run-in heading p.69 |
| 71 | ‡ Purging unhelpful clauses  | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) run-in heading p.71 |
| 75 | ‡ Flushing literals and restarting  | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) run-in heading p.75 |
| 77 | Monte Carlo algorithms  | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) contents p.viii |
| 77 | Monte Carlo methods  | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) run-in heading p.77 |
| 81 | The Local Lemma  | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) contents p.viii |
| 83 | Traces and pieces  | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) run-in heading p.83 |
| 85 | Arithmetic on traces  | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) run-in heading p.85 |
| 87 | ‡ Traces and the Local Lemma  | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) run-in heading p.87 |
| 90 | ‡ Message-passing algorithms  | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) contents p.viii |
| 90 | ‡ Message passing  | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) run-in heading p.90 |
| 95 | ‡ Preprocessing of clauses  | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) contents p.viii |
| 97 | Encoding constraints into clauses  | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) contents p.viii |
| 103 | Unit propagation and forcing  | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) contents p.viii |
| 105 | Symmetry breaking  | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) contents p.viii |
| 107 | Satisfiability-preserving maps  | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) contents p.viii |
| 113 | One hundred test cases  | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) contents p.viii |
| 124 | Tuning the parameters  | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) contents p.viii |
| 124 | Tuning up the parameters  | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) run-in heading p.124 |
| 128 | Exploiting parallelism  | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) contents p.viii |
| 129 | History  | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) contents p.viii |
| 129 | A brief history  | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) run-in heading p.129 |
| 133 | Exercises  | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) contents p.viii |

‡ marks a heading Knuth stars (material that can be skipped on a first reading).

## Algorithms

| Item | Label | Page | Steps | Standing | Evidence |
|---|---|---|---|---|---|
| [Algorithm A](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#alg-A) | Satisﬁability by backtracking | 28–29 | A1–A8 (8 steps) | (observed) | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.28-29 |
| [Algorithm B](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#alg-B) | Satisﬁability by watching | 31 | B1–B6 (6 steps) | (observed) | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.31 |
| [Algorithm D](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#alg-D) | Satisﬁability by cyclic DPLL | 33–34 | D1–D8 (8 steps) | (observed) | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.33-34 |
| [Algorithm L](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#alg-L) | Satisﬁability by DPLL with lookahead | 38–39 | L1–L15 (15 steps) | (observed) | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.38-39 |
| [Algorithm X](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#alg-X) | Lookahead for Algorithm L | 44–45 | X1–X13 (13 steps) | (observed) | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.44-45 |
| [Algorithm Y](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#alg-Y) | Double lookahead for Algorithm X | 46 | Y1–Y8 (8 steps) | (observed) | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.46 |
| [Algorithm I](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#alg-I) | Satisﬁability by clause learning | 61 | I1–I5 (5 steps) | (observed) | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.61 |
| [Algorithm C](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#alg-C) | Satisﬁability by CDCL | 68 | C1–C9 (9 steps) | (observed) | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.68 |
| [Algorithm P](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#alg-P) | Satisﬁability by random walk | 77 | P1–P4 (4 steps) | (observed) | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.77 |
| [Algorithm W](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#alg-W) | WalkSAT | 79–80 | W1–W5 (5 steps) | (observed) | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.79-80 |
| [Algorithm M](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#alg-M) | Local resampling | 82–83 | M1–M3 (3 steps) | (observed) | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.82-83 |
| [Algorithm S](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#alg-S) | Survey propagation | 93 | S1–S8 (8 steps) | (observed) | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.93 |
| [Algorithm R](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#alg-R) | – (in the exercises; untitled (stated within an exercise or answer)) | 146 | R1–R3 (3 steps) | (observed) | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.146 |
| [Algorithm E](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#alg-E) | – (in the exercises; untitled (stated within an exercise or answer)) | 176 | E1–E3 (3 steps) | (observed) | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.176 |
| [Algorithm K](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#alg-K) | – (in the answers; untitled (stated within an exercise or answer)) | 216–217 | K1–K4 (4 steps) | (observed) | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.216-217 |
| [Algorithm T](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#alg-T) | – (in the answers; untitled (stated within an exercise or answer)) | 249–250 | T1–T6 (6 steps) | (observed) | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.249-250 |
| [Algorithm A′](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#alg-A-prime) | – (in the answers; untitled (listed in the draft's Index to Algorithms and Theorems)) | 208–209 | unknown | (observed) | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.292 (Index to Algorithms and Theorems) |
| [Algorithm F](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#alg-F) | – (in the answers; untitled (listed in the draft's Index to Algorithms and Theorems)) | 205 | unknown | (observed) | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.292 (Index to Algorithms and Theorems) |
| [Algorithm L′](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#alg-L-prime) | – (in the answers; untitled (listed in the draft's Index to Algorithms and Theorems)) | 212 | unknown | (observed) | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.292 (Index to Algorithms and Theorems) |
| [Algorithm P′](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#alg-P-prime) | – (in the answers; untitled (listed in the draft's Index to Algorithms and Theorems)) | 241 | unknown | (observed) | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.292 (Index to Algorithms and Theorems) |
| [Algorithm L+](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#alg-L-plus) | – (variant named in the text; no step list of its own located) | 39 | unknown | (observed) | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.39 (first mention) |
| [Algorithm C′](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#alg-C-prime) | – (in the exercises; variant named in the text; no step list of its own located) | 169 | unknown | (observed) | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.169 (first mention) |

## Programs

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Program P′](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#prog-P-prime) | – | 242 | (observed) | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.292 (Index to Algorithms and Theorems) |

## Theorems, lemmas and corollaries

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Theorem C](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#thm-C) | – | 52 | (observed) | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.52 |
| [Theorem R](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#thm-R) | – | 56 | (observed) | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.56 |
| [Lemma B](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#lemma-B) | – | 58 | (observed) | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.58 |
| [Theorem B](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#thm-B) | – | 59 | (observed) | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.59 |
| [Theorem G](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#thm-G) | – | 70 | (observed) | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.70 |
| [Theorem U](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#thm-U) | – | 78 | (observed) | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.78 |
| [Corollary W](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#cor-W) | – | 79 | (observed) | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.79 |
| [Lemma L](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#lemma-L) | – | 82 | (observed) | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.82 |
| [Theorem L](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#thm-L) | – | 82 | (observed) | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.82 |
| [Theorem J](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#thm-J) | – | 82 | (observed) | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.82 |
| [Theorem M](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#thm-M) | – | 83 | (observed) | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.83 |
| [Theorem F](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#thm-F) | – | 86 | (observed) | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.86 |
| [Theorem S](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#thm-S) | – | 87 | (observed) | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.87 |
| [Theorem K](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#thm-K) | – | 90 | (observed) | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.90 |
| [Theorem E](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#thm-E) | – | 111 | (observed) | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.111 |
| [Corollary E](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#cor-E) | – | 113 | (observed) | [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.113 |

## Figures

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Fig. 33](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#fig-33) | – (in the front) | 7 | – | – |
| [Fig. 34](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#fig-34) | – (in the front) | 10 | – | – |
| [Fig. 35](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#fig-35) | – (in the front) | 17 | – | – |
| [Fig. 36](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#fig-36) | – (in the front) | 25 | – | – |
| [Fig. 37](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#fig-37) | – (in the front) | 25 | – | – |
| [Fig. 38](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#fig-38) | – (in the front) | 29 | – | – |
| [Fig. 39](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#fig-39) | – (in the front) | 33 | – | – |
| [Fig. 40](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#fig-40) | – (in the front) | 47 | – | – |
| [Fig. 41](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#fig-41) | – (in the front) | 48 | – | – |
| [Fig. 42](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#fig-42) | – (in the front) | 48 | – | – |
| [Fig. 43](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#fig-43) | – (in the front) | 49 | – | – |
| [Fig. 44](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#fig-44) | – (in the front) | 49 | – | – |
| [Fig. 45](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#fig-45) | – (in the front) | 50 | – | – |
| [Fig. 46](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#fig-46) | – (in the front) | 51 | – | – |
| [Fig. 47](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#fig-47) | – (in the front) | 52 | – | – |
| [Fig. 48](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#fig-48) | – (in the front) | 55 | – | – |
| [Fig. 49](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#fig-49) | – (in the front) | 69 | – | – |
| [Fig. 51](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#fig-51) | – (in the front) | 91 | – | – |
| [Fig. 52](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#fig-52) | – (in the front) | 117 | – | – |
| [Fig. 53](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#fig-53) | – (in the front) | 119 | – | – |
| [Fig. 54](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#fig-54) | – (in the front) | 121 | – | – |
| [Fig. 55](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#fig-55) | – (in the front) | 127 | – | – |
| [Fig. 56](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#fig-56) | – (in the front) | 128 | – | – |

## Tables

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Table 1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#table-1) | – | 11 | – | – |
| [Table 2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#table-2) | – | 15 | – | – |
| [Table 3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#table-3) | – | 65 | – | – |
| [Table 4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#table-4) | – | 76 | – | – |
| [Table 5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#table-5) | – | 107 | – | – |
| [Table 6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#table-6) | – | 114 | – | – |
| [Table 7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/#table-7) | – | 122 | – | – |

## Exercises

- **Count**: 526
- **Ranges**: 1-526
- **Recommended (Knuth's ▸ marks)**: 163
- **Numbering gaps**: 0
- **Research-level (rated 40+)**: [5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/exercises/#ex-5) [M46], [20](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/exercises/#ex-20) [40], [39](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/exercises/#ex-39) [M46], [51](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/exercises/#ex-51) [40], [76](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/exercises/#ex-76) [41], [111](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/exercises/#ex-111) [40], [112](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/exercises/#ex-112) [46], [173](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/exercises/#ex-173) [40], [193](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/exercises/#ex-193) [HM48], [194](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/exercises/#ex-194) [HM49], [223](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/exercises/#ex-223) [HM40], [236](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/exercises/#ex-236) [48], [283](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/exercises/#ex-283) [HM46], [412](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/exercises/#ex-412) [40], [516](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/exercises/#ex-516) [M49], [525](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/exercises/#ex-525) [40]

Every exercise is listed with its page, rating and answer page on [the exercises page](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/exercises/).

## Concepts

- **Defines**: [Algorithm 7.2.2.2A (Satisfiability by backtracking)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/algorithm-7-2-2-2a/), [Algorithm 7.2.2.2B (Satisfiability by watching)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/algorithm-7-2-2-2b/), [Algorithm 7.2.2.2C (Satisfiability by CDCL)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/algorithm-7-2-2-2c/), [Algorithm 7.2.2.2D (Satisfiability by cyclic DPLL)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/algorithm-7-2-2-2d/), [Algorithm 7.2.2.2I (Satisfiability by clause learning; Cook's Method I)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/algorithm-7-2-2-2i/), [Algorithm 7.2.2.2L (Satisfiability by DPLL with lookahead)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/algorithm-7-2-2-2l/), [Algorithm 7.2.2.2M (Local resampling)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/algorithm-7-2-2-2m/), [Algorithm 7.2.2.2P (Satisfiability by random walk)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/algorithm-7-2-2-2p/), [Algorithm 7.2.2.2S (Survey propagation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/algorithm-7-2-2-2s/), [Algorithm 7.2.2.2W (WalkSAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/algorithm-7-2-2-2w/), [Algorithm 7.2.2.2X (Lookahead for Algorithm L)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/algorithm-7-2-2-2x/), [Algorithm 7.2.2.2Y (Double lookahead for Algorithm X)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/algorithm-7-2-2-2y/), [Autarky](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/autarky/), [Clause learning (conflict analysis)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/clause-learning/), [Purging learned clauses](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/clause-purging/), [Conflict-driven clause learning (CDCL)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/conflict-driven-clause-learning/), [Corollary 7.2.2.2W (repeated random walks on 3SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/corollary-7-2-2-2w/), [DPLL algorithm (SAT by partial assignment and backtracking)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/dpll-procedure/), [Implication digraph of 2SAT clauses](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/implication-digraph/), [Lemma 7.2.2.2B (Ben-Sasson-Wigderson: wide refutations imply long ones)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/lemma-7-2-2-2b/), [Lemma 7.2.2.2L (the Local Lemma)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/lemma-7-2-2-2l/), [Literal block distance (signature of a learned clause)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/literal-block-distance/), [Lookahead (for SAT branching)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/lookahead-sat-solving/), [Mobius series (Mobius polynomial) of a graph](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/mobius-polynomial-of-graph/), [Probabilistic method](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/probabilistic-method/), [Pure literal](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/pure-literal/), [Random k-SAT](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/random-k-sat/), [Reluctant doubling (Luby-Sinclair-Zuckerman restart sequence)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/reluctant-doubling/), [Resolution refutation (proof of unsatisfiability by resolution)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/resolution-refutation/), [Resolution (inference rule on clauses)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/resolution-rule/), [Certificate of unsatisfiability (reverse unit propagation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/rup-certificate/), [Literal flushing and restarts in CDCL](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/sat-restarts/), [Satisfiability threshold (phase transition of random k-SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/sat-threshold/), [Satisfiability (SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/satisfiability-problem/), [Survey propagation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/survey-propagation/), [Theorem 7.2.2.2B (restricted pigeonhole axioms need refutation width m/6000)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/theorem-7-2-2-2b/), [Theorem 7.2.2.2C (the 2SAT threshold is 1)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/theorem-7-2-2-2c/), [Theorem 7.2.2.2F (Cartier-Foata: the sum of all traces is 1/M_G)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/theorem-7-2-2-2f/), [Theorem 7.2.2.2G (learned clauses form a certificate of unsatisfiability)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/theorem-7-2-2-2g/), [Theorem 7.2.2.2J (Shearer's degree bound for the Local Lemma)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/theorem-7-2-2-2j/), [Theorem 7.2.2.2K (Kolipaka-Szegedy bound for local resampling)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/theorem-7-2-2-2k/), [Theorem 7.2.2.2L (Lovasz's local condition)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/theorem-7-2-2-2l/), [Theorem 7.2.2.2M (Moser-Tardos bound)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/theorem-7-2-2-2m/), [Theorem 7.2.2.2R (refutation trees for 'no maximal element' need 2^(m-1) - 1 steps)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/theorem-7-2-2-2r/), [Theorem 7.2.2.2S (Shearer's exact region for the Local Lemma)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/theorem-7-2-2-2s/), [Theorem 7.2.2.2U (random walk on satisfiable 3SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/theorem-7-2-2-2u/), [Trace (partially commutative word) and its empilement](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/trace-monoid/), [2SAT](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/two-sat/), [Unit propagation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/unit-propagation/), [Watched literals (lazy clause data structure)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/watched-literals/), [Rivest's clauses R and R' (SAT test cases)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/rivest-clauses/), [Van der Waerden numbers W(j,k) and the clauses waerden(j,k;n)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/van-der-waerden-number/), [Langford clauses langford(n) and langford'(n)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/langford-clauses/), [Cardinality constraints as clauses (Sinz and Bailleux-Boufkhad encodings)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/cardinality-constraint-clauses/), [Graph colouring as SAT](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/graph-coloring-clauses/), [McGregor graph (map of Gardner's 1975 April Fool hoax)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/mcgregor-graph/), [Tseytin encoding of a Boolean chain](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/tseytin-encoding/), [Factoring as SAT (factor_fifo, factor_lifo, factor_rand)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/factoring-clauses/), [Single-stuck-at fault testing by SAT (ATPG)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/stuck-at-fault-testing/), [Learning a short DNF from examples by SAT](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/dnf-learning-clauses/), [Bounded model checking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/bounded-model-checking/), [Conway's Game of Life](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/game-of-life/), [Mutual exclusion protocols (Alice and Bob; Dijkstra, Peterson)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/mutual-exclusion-protocol/), [Digital tomography (binary image reconstruction from projections)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/digital-tomography/)
- **Uses**: [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/backtracking/), [Ballot numbers C_pq (Catalan triangle)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/ballot-number/), [Maximum bipartite matching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/bipartite-matching/), [Conditional probability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/conditional-probability/), [Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/dancing-links/), [Exact cover problem (XC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/exact-cover-problem/), [FKG inequality](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/fkg-inequality/), [Graph (simple undirected graph)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/graph/), [Independent sets, vertex covers and cliques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/independent-set/), [Probability space (discrete)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/probability-space/), [Stirling numbers of the second kind (set partitions into m blocks)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/stirling-subset-number/), [Strong component](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/strong-component/), [Langford pairs](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/langford-pairs/), [n queens problem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/n-queens-problem/), [Boolean chain (straight-line Boolean computation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/boolean-chain/), [3x3 cellular automaton on a bitmap](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/cellular-automaton-3x3/), [Disjunctive and conjunctive normal forms](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/boolean-normal-forms/), [Symmetric Boolean functions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/symmetric-boolean-function/)

Basis of the list: every concept record whose defined_in names this unit (pp.27-77: fascicle-inventory--concepts-satisfiability; pp.77-95: fascicle-inventory--concepts-satisfiability-monte-carlo; the rest of the section not yet condensed)

## Knuth's cross-references

| Reference as printed | Inventoried candidates (by edition) |
|---|---|
| algorithm 2.5R | v1 [Algorithm R](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v1/2.5/#alg-R) in §2.5 |
| algorithm 7.1.1C | pf0b [Algorithm C](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf0b/7.1.1/#alg-C) in §7.1.1, v4a [Algorithm C](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4a/7.1.1/#alg-C) in §7.1.1 |
| algorithm 7.2.1.2V | pf2b [Algorithm V](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf2b/7.2.1.2/#alg-V) in §7.2.1.2, v4a [Algorithm V](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4a/7.2.1.2/#alg-V) in §7.2.1.2, v4f2 [Algorithm V](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f2/7.2.1.2/#alg-V) in §7.2.1.2 |
| algorithm 7.2.1.3R | pf3a [Algorithm R](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf3a/7.2.1.3/#alg-R) in §7.2.1.3, v4a [Algorithm R](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4a/7.2.1.3/#alg-R) in §7.2.1.3, v4f3 [Algorithm R](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f3/7.2.1.3/#alg-R) in §7.2.1.3 |
| algorithm 7.2.2.1D | not inventoried |
| section 1.2.1 | v1 [§1.2.1 Mathematical Induction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v1/1.2.1/) |
| section 1.3.3 | v1 [§1.3.3 Applications to Permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v1/1.3.3/) |
| section 4.5.4 | v2 [§4.5.4 Factoring into Primes](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v2/4.5.4/) |
| section 5.2.3 | v3 [§5.2.3 Sorting by Selection](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v3/5.2.3/) |
| section 5.3.4 | v3 [§5.3.4 Networks for Sorting](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v3/5.3.4/) |
| section 6.4 | v3 [§6.4 Hashing](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v3/6.4/) |
| section 6.5 | v3 [§6.5 Retrieval on Secondary Keys](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v3/6.5/) |
| section 7.1 | not inventoried |
| section 7.1.1 | pf0b [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf0b/7.1.1/), v4a [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4a/7.1.1/), v4f0 [§7.1.1 Boolean basics (with the opening of Section 7.1)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f0/7.1.1/) |
| section 7.1.2 | pf0c [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf0c/7.1.2/), v4a [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4a/7.1.2/), v4f0 [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f0/7.1.2/) |
| section 7.1.3 | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf1a/7.1.3/), v4a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4a/7.1.3/), v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f1/7.1.3/) |
| section 7.2 | pf2a [§7.2 Generating all possibilities](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf2a/7.2/), v4a [§7.2 Generating all possibilities](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4a/7.2/), v4f2 [§7.2 Generating all possibilities](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f2/7.2/) |
| section 7.2.1 | pf2a [§7.2.1 Generating basic combinatorial patterns](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf2a/7.2.1/), v4a [§7.2.1 Generating basic combinatorial patterns](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4a/7.2.1/), v4f2 [§7.2.1 Generating basic combinatorial patterns](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f2/7.2.1/) |
| section 7.2.1.2 | pf2b [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf2b/7.2.1.2/), v4a [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4a/7.2.1.2/), v4f2 [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f2/7.2.1.2/) |
| section 7.2.1.4 | pf3b [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf3b/7.2.1.4/), v4a [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4a/7.2.1.4/), v4f3 [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f3/7.2.1.4/) |
| section 7.2.1.5 | pf3b [§7.2.1.5 Generating all set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf3b/7.2.1.5/), v4a [§7.2.1.5 Generating all set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4a/7.2.1.5/), v4f3 [§7.2.1.5 Generating all set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f3/7.2.1.5/) |
| section 7.2.1.6 | pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf4a/7.2.1.6/), v4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4a/7.2.1.6/), v4f4 [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f4/7.2.1.6/) |
| section 7.2.2 | pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf5b/7.2.2/), v4b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4b/7.2.2/), v4f5 [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f5/7.2.2/) |
| section 7.2.2.1 | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf5c/7.2.2.1/), v4b [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4b/7.2.2.1/), v4f5 [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f5/7.2.2.1/) |
| section 7.2.3 | not inventoried |
| section 7.4.1 | pf12a [§7.4.1 Components and traversal](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf12a/7.4.1/) |
| section 7.4.2 | not inventoried |
| section 7.4.3 | not inventoried |
| section 7.5.1 | pf14a [§7.5.1 Bipartite matching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf14a/7.5.1/), pf7a [§7.5.1 Bipartite matching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/7.5.1/), v4f7 [§7.5.1 Bipartite matching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f7/7.5.1/) |
| section 7.9 | not inventoried |
| theorem 5.1.2B | v3 [Theorem B](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v3/5.1.2/#thm-B) in §5.1.2 |
| theorem 5.3.4Z | v3 [Theorem Z](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v3/5.3.4/#thm-Z) in §5.3.4 |
| theorem 7.1.1K | pf0b [Theorem K](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf0b/7.1.1/#thm-K) in §7.1.1, v4a [Theorem K](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4a/7.1.1/#thm-K) in §7.1.1 |
| theorem 7.5.1L | not inventoried |
| theorem 7.5.1M | not inventoried |

Knuth cites by section number, not by edition; every inventoried edition carrying the number is offered.

## Cited from

| Section | Reference as printed |
|---|---|
| pf0a [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf0a/7/) | section 7.2.2.2 |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf5c/7.2.2.1/) | algorithm 7.2.2.2C |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf5c/7.2.2.1/) | algorithm 7.2.2.2D |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf5c/7.2.2.1/) | section 7.2.2.2 |
| pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/7.2.2.3/) | algorithm 7.2.2.2C |
| pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/7.2.2.3/) | algorithm 7.2.2.2C' |
| pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/7.2.2.3/) | algorithm 7.2.2.2L |
| pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/7.2.2.3/) | algorithm 7.2.2.2S |
| pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/7.2.2.3/) | algorithm 7.2.2.2W |
| pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/7.2.2.3/) | section 7.2.2.2 |
| pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/7.2.2.3/) | theorem 7.2.2.2B |
| pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/7.2.2.3/) | theorem 7.2.2.2F |
| pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/7.2.2.3/) | theorem 7.2.2.2R |
| v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f7/7.2.2.3/) | algorithm 7.2.2.2C |
| v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f7/7.2.2.3/) | algorithm 7.2.2.2C' |
| v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f7/7.2.2.3/) | algorithm 7.2.2.2L |
| v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f7/7.2.2.3/) | algorithm 7.2.2.2S |
| v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f7/7.2.2.3/) | algorithm 7.2.2.2W |
| v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f7/7.2.2.3/) | section 7.2.2.2 |
| v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f7/7.2.2.3/) | theorem 7.2.2.2B |
| v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f7/7.2.2.3/) | theorem 7.2.2.2F |
| v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f7/7.2.2.3/) | theorem 7.2.2.2R |
| pf8a [§7.2.2.4 Hamiltonian paths and cycles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf8a/7.2.2.4/) | algorithm 7.2.2.2C |
| pf8a [§7.2.2.4 Hamiltonian paths and cycles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf8a/7.2.2.4/) | exercise 7.2.2.2-176 |
| pf8a [§7.2.2.4 Hamiltonian paths and cycles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf8a/7.2.2.4/) | exercise 7.2.2.2-517 |
| pf8a [§7.2.2.4 Hamiltonian paths and cycles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf8a/7.2.2.4/) | section 7.2.2.2 |
| pf9b [§7.2.2.8 A potpourri of puzzles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf9b/7.2.2.8/) | algorithm 7.2.2.2B |
| pf9b [§7.2.2.8 A potpourri of puzzles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf9b/7.2.2.8/) | exercise 7.2.2.2-125 |

[pf6a contents](@works/pf6a/#contents)
