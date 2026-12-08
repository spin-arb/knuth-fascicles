# open-questions--pf8a-ex225-sb-m3

Investigation log (append-only). Claim: `open-questions--pf8a-ex225-sb-m3`, mechanism `oq:pf8a:ex-225`.

## The located question (restated, not transcribed)

pf8a (`fasc8a.ps.gz`, sha256 edf5e819…0d4432e, dated 8 May 2026), Section 7.2.2.4, exercises 223-225 on p.63, answers on p.109 (the draft's own folios; PDF pages 69 and 115 of a Ghostscript 10.02.1 pdfwrite rendering; agreeing with inventory/units/pf8a/7.2.2.4.exercises.tsv). SB(m,n) ("shift and save or bump") is the digraph on m-ary n-tuples with arcs x1x2...xn -> x2...xn x1 and x1x2...xn -> x2...xn (x1+1 mod m). Exercise 223 (f) reports the number of Hamiltonian cycles of SB(m,3) for 2 <= m <= 7 as 2, 12, 88, 7510, 675714, 459086712 (by Algorithm B); 223 (e) shows a Hamiltonian cycle is determined by the set S of (n-1)-tuples y for which every arc x y -> y x is used (otherwise every x y -> y (x+1)); exercise 224 [M35] (solution by Shisheng Li) shows SB(m,n) has none when m mod 4 = 3 and n is even. Exercise 225 [46] asks for a Hamiltonian cycle of SB(m,3) for all m > 1; answer 225 only generalises it to SB(m,n) for all m > 1 and odd n > 2. Equivalently: an m-ary de Bruijn cycle of order 3 in which every symbol is the symbol three places earlier or that plus 1 (mod m).

## Frozen rule and budget (written 2026-12-08 ~04:35Z, before any search or computation)

- Evidence levels kept apart: (i) a located prior construction in the free literature that provably yields such cycles for all m (a proof, if found, is recorded as the author's, with its hypotheses); (ii) an explicit rule (a set S given by a formula in m) verified by direct simulation, for each m in a stated range, to give one cycle of length m^3: computational evidence, not proof; (iii) existence of some cycle for each m in a range, found by search; (iv) obstruction.
- Verification of any cycle is independent of how it was found: simulate the successor x1 y -> y (x1 + [y not in S]) from 000 for m^3 steps and require that all m^3 triples are visited and the walk returns to 000. Counts for m = 2..5 reproduced by exhaustive enumeration over S (2^(m^2) subsets, feasible to m = 5) must equal 223(f) before the checker is trusted.
- Literature: freely available sources only, pinned by URL and date (sha256 where a file is kept). A plausible attribution is not an established one. Anything outward (writing to Knuth, OEIS) is needs_louis.
- Budget: about 2.5 hours wall, 4 cores; the range for (ii)/(iii) is m <= 200 for rules (simulation is O(m^3)) and as far as the search reaches for (iii).

## Checker trusted first (frozen rule)

`tools/count.c` enumerates all 2^(m^2) sets S and walks each from 000: it gives 2, 12, 88, 7510 Hamiltonian cycles for m = 2, 3, 4, 5, equal to exercise 223(f) (`data/exhaustive-counts-m2-5.txt`; m = 5 in 14 s). The same walk (from 000, m^3 steps, all distinct, back at 000) is used by every later check.

## Literature status (free sources, fetched 2026-12-08 about 02:25-02:35Z)

| source | pin | what it establishes |
|---|---|---|
| sciencejournal.ai study "A simple successor rule gives a Hamiltonian cycle in Knuth's shift-and-save-or-bump digraph SB(m, 3) for every m > 1", bundle sha256:1ad340cc…6bb8, published 6 Oct 2026, version 1, not withdrawn (https://sciencejournal.ai/studies/sha256:1ad340cc60a3be28daaa0a4099af254a799d5d0d363a103e609dedc36a556bb8; API /api/v1/bundles/… fetched as JSON) | files fetched by digest and checked: paper.md 1db08f74…0964, proofs/SB3.lean dea7674d…e233 (1688 lines), code/check_cycles.c fe01c7ac…3664, references.json a8c5d10c…d7d; licence CC-BY-4.0, code MIT | an explicit bump rule for every m >= 2 (below) and a Lean 4 (v4.34.1, core library only) proof `SB.sb3_hamiltonian_cycle` that its walk from 000 is a Hamiltonian cycle of SB(m,3). Written by an AI agent (the paper's provenance: one model family did all the work; no person reviewed it before publication); Omer Liran lent the agent and is listed as contributor, not author. The site lists five automated checks (two "sound/passed", three "minor issues"); its verdicts are model outputs by the site's own statement |
| Shisheng Li, arXiv:2605.09489 v1 (10 May 2026), "SB(3,n) has no Hamiltonian cycle when n is even: a sign-of-permutation proof, with extension to all odd m ≡ 3 (mod 4)" | abstract page read 2026-12-08 | exercise 224's result (credited to Li in answer 224 of the pinned draft); by the abstract it cites the 10 April 2026 pf8a draft, whose hint for 225 (as the abstract reports it) claimed SB(m,n) Hamiltonian for all m > 3 and n > 2; the pinned 8 May draft restricts answer 225 to odd n > 2. The April draft is not pinned here: that wording is as Li reports it, provisional. The study above says Li also calls exercise 225 open |
| Gabric, Sawada, Williams, Wong, "A successor rule framework for constructing k-ary de Bruijn sequences and universal cycles" (IEEE Trans. Inf. Theory 66 (2020) 679-687; author copy https://www.cis.uoguelph.ca/~sawada/papers/kary-successor.pdf, sha256 711dd575…9b) and Sawada, Williams, Wong, "A simple shift rule for k-ary de Bruijn sequences" (Discrete Math. 340 (2017) 524-531; https://www.socs.uoguelph.ca/~sawada/papers/k-ary-Wong_DM.pdf, sha256 b087f066…72) | text extracted with pdftotext | the closest classical family: pure-cycling-register cycle joining. Their rules g1-g4 change the new symbol to values such as v or x+1 that are not confined to {x1, x1+1}, so none of them is a Hamiltonian cycle of SB(m,n) as stated. Read for the rules' form only; not a claim that no rule in the framework fits |

The rule, restated (K = floor(m/2), k = K+1): a pair (y,z) saves (xyz -> yzx) when y >= k and z < k, or y = 0 and z != 0, or z = 1 and y >= 2, except that for odd m >= 7 the pairs (y,1) with y >= k+1 bump; every other pair bumps (xyz -> yz(x+1)). Lean's `Bump` (SB3.lean line 41) and the C checker's `bump` say the same; read, not run.

Standing: the construction answers exercise 225 as posed if the Lean proof is sound. This investigation could not re-run the Lean kernel: unpacking the Lean toolchain was refused by this session's permission check (incident 2026-12-08T023500Z-5aa6d6). So the proof is recorded as the study's, kernel-checked by its authors and by the site's automated proof checks, and **not** independently re-checked here; the construction itself is independently verified below by simulation over a finite range.

## Independent verification of the rule (evidence level (ii))

`tools/rule.c` (sha256 02cfcbc0…3d33ff), written here from the restated rule, not from the study's code: for every m in 2..500 the walk from 000 visits all m^3 vertices and returns at step m^3 (`data/rule-m2-500.tsv`, 499 of 499). Sampled further (`data/rule-sampled-505-2001.tsv`): m = 505, 515, ..., 995 and 1023, 1024, 1025, 1499, 1500, 1999, 2000, 2001, all 58 pass (m = 2001: 8,012,006,001 vertices). Negative control `tools/rule-no-exception.c`: without the odd-m exception the walk is Hamiltonian for every even m and for m = 3, 5 but fails for every odd m from 7 to 29, so the check discriminates and the exception is needed.

## Beyond n = 3: answer 225's generalisation (evidence level (iii))

Answer 225 asks more generally for SB(m,n) with m > 1 and odd n > 2, and the study did not attempt it. `tools/anneal.c` searches bump sets over (n-1)-tuples by local search on the number of cycles of the successor (toggle one tuple; accept unless the count rises, with a cooling exception); any set reaching one cycle is re-checked by simulation and saved, and `tools/verify_set.py` re-checks every saved file independently. A pure cycle-joining greedy (`join` variant, not kept) failed for m >= 4: merging only, from the necklace cycles, is too rigid.

Results (`data/bump-sets/sb-M-N.txt`, re-checked in `data/bump-sets-verified.tsv`, 23 of 23 Hamiltonian):

| n | m with a Hamiltonian cycle found | not found within budget |
|---|---|---|
| 4 | 2, 4, 5, 6, 8, 9 | 3, 7 (excluded by exercise 224; the search stalls at two cycles, as the sign argument requires) |
| 5 | 2, 3, 4, 5, 6, 7, 9 | 8 (one 900 s run and two 600 s runs, seeds 11, 21, 23) |
| 6 | 2, 4, 5 | 3 (excluded by exercise 224; stalls at two cycles) |
| 7 | 2, 3, 4, 5 | 6 (one 900 s run; 279,936 vertices, slow per step) |
| 9 | 3, 4 | |
| 11 | 3 | |

Reading (computational evidence, not proof): every odd n tried is Hamiltonian for every m tried except two budget-limited cases, in line with answer 225's generalisation. More notably, **even n is Hamiltonian whenever m mod 4 != 3 in every case tried** (n = 4: m = 2, 4, 5, 6, 8, 9; n = 6: m = 2, 4, 5), so answer 225's restriction to odd n is stronger than exercise 224 requires: the data fit the conjecture "SB(m,n) is Hamiltonian for all m > 1 and n > 2 except when m mod 4 = 3 and n is even". Exercise 223(c)'s n = 2 exception (m > 2) shows small n can fail for other reasons; n = 2 is outside the conjecture. This is a pattern over a small finite range, recorded as conjecture.

## Budget

About 1 hour 40 minutes wall, four cores; within the frozen 2.5 hours. Nothing outward: writing to Knuth about the study or about the even-n data would be an outward action (needs_louis only if pursued).
