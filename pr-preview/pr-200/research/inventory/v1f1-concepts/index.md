# v1f1-concepts

> Investigation research/inventory/v1f1-concepts/ of the knuth-fascicles inventory: 7 recorded findings, 6 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/research/inventory/v1f1-concepts/

Investigation `research/inventory/v1f1-concepts/`.

# v1f1-concepts

- **Record**: [`research/inventory/v1f1-concepts/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/inventory/v1f1-concepts/)
- **Programme**: `fascicle-inventory`
- **Log**: [`research/inventory/v1f1-concepts/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v1f1-concepts/LOG.md)
- **Data files**: 1

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Records that cite it

Concepts: [Algorithm 1.3.2´E (Date of Easter)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/algorithm-1-3-2e/), [Algorithm 1.3.2´P (Print table of 500 primes)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/algorithm-1-3-2p/), [Coroutine](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/coroutine/), [MMIX (Knuth's 64-bit RISC computer)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/mmix-computer/), [MMIX running-time model (mems and oops)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/mmix-timing-model/), [The MMIX simulator written in MMIX (Section 1.4.3´)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/mmix-simulator/).

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/inventory/v1f1-concepts/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v1f1-concepts/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | Volume 1 Fascicle 1 defines 11 concepts that had no record (MMIX machine, timing model, trips and traps, register stack, MMIXAL, Algorithms 1.3.2´P and 1.3.2´E, subroutine, coroutine, interpretive routine, the MMIX-in-MMIX simulator); records written with located content, relations and provisional MSC2020 facets, and all eight v1f1 units now carry defines/uses | [`inventory/concepts/*.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/*.toml) (declared paths); [`inventory/units/v1f1/`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/v1f1/); [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc1-ps-gz) pp.2-93 — Assumes: the 2004 draft's text stands for the fascicle (pagination agreement shown in research/inventory/v1f1-mmix-draft) |
| [2](#finding-2) | observation | All printed values tested were recomputed exactly: Algorithm P's 9538 divisions and table end points, Program P's 641543 and 124559 oops, the rC value 12840 mems + 766097 oops, the coroutine translation example, and every number in answer 33 on the Easter rule (10317; 10108+19k; 5,700,000; 220400, 27550, 42000; multiples of 25) | [`research/inventory/v1f1-concepts/data/checks-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v1f1-concepts/data/checks-run.txt) — Assumes: Table 1 costs read from p.20 and p.22 (TRAP 5, DIV 60, loads and stores mu + 1, mispredicted branch 3) |
| [3](#finding-3) | observation | Program P's printed per-part mems (10036 for P1-P8, 2804 for P9-P11, p.37) differ by one from Table 1's rule (10037 and 2803); the oops and the total 12840 agree; err1f1 has no erratum for them | [`research/inventory/v1f1-concepts/data/checks-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v1f1-concepts/data/checks-run.txt); [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc1-ps-gz) p.37; [`inventory/errata/err1f1.textxt/pii-51.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/errata/err1f1.textxt/pii-51.tsv) — Assumes: our line-count model of Program P; later printings unseen |
| [4](#finding-4) | observation | The p.76 rC total 766097 oops equals the two printed Program P oops figures less 5, the cost of the final TRAP 0,Halt,0 | [`research/inventory/v1f1-concepts/data/checks-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v1f1-concepts/data/checks-run.txt) — Assumes: provisional explanation: the simulator stops before charging the halting trap |
| [5](#finding-5) | observation | Text-layer flattening of superscripts: SAVE's final octabyte reads '256rG + rA' in the extracted text but is 2^56 rG + rA on the rendered p.92; Greek ring offsets on p.79 extract as ligature glyphs | [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc1-ps-gz) pp.79, 92 (renders) |
| [6](#finding-6) | lead | Wikidata and Wikipedia facets for the 11 new records (MMIX, coroutine, subroutine, interpreter, computus, assembly language) were not recorded: the APIs returned no JSON here | none |
| [7](#finding-7) | lead | inventory/vocabularies/msc2020/codes.tsv needs regenerating for codes first used here (68N15, 68N19, 68N20, 68N01, 68N25, 68M01, 68M20, 11Y11, 11A41, 01A40) | [`inventory/concepts/`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/) (this investigation's records) — Assumes: codes checked in the pinned file |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/coro.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v1f1-concepts/tools/coro.py)
- [`tools/easter.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v1f1-concepts/tools/easter.py)
- [`tools/misc.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v1f1-concepts/tools/misc.py)
- [`tools/progp.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v1f1-concepts/tools/progp.py)
- [`tools/progp_part1.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v1f1-concepts/tools/progp_part1.py)
- [`tools/progp_part2.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v1f1-concepts/tools/progp_part2.py)
