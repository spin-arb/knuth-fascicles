# oeis-named-sequences

> Investigation research/crosswalk/oeis-named-sequences/ of the knuth-fascicles inventory: 7 recorded findings, 4 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-133/research/crosswalk/oeis-named-sequences/

Investigation `research/crosswalk/oeis-named-sequences/`.

# oeis-named-sequences

- **Record**: [`research/crosswalk/oeis-named-sequences/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/crosswalk/oeis-named-sequences/)
- **Programme**: `classification-crosswalk`
- **Log**: [`research/crosswalk/oeis-named-sequences/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/oeis-named-sequences/LOG.md)
- **Data files**: 29

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Records that cite it

Concepts: [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-133/concepts/backtracking/), [Binary decision diagram (BDD)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-133/concepts/binary-decision-diagram/), [Krom clauses and Krom functions (2CNF)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-133/concepts/krom-function/), [Literal flushing and restarts in CDCL](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-133/concepts/sat-restarts/), [Monte Carlo estimation of backtrack cost](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-133/concepts/backtrack-cost-estimation/), [Tamari lattice of forests (and the associahedron)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-133/concepts/tamari-lattice/).

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/crosswalk/oeis-named-sequences/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/oeis-named-sequences/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | gap | D(0..21) = 1, 1, 2, 4, 5, 6, 10, ... (pf5c p.36) is not in OEIS as a contiguous run, nor its middle segment 5..53 | data/oeis/s-Dn.json, data/oeis/s-Dn-short.json (empty results) |
| [2](#finding-2) | gap | s(n), the full-adder count of sideways addition (pf0c eq. (28)), n = 1..20, is not in OEIS, nor its terms 2..34 | data/oeis/s-fulladder.json, data/oeis/s-fulladder-short.json (empty results) |
| [3](#finding-3) | gap | r(n) of exercise 48 (pf0c p.47), n = 1..16, is not in OEIS | data/oeis/s-rn.json (empty result) |
| [4](#finding-4) | gap | the n = 4 and n = 5 cost distributions of Tables 1-2 (classes and functions, C, L, D) are not in OEIS as rows | data/oeis/s-chain4-*.json, s-chain5-*.json, s-depth4-funcs.json (empty results) |
| [5](#finding-5) | gap | Bmin and Bmax of the n x n product base, n = 1..9 (computed in the repository), are not in OEIS | data/oeis/s-bmin.json, s-bmax.json (empty results) |
| [6](#finding-6) | observation | A182105's own references already cite pre-fascicle 6A eq. (97) and Fascicle 6 eq. (130), so the OEIS reverse index reaches this concept from the entry side | data/oeis/id-A182105.json reference field |
| [7](#finding-7) | lead | OEIS references naming TAOCP (as A027686, A109457, A182105 do) are a reverse index not yet mined systematically; a keyword search 'Knuth Art of Computer Programming Vol. 4' would give candidate facets for concepts whose text quotes no run | entry reference fields in data/oeis/ |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/apply.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/oeis-named-sequences/tools/apply.py)
- [`tools/fetch.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/oeis-named-sequences/tools/fetch.py)
- [`tools/runs.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/oeis-named-sequences/tools/runs.py)
- [`tools/verify.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/oeis-named-sequences/tools/verify.py)
