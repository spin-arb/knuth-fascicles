# pf9b-ex40-pdi-counts

> Investigation research/open-questions/pf9b-ex40-pdi-counts/ of the knuth-fascicles inventory: 6 recorded findings, 2 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-156/research/open-questions/pf9b-ex40-pdi-counts/

Investigation `research/open-questions/pf9b-ex40-pdi-counts/`.

# pf9b-ex40-pdi-counts

- **Record**: [`research/open-questions/pf9b-ex40-pdi-counts/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/open-questions/pf9b-ex40-pdi-counts/)
- **Programme**: `open-questions`
- **Log**: [`research/open-questions/pf9b-ex40-pdi-counts/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/open-questions/pf9b-ex40-pdi-counts/LOG.md)
- **Data files**: 6

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/open-questions/pf9b-ex40-pdi-counts/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/open-questions/pf9b-ex40-pdi-counts/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | pf9b exercise 40 [HM46] (p.24; answer p.35) asks whether infinitely many orders m have exactly two, or more than two, radix-10 perfect digital invariants; answer 40 cites empirical results to m <= 180 (and Schwartz 1970). The free record now reaches further: Knuth's own table lists every solution for m <= 172 (2015), and OEIS A262094 lists the trivial-only orders to m = 270 (20 terms 174..270 added by Zhao Hui Du, 13 Apr 2026) | LOG.md (literature table, sha256 pins); fasc9b.ps.gz pp.24, 35 — Assumes: A262094's search range beyond 172 is not stated in the entry; read from its history thread: provisional |
| [2](#finding-2) | observation | OEIS A262094's first term a(1) = 1 contradicts its definition (orders whose only perfect digital invariants are 0 and 1): order 1 has the ten solutions 0..9 (A255668(1) = 10; A003321(1) = 2; Knuth's table). Its terms a(2)..a(34) equal exactly the 33 trivial-only orders of Knuth's table for 1 <= m <= 172 | LOG.md; recounted from perfect_digital_invariants.txt (sha256 858ec910...) — Assumes: no unstated convention admitting m = 1 was found; any OEIS correction is an outward action |
| [3](#finding-3) | operation | Radix-10 perfect digital invariants of order m by an independent multiset search: choose multiplicities n9..n0 of the m+1 digits; with digits > d fixed (power sum S) and r slots left, x lies in [S, S + r*d^m]; digits on which both ends agree are forced, give lower and upper bounds on n_d, and are added to the lower bound until stable. Base-1e9 limbs, no bignum library. m = 120 takes about 4 minutes on one core; time grows about as m^7.6 | tools/pdi.c (sha256 6704265...); data/phase-a-times.tsv — Assumes: single-core timings on this host; top-level split by n9 mod k for parallel slices |
| [4](#finding-4) | oracle | Knuth's perfect_digital_invariants.txt (sha256 858ec910...) is reproduced exactly, solution by solution, for every order 1 <= m <= 120 by the independent search | data/phase-a-comparison.tsv (120 of 120 agree); data/phase-a-solutions.txt — Assumes: Knuth's program was not run; agreement is between two independent methods |
| [5](#finding-5) | observation | Order m = 173 has exactly six radix-10 perfect digital invariants: 0, 1 and four nontrivial 167-digit numbers beginning 14559128..., 18198910..., 21838692..., 24265214...; order m = 174 has only 0 and 1 (agreeing with OEIS A262094). Both are beyond Knuth's published table (m <= 172) | data/phase-b-173.txt (sha256 117c5642...); data/phase-b-174.txt (sha256 ae69a289...); every solution re-checked by direct big-integer evaluation — Assumes: complete search by tools/pdi.c (one implementation; a second independent program has not re-run these two orders) |
| [6](#finding-6) | observation | Trivial-only orders (A262094, with a(1) excluded) per 45-order block from 1 to 270: 10, 7, 5, 12, 12, 7. The free data show no thinning of orders with exactly two solutions, which is the computational side of answer 40's 'mild support' for exercise 40(a) | OEIS A262094 rev #25; Knuth's table for m <= 172; LOG.md — Assumes: counts, not a proof or a density estimate; A262094's range past 172 provisional |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/compare.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/open-questions/pf9b-ex40-pdi-counts/tools/compare.py)
- [`tools/pdi.c`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/open-questions/pf9b-ex40-pdi-counts/tools/pdi.c)
