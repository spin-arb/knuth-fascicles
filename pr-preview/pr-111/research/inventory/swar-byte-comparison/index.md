# swar-byte-comparison

> Investigation research/inventory/swar-byte-comparison/ of the knuth-fascicles inventory: 6 recorded findings, 1 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/research/inventory/swar-byte-comparison/

Investigation `research/inventory/swar-byte-comparison/`.

# swar-byte-comparison

- **Record**: [`research/inventory/swar-byte-comparison/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/inventory/swar-byte-comparison/)
- **Programme**: `fascicle-inventory`
- **Log**: [`research/inventory/swar-byte-comparison/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/swar-byte-comparison/LOG.md)
- **Data files**: 1

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Records that cite it

Concepts: [Bytewise comparison (SWAR less-than flags)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/concepts/bytewise-comparison/), [SWAR: SIMD within a register](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/concepts/swar/).

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/inventory/swar-byte-comparison/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/swar-byte-comparison/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | counterexample | pf1a answer 94's general clause (for any constant l, (90) flags byte j iff (x_j...x0)_256 < (l_j...l0)_256 and x_j < 128) is false: L = 128*l, x = 0 gives t = #0000000000000080; L = 129, x = 0 gives t = 0; 1069531136 field mismatches over all two-byte x and L. | [`research/inventory/swar-byte-comparison/data/swar-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/swar-byte-comparison/data/swar-run.txt) (tools/swar.py) — Assumes: clause read from a 150 dpi render of pf1a p.86; the 2011 printed Volume 4A answer is not freely available, so whether it repeats the clause is unknown |
| [2](#finding-2) | theorem | Ours: h & (x - L) & ~x flags field j iff x_j < 2^(b-1) and 0 < (L - x) mod 2^(b(j+1)) taken as L_j - X_j lies in (0, 2^(b-1) 2^(bj)]; Knuth's clause is exact for all x iff every l_j < 2^(b-1) or l_j = 2^(b-1) with lower L zero; the existence test is exact iff every l_j <= 2^(b-1) (p.21's c <= 128 is sharp). | [`research/inventory/swar-byte-comparison/data/swar-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/swar-byte-comparison/data/swar-run.txt); proof in [`inventory/concepts/bytewise-comparison.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/bytewise-comparison.toml) — Assumes: exhaustive only for (b,n) in {(3,3),(4,3),(8,2)}; the proof covers all b, n |
| [3](#finding-3) | errata-candidate | No admitted erratum corrects answer 94's general clause (err4f1.textxt, err4a.textxt, all4a-pre.ps.gz checked 2026-12-06). If the printed Volume 4A answer repeats it, it is a reportable error; reporting to Knuth is the owner's decision. | [`research/inventory/swar-byte-comparison/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/swar-byte-comparison/LOG.md) attempt 1 — Assumes: the printed answer's wording is unknown |
| [4](#finding-4) | observation | The Volume 4A change of 30 Jun 2016 replaces the draft's 8-step median (93) by Juffa's 6-step average-based formula and rewrites answers 96 and 98; both generations execute exactly. | [all4a-pre.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/sources/#src-all4a-pre-ps-gz) pp.10, 26-27; data/swar-run.txt |
| [5](#finding-5) | derivation | Ours, for (90) with L = l: P[leftmost flag != leftmost zero] for n uniform radix-R digits = sum_{i=0}^{n-2} R^-2 ((R-1)/R)^i (eight bytes: 1947384830818561/2^64 ~ 1.0557e-4), exactly the words whose leftmost zero digit has a 1 directly above it. | data/swar-run.txt (exhaustive (2,4),(3,4),(4,4),(2,8)) — Assumes: belongs in zero-byte-test.toml, held by fascicle-inventory--broadword-operative-readback at this time; left here for that record's owner or a later reader |
| [6](#finding-6) | next | MSC/CCS/Wikidata facets for bytewise-comparison (adding an MSC code needs inventory/vocabularies/msc2020/codes.tsv regenerated, outside this hold); exercises 99-104 (mixed-radix, BCD, mod-5 polynomial, date validation) executed the same way; a second reader for the derived theorem. | [`inventory/concepts/bytewise-comparison.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/bytewise-comparison.toml) |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/swar.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/swar-byte-comparison/tools/swar.py)
