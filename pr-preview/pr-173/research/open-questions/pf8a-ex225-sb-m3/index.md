# pf8a-ex225-sb-m3

> Investigation research/open-questions/pf8a-ex225-sb-m3/ of the knuth-fascicles inventory: 6 recorded findings, 6 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-173/research/open-questions/pf8a-ex225-sb-m3/

Investigation `research/open-questions/pf8a-ex225-sb-m3/`.

# pf8a-ex225-sb-m3

- **Record**: [`research/open-questions/pf8a-ex225-sb-m3/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/open-questions/pf8a-ex225-sb-m3/)
- **Programme**: `open-questions`
- **Log**: [`research/open-questions/pf8a-ex225-sb-m3/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/open-questions/pf8a-ex225-sb-m3/LOG.md)
- **Data files**: 27

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/open-questions/pf8a-ex225-sb-m3/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/open-questions/pf8a-ex225-sb-m3/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | pf8a exercise 225 [46] (p.63; answer p.109) asks for a Hamiltonian cycle of SB(m,3) for every m > 1; answer 225 extends the request to SB(m,n) for m > 1 and odd n > 2. Exercise 223(f) counts 2, 12, 88, 7510, 675714, 459086712 cycles for m = 2..7; exercise 224 (solution by Shisheng Li) excludes m mod 4 = 3 with n even | fasc8a.ps.gz (sha256 edf5e819...) pp.63, 109 — Assumes: page folios from a Ghostscript rendering, agreeing with inventory/units/pf8a/7.2.2.4.exercises.tsv |
| [2](#finding-2) | oracle | Exhaustive enumeration of all 2^(m^2) bump sets reproduces exercise 223(f)'s counts 2, 12, 88, 7510 for m = 2..5 | tools/count.c; data/exhaustive-counts-m2-5.txt — Assumes: the walk-from-000 test is complete for a successor that is injective, which every bump set gives |
| [3](#finding-3) | observation | A free source claims exercise 225 solved: a sciencejournal.ai study (bundle sha256:1ad340cc...6bb8, published 6 Oct 2026, written by an AI agent, Omer Liran contributor) gives an explicit rule (K = floor(m/2), k = K+1; (y,z) saves when y >= k and z < k, or y = 0 and z != 0, or z = 1 and y >= 2, except that for odd m >= 7 the pairs (y,1) with y >= k+1 bump; all else bumps) and a Lean 4 proof that it is a Hamiltonian cycle of SB(m,3) for every m >= 2 | LOG.md (literature table; paper.md, proofs/SB3.lean, code/check_cycles.c fetched by digest and hash-checked) — Assumes: the Lean proof was read, not re-run here (toolchain unpacking refused: incident 2026-12-08T023500Z-5aa6d6); the site's checks are automated model outputs; no human review reported |
| [4](#finding-4) | operation | Independent simulation of that rule: from 000, all m^3 vertices visited and back at 000 after m^3 steps, for every m in 2..500 and 58 sampled m up to 2001; without the odd-m exception it fails for every odd m from 7 to 29 | tools/rule.c (sha256 02cfcbc0...); tools/rule-no-exception.c; data/rule-m2-500.tsv; data/rule-sampled-505-2001.tsv — Assumes: computational evidence over a finite range; the all-m claim rests on the study's proof |
| [5](#finding-5) | observation | Shisheng Li (arXiv:2605.09489 v1, 10 May 2026) proves exercise 224 and, by its abstract, cites a 10 April 2026 draft whose hint claimed SB(m,n) Hamiltonian for all m > 3 and n > 2; the pinned 8 May draft's answer 225 says odd n > 2 | arXiv abstract page (read 2026-12-08); fasc8a.ps.gz p.109 — Assumes: the April draft is not pinned here; its wording is as Li reports it: provisional |
| [6](#finding-6) | conjecture | SB(m,n) appears Hamiltonian for all m > 1, n > 2 except m mod 4 = 3 with n even: local search found verified cycles for n = 4 (m = 2, 4, 5, 6, 8, 9), n = 5 (m = 2..7, 9), n = 6 (m = 2, 4, 5), n = 7 (m = 2..5), n = 9 (m = 3, 4), n = 11 (m = 3), and stalled at exactly two cycles for the excluded (3,4), (7,4), (3,6). So answer 225's restriction to odd n is stronger than exercise 224 requires | tools/anneal.c; tools/verify_set.py; data/bump-sets/; data/bump-sets-verified.tsv (23 of 23) — Assumes: finite small range; (8,5) and (6,7) not found within the budget (not evidence against); n = 2 fails for m > 2 (exercise 223(c)) and is outside the pattern |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/anneal.c`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/open-questions/pf8a-ex225-sb-m3/tools/anneal.c)
- [`tools/count.c`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/open-questions/pf8a-ex225-sb-m3/tools/count.c)
- [`tools/join.c`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/open-questions/pf8a-ex225-sb-m3/tools/join.c)
- [`tools/rule-no-exception.c`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/open-questions/pf8a-ex225-sb-m3/tools/rule-no-exception.c)
- [`tools/rule.c`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/open-questions/pf8a-ex225-sb-m3/tools/rule.c)
- [`tools/verify_set.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/open-questions/pf8a-ex225-sb-m3/tools/verify_set.py)
