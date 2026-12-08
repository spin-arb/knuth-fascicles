# ibwt-pointer-jumping-census

> Investigation research/verify/ibwt-pointer-jumping-census/ of the knuth-fascicles inventory: 7 recorded findings, 2 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/verify/ibwt-pointer-jumping-census/

Investigation `research/verify/ibwt-pointer-jumping-census/`.

# ibwt-pointer-jumping-census

- **Record**: [`research/verify/ibwt-pointer-jumping-census/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/verify/ibwt-pointer-jumping-census/)
- **Programme**: `reproduce-and-verify`
- **Log**: [`research/verify/ibwt-pointer-jumping-census/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/ibwt-pointer-jumping-census/README.md)
- **Data files**: 4

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/verify/ibwt-pointer-jumping-census/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/ibwt-pointer-jumping-census/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | Across the text layers of all 23 free drafts pinned in sources/registry.tsv and the 14 vendored errata files there is no pointer jumping, list ranking, Wyllie, Burrows-Wheeler, suffix array/tree, doubling along a successor chain, or rank/select on bit vectors; every 'doubling' hit is 7.2.2.2's reluctant-doubling restart schedule or doubled partition parts, every 'select' hit is ordinary English, and pf12a p.36's jump(v,u) is a depth difference. | [`research/verify/ibwt-pointer-jumping-census/data/census.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/ibwt-pointer-jumping-census/data/census.tsv); README.md attempt 1 — Assumes: absence in the pdftotext layer, not proven absence on the page; printed volumes (not free) unknown |
| [2](#finding-2) | observation | The free material nearest to LF decoding is: pf1a (90)/(91)/(93) with (62)'s byte-summing multiply (pp.11-12, 20-21); in-word O(1) ancestor-at-height-h jumps in the sideways heap, (136)-(137) p.33, used by Algorithm V (Schieber-Vishkin) pp.34-35 after a sequential preorder pass; permutation-with-inverse maintenance in pf2b exercise 17 p.28 (answer p.41) and answer 85 p.52 (rank a permutation in O(n) via its inverse); pf5b p.12's inverse list over an active prefix (sparse set); inverses of Benes-routed permutations, pf1a answer 62 p.82, and of byte/bit permutations by MOR, p.50. | README.md attempt 1; data/census.tsv rows for those pages — Assumes: pages are draft folios of the pinned files |
| [3](#finding-3) | unknown | Volume 1 Section 1.3.3's in-place inversion and cycle-following algorithms are not in any free pinned source: V1F1 (fasc1.ps.gz, folio 51) prints 1.3.3 only as a stub saying its MIX programs will be converted later. Lead 20's 'following or inverting a permutation along a subset of its domain' has no free Knuth treatment beyond pf5b's inverse list. | [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1-ps-gz) folio 51; README.md attempt 1 — Assumes: printed Volume 1 not consulted (not free) |
| [4](#finding-4) | operation | Exact branch-free in-word byte rank and select from pf1a: eq = (91) applied to x xor c*l; rank(x,c,i) = (((eq & bytes_below(i)) >> 7) * l mod 2^64) >> 56; select(x,c,k) = ((((93)(P, k*l)) >> 7) * l mod 2^64) >> 56 where P = ((eq >> 7) * l) mod 2^64 holds in-word prefix counts. about 9 and 18 word operations, one and two multiplies. Executed: 0 failures over all 256 c, every prefix and every k; (91) and (93) exhaustive over all byte pairs in sampled lanes. | [`research/verify/ibwt-pointer-jumping-census/tools/rank_select.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/ibwt-pointer-jumping-census/tools/rank_select.py); data/rank-select-run.txt — Assumes: composition ours, formulas Knuth's (renders pp.20-21); 64-bit words, byte alphabet; op counts on our restatement, speed not measured |
| [5](#finding-5) | observation | pf1a (90) (Mycroft) cannot be used to count zero bytes: on 200,000 random words with planted zeros its rightmost flag was always right (as printed) but its full flag set differed from the exact one on 1,022 words; a rank must use (91). | data/rank-select-run.txt — Assumes: planted-zero density 0.25 per byte; the rate depends on the input distribution |
| [6](#finding-6) | operation | Bridge (ours, not Knuth's): inverse BWT = LF with the word rank above plus per-word cumulative counts, then Wyllie list ranking (pointer jumping) of the LF successor list to the sentinel row; row i's first symbol F[i] goes to text position dist(i)-1 mod n. Reproduced 300 random texts, at most 9 rounds for n <= 401; n lg n work, lg n depth. | tools/rank_select.py ibwt_pointer_jumping; data/rank-select-run.txt — Assumes: illustrates depth versus work for mibz2's campaign; not a performance claim |
| [7](#finding-7) | observation | pf1a p.11 credits the first sideways-addition subroutine to Gillies and Miller in Wilkes, Wheeler and Gill's programming text; D. J. Wheeler there is the Wheeler of the Burrows-Wheeler transform, though the draft mentions no transform. | census.tsv: fasc1a.txt pdf 16 (folio 11) and index pdf 122 — Assumes: identity of persons from the index entry 'Wheeler, David John' |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/census.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/ibwt-pointer-jumping-census/tools/census.py)
- [`tools/rank_select.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/ibwt-pointer-jumping-census/tools/rank_select.py)
