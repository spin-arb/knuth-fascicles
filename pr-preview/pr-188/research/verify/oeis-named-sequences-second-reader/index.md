# oeis-named-sequences-second-reader: second reading of the OEIS facets of #87

> Investigation research/verify/oeis-named-sequences-second-reader/ of the knuth-fascicles inventory: 3 recorded findings, 3 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/research/verify/oeis-named-sequences-second-reader/

Investigation `research/verify/oeis-named-sequences-second-reader/`.

# oeis-named-sequences-second-reader: second reading of the OEIS facets of #87

- **Record**: [`research/verify/oeis-named-sequences-second-reader/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/verify/oeis-named-sequences-second-reader/)
- **Programme**: `reproduce-and-verify`
- **Log**: [`research/verify/oeis-named-sequences-second-reader/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/oeis-named-sequences-second-reader/README.md)
- **Data files**: 32

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/verify/oeis-named-sequences-second-reader/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/oeis-named-sequences-second-reader/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | A blind second reading reproduces #87 in full: same 35 candidate records, the same sequence/example-data class for all 35, all 7 OEIS facets (terms, offsets, match strength) and all "no entry found" verdicts; no record needed a change | data/blind-verdicts.tsv; data/facet-recheck.tsv; data/oeis-pins.tsv |
| [2](#finding-2) | observation | The n = 4 minimum-memory class distribution 2, 2, 5, 20, 34, 70, 69, 20 (Cm = 0..7) is not in OEIS (not searched by #87) | data/oeis/cm4cls.json (empty result, 2026-12-07) |
| [3](#finding-3) | observation | OEIS /search?fmt=json returns the 4-byte body null for no results and HTTP 429 when throttling; id:A###### and a matching term search return byte-identical JSON | data/oeis-pins.tsv (sha256 74234e98...; krom.json = id-A109457.json) |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/candidates.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/oeis-named-sequences-second-reader/tools/candidates.py)
- [`tools/compare.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/oeis-named-sequences-second-reader/tools/compare.py)
- [`tools/fetch.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/oeis-named-sequences-second-reader/tools/fetch.py)
