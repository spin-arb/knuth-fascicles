# pf8a-knight-tours-4x8

> Investigation research/verify/pf8a-knight-tours-4x8/ of the knuth-fascicles inventory: 3 recorded findings, 4 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/research/verify/pf8a-knight-tours-4x8/

Investigation `research/verify/pf8a-knight-tours-4x8/`.

# pf8a-knight-tours-4x8

- **Record**: [`research/verify/pf8a-knight-tours-4x8/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/verify/pf8a-knight-tours-4x8/)
- **Programme**: `reproduce-and-verify`
- **Log**: [`research/verify/pf8a-knight-tours-4x8/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf8a-knight-tours-4x8/README.md)
- **Data files**: 4

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/verify/pf8a-knight-tours-4x8/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf8a-knight-tours-4x8/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | pf8a answer 37 (p.77) agrees in full with two independent enumerations: 62,176 directed 4 x 8 knight's tours, from row-1 cells 1-4 respectively 7630, 2740, 2066, 3108 (mirrored across the board), none from rows 2-3, none closed; 1904 tours whose tour permutation is a single 32-cycle; maximum 12 cycles, reached by exactly two tours related by reversal plus 180-degree rotation, one of which is answer 36(ii)'s drawn tour. | [`research/verify/pf8a-knight-tours-4x8/data/m1-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf8a-knight-tours-4x8/data/m1-output.txt); [`research/verify/pf8a-knight-tours-4x8/data/m2-compare.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf8a-knight-tours-4x8/data/m2-compare.txt); fasc8a.ps.gz pp.51, 77 (sha256 edf5e819...) — Assumes: a sloka is representable iff s_k = s_(t_k) with syllables written row-major, so distinct syllables = cycles of k -> t_k (reading of exercise 36); cells numbered row-major from the top-left |
| [2](#finding-2) | observation | The number of distinct sloka syllables that 4 x 8 knight's tours admit is distributed 1904, 7964, 14486, 16050, 12134, 6096, 2386, 882, 194, 62, 16, 2 for 1..12 cycles (total 62,176); the draft states only the two extremes. | [`research/verify/pf8a-knight-tours-4x8/data/m2-compare.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf8a-knight-tours-4x8/data/m2-compare.txt) — Assumes: same permutation reading as above |
| [3](#finding-3) | observation | OEIS A123935 (revision 10) gives a(8) = 62176 for directed Hamiltonian paths on the 4 x n knight graph, matching pf8a answer 37 and fixing that the count is of directed tours; the knights-tour concept record has no OEIS facet yet, so A123935 is a candidate facet. | [`research/verify/pf8a-knight-tours-4x8/data/oeis-pin.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf8a-knight-tours-4x8/data/oeis-pin.tsv) — Assumes: directed paths = tours counted by starting cell |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf8a-knight-tours-4x8/tools/README.md)
- [`tools/compare.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf8a-knight-tours-4x8/tools/compare.py)
- [`tools/tours.c`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf8a-knight-tours-4x8/tools/tours.c)
- [`tools/tours_m2.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf8a-knight-tours-4x8/tools/tours_m2.py)
