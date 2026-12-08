# pf2a-debruijn-computed

> Investigation research/verify/pf2a-debruijn-computed/ of the knuth-fascicles inventory: 4 recorded findings, 6 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/research/verify/pf2a-debruijn-computed/

Investigation `research/verify/pf2a-debruijn-computed/`.

# pf2a-debruijn-computed

- **Record**: [`research/verify/pf2a-debruijn-computed/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/verify/pf2a-debruijn-computed/)
- **Programme**: `reproduce-and-verify`
- **Log**: [`research/verify/pf2a-debruijn-computed/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf2a-debruijn-computed/README.md)
- **Data files**: 10

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Records that cite it

Concepts: [Algorithm 7.2.1.1A (Almost-linear bit-shift generation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/concepts/algorithm-7-2-1-1a/), [Algorithm 7.2.1.1D (Doubly recursive de Bruijn cycle generation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/concepts/algorithm-7-2-1-1d/), [Algorithm 7.2.1.1F (Prime and preprime string generation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/concepts/algorithm-7-2-1-1f/), [Algorithm 7.2.1.1R (Recursive de Bruijn cycle generation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/concepts/algorithm-7-2-1-1r/), [Algorithm 7.2.1.1S (Generic shift register generation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/concepts/algorithm-7-2-1-1s/), [de Bruijn cycle](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/concepts/de-bruijn-cycle/), [Prime string](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/concepts/prime-string/).

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/verify/pf2a-debruijn-computed/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf2a-debruijn-computed/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | An independent computation reproduces every computed claim of pre-fascicle 2a's 7.2.1.1 de Bruijn and prime-string material tested (15 of 15 record items agree): all thirty Table 1 entries by literal Algorithm A runs and by the multiplicative order of x over GF(2), each printed entry the smallest, n = 22's draft pair (1, 7) not primitive (262141 visits) with s = 1 primitive as err4f2.textxt:27 says, and exactly eight pairs (s < t, s + t < 32) for n = 32 as p.23 says, each also run to 2^32 distinct visits; exercise 104's 1274 primes and 4483 nonprimes among the 5757 SGB words with abaca and rutty; answer 96's coroutine counts and err4f2.textxt:105's worst case of 2 floor(lg n) + 2 nu(n) - 3 activations, attained in all 40 (m, n) tried; the m!^(m^(n-1))/m^n cycle count; answer 95(a); (54), (55), (59), (60) and answers 102-107. | [`research/verify/pf2a-debruijn-computed/{README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf2a-debruijn-computed/{README.md),data/verdicts.tsv} — Assumes: pinned fasc2a.ps.gz (sha256 461aa5bc...) and Knuth's sgb-words.txt (sha256 52a04f4f...); ranges as stated in the README |
| [2](#finding-2) | observation | Table 1's 'smallest' (pf2a p.23) is lexicographic in (s, t): for n = 32 the eight primitive pairs are (1,27) (3,13) (5,7) (5,18) (6,21) (7,10) (7,19) (13,15), so (1, 27) is least by s but (5, 7) has the least s + t. | [`research/verify/pf2a-debruijn-computed/data/prim-output.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf2a-debruijn-computed/data/prim-output.tsv) — Assumes: pairs counted with s < t and s + t < n (h = s + t is a buffer offset) |
| [3](#finding-3) | observation | The draft's worst-case activation bound in answer 96(b) (floor(lg n) + nu(n) + 1 when r > 1) is exceeded by the R&D family itself: m = 2, n = 7 needs 7 activations for one top-level digit; err4f2.textxt:105's 2 floor(lg n) + 2 nu(n) - 3 is attained exactly for every (m, n) tried (m = 2..7). | [`research/verify/pf2a-debruijn-computed/data/rd-output.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf2a-debruijn-computed/data/rd-output.tsv) — Assumes: family per err4f2.textxt:42; an activation = one resumption of any coroutine, the top-level one included |
| [4](#finding-4) | observation | Algorithm S (pf2a p.22) never consults f on its last window, so the number of f that make Algorithm S visit all m^n tuples is m times m!^(m^(n-1))/m^n (checked for eight small (m, n)); the printed count is the number of cycles, i.e. of f whose last value also closes the cycle, which is how p.22 states it ('corresponds to a cycle'). | [`research/verify/pf2a-debruijn-computed/data/misc-output.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf2a-debruijn-computed/data/misc-output.tsv) (count) |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/alg_a.c`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf2a-debruijn-computed/tools/alg_a.c)
- [`tools/ex104.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf2a-debruijn-computed/tools/ex104.py)
- [`tools/minimal_sim.sh`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf2a-debruijn-computed/tools/minimal_sim.sh)
- [`tools/misc.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf2a-debruijn-computed/tools/misc.py)
- [`tools/prim.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf2a-debruijn-computed/tools/prim.py)
- [`tools/rd.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf2a-debruijn-computed/tools/rd.py)
