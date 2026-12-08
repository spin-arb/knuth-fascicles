# Investigation log

> Investigation research/inventory/v2-gcd-condensation/ of the knuth-fascicles inventory: 4 recorded findings, 2 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-116/research/inventory/v2-gcd-condensation/

Investigation `research/inventory/v2-gcd-condensation/`.

# Investigation log

- **Record**: [`research/inventory/v2-gcd-condensation/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/inventory/v2-gcd-condensation/)
- **Programme**: `fascicle-inventory`
- **Log**: [`research/inventory/v2-gcd-condensation/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-gcd-condensation/LOG.md)
- **Data files**: 0

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Records that cite it

Concepts: [Binary gcd algorithm](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-116/concepts/binary-gcd-algorithm/), [Greatest common divisor](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-116/concepts/greatest-common-divisor/).

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/inventory/v2-gcd-condensation/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-gcd-condensation/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | Apache Commons Numbers explicitly identifies its binary-gcd implementation as modified TAOCP 4.5.2 Algorithm B; the primary index locates B on p.338 but not its internal implementation details. | [apache-arithmetic-utils-509c72c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-116/sources/#src-apache-arithmetic-utils-509c72c) lines 39-41, 113-116; [2-appc.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-116/sources/#src-2-appc-ps-gz) — Assumes: secondary source identification; no reading of Knuth p.338 |
| [2](#finding-2) | operation | Negative-magnitude representation accommodates the signed minimum input; only the final gcd being 2^(w-1) causes nonnegative-result overflow. | [`inventory/concepts/binary-gcd-algorithm.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/binary-gcd-algorithm.toml); [apache-arithmetic-utils-509c72c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-116/sources/#src-apache-arithmetic-utils-509c72c) lines 68-108, 142-191 — Assumes: w=32 or 64; ordinary signed-word contract, not constant-time guarantee |
| [3](#finding-3) | observation | In odd subtraction the product of positive operands more than halves, yielding fewer than 2n iterations for n-bit inputs and O(n^2) bit operations under linear-time basic arithmetic. | [`inventory/concepts/binary-gcd-algorithm.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/binary-gcd-algorithm.toml); [`research/inventory/v2-gcd-condensation/tools/check_math.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-gcd-condensation/tools/check_math.py) — Assumes: independent mathematical derivation, provisional; not claimed as a Knuth statement |
| [4](#finding-4) | obstruction | Author-hosted HAC chapters are search-readable but raw PDF bytes could not be retrieved; no PDF digest or canonical content record was invented. | https://cacr.uwaterloo.ca/hac/about/chap14.pdf; [`research/inventory/v2-gcd-condensation/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-gcd-condensation/LOG.md) — Assumes: workspace HTTP 403 observed; source-byte pin remains unknown |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/build_records.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-gcd-condensation/tools/build_records.py)
- [`tools/check_math.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-gcd-condensation/tools/check_math.py)
