# pf7a-tractable-csp

> Investigation research/inventory/pf7a-tractable-csp/ of the knuth-fascicles inventory: 6 recorded findings, 4 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-173/research/inventory/pf7a-tractable-csp/

Investigation `research/inventory/pf7a-tractable-csp/`.

# pf7a-tractable-csp

- **Record**: [`research/inventory/pf7a-tractable-csp/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/inventory/pf7a-tractable-csp/)
- **Programme**: `fascicle-inventory`
- **Log**: [`research/inventory/pf7a-tractable-csp/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf7a-tractable-csp/LOG.md)
- **Data files**: 2

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Records that cite it

Concepts: [Clone of operations (and relational clone)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-173/concepts/clone-of-operations/), [Connected row convex (CRC) constraint](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-173/concepts/connected-row-convex-constraint/), [Implicational (0/1/all) constraint](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-173/concepts/implicational-constraint/), [Indicator problem I_k(Gamma)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-173/concepts/csp-indicator-problem/), [Lemma 7.2.2.3M (Maltsev seeds: equal forkings suffice)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-173/concepts/lemma-7-2-2-3m/), [Lemma 7.2.2.3N (NU seeds: equal (k-1)-wise projections suffice)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-173/concepts/lemma-7-2-2-3n/), [Maltsev operation (and Maltsev stubs)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-173/concepts/maltsev-operation/), [Max-closed constraint](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-173/concepts/max-closed-constraint/), [Polarity and Galois connection](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-173/concepts/galois-connection/), [Polymorphism of a relation (or of a CSP)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-173/concepts/csp-polymorphism/), [Potent set of relations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-173/concepts/potent-relation-set/), [Theorem 7.2.2.3D (the CSP dichotomy theorem)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-173/concepts/theorem-7-2-2-3d/), [Theorem 7.2.2.3I (implicational CSPs are solvable in linear time)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-173/concepts/theorem-7-2-2-3i/), [Theorem 7.2.2.3P (closed sets of a polarity correspond)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-173/concepts/theorem-7-2-2-3p/).

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/inventory/pf7a-tractable-csp/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf7a-tractable-csp/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | pf7a 7.2.2.3 pp.79-106 (tractable CSP families through visiting all solutions) had no concept record; 21 records now cover it: implicational, max-closed and CRC constraints, path consistency, polymorphisms, the indicator problem, potent relation sets, polarities/Galois connections, clones, near-unanimity and Maltsev operations, Theorems 7.2.2.3I, R, F, P, D, Lemmas R, N, M and Algorithms N and V; the pf7a unit now lists 37 defined and 9 used concepts | [`inventory/concepts/`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/) (declared paths); [`inventory/units/pf7a/7.2.2.3.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/pf7a/7.2.2.3.toml); [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-173/sources/#src-fasc7a-ps-gz) pp.79-106 — Assumes: pf7a page numbers in this range; Volume 4 Fascicle 7 printing not read (only its errata) |
| [2](#finding-2) | operation | 114 printed values or statements on pp.80-105 recomputed: 73 in data/checks-run.txt (polymorphism counts of OR to k=5, of x<=y (Dedekind to k=4), ternary OR 38, S_{0,2,3} 9, M 20, I_4 17, G 126760 with 4 LWNU, Z's k 4^(4^(k-1)-3^(k-1)) for k<=3 and no LWNU, gadgets (153) (155) (156) (157) (160), potency of S and the ternary shortcut, essential arity 5, the 3x5 polarity's 7+7 closed sets, the clone of x+2y, P_{10,10}=261820760, Q_{10,10}=8787513806478134, CRC<=>median-closed) and 41 in data/stubs-run.txt (the 108-tuple R and its stubs, the radix-4 pi seeds, P of Fig.120 and P') | [`research/inventory/pf7a-tractable-csp/data/checks-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf7a-tractable-csp/data/checks-run.txt); [`research/inventory/pf7a-tractable-csp/data/stubs-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf7a-tractable-csp/data/stubs-run.txt) — Assumes: R of p.100 read from our pdftotext rendering (108 tuples parsed, count matches print) |
| [3](#finding-3) | observation | Max-closed binary relations on an m x n chain domain are counted by poly-Bernoulli numbers B_m^(-n) = sum_j (j!)^2 S(m+1,j+1) S(n+1,j+1): brute force agrees for all m,n <= 4 and the formula gives pf7a p.85's 8,787,513,806,478,134 at 10x10 (answer 386 names A099594, A272644) | data/checks-run.txt |
| [4](#finding-4) | observation | Implicational binary relations on m x n: 1 + (2^m-1)(2^n-1) + sum_k C(m,k)C(n,k)k! + sum_{i,j>=2} C(m,i)C(n,j)ij, brute-force verified to 4x4 and giving 261,820,760 at 10x10 (pf7a p.85) | data/checks-run.txt — Assumes: Knuth's definition with \|A\|<=1 or \|B\|<=1 counted as complete and the empty relation included |
| [5](#finding-5) | counterexample | The 9-tuple Maltsev stub (202) printed in pf7a p.105 generates P_3 but lacks four of its forkings ((5,2,3), (5,3,2), (6,0,3), (6,3,0)), so it is not a Maltsev stub as defined on p.104; Knuth's replacement for Volume 4 Fascicle 7 (err4f7.textxt:63, 26.09.04) adds 300033003 and 302103233 and has every forking: independent confirmation of that erratum | data/stubs-run.txt; sources/knuth/errata/err4f7.textxt — Assumes: P = closure of (201) under bitwise parity is Fig.120's relation (64 tuples, all quoted members present) |
| [6](#finding-6) | observation | Two summaries in inventory/errata/err4f7.textxt/p1-112.tsv misdescribe their targets: row err4f7.textxt:51 places eq. (140) 'on max-closed constraints' but (140) is in Theorem I's proof (implicational constraints, pf7a p.82); row err4f7.textxt:63 calls the replacement (202) tuples 'ternary' but they are over {0,1,2,3} | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-173/sources/#src-fasc7a-ps-gz) p.82, p.105; sources/knuth/errata/err4f7.textxt — Assumes: not edited here (errata records are outside this investigation's paths) |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/checks.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf7a-tractable-csp/tools/checks.py)
- [`tools/polycount.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf7a-tractable-csp/tools/polycount.py)
- [`tools/records.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf7a-tractable-csp/tools/records.py)
- [`tools/stubs.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf7a-tractable-csp/tools/stubs.py)
