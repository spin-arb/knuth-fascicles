# concepts-backtracking

> Investigation research/inventory/concepts-backtracking/ of the knuth-fascicles inventory: 5 recorded findings, 0 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/research/inventory/concepts-backtracking/

Investigation `research/inventory/concepts-backtracking/`.

# concepts-backtracking

- **Record**: [`research/inventory/concepts-backtracking/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/inventory/concepts-backtracking/)
- **Programme**: `fascicle-inventory`
- **Log**: [`research/inventory/concepts-backtracking/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/LOG.md)
- **Data files**: 0

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Records that cite it

Concepts: [Algorithm 7.2.2B (Basic backtrack)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/concepts/algorithm-7-2-2b/), [Algorithm 7.2.2C (Four-letter commafree codes)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/concepts/algorithm-7-2-2c/), [Algorithm 7.2.2E (Estimated cost of backtrack)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/concepts/algorithm-7-2-2e/), [Algorithm 7.2.2L (Langford pairs)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/concepts/algorithm-7-2-2l/), [Algorithm 7.2.2W (Walker's backtrack)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/concepts/algorithm-7-2-2w/), [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/concepts/backtracking/), [Backtrack tree (search tree) and its profile](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/concepts/backtrack-tree/), [Commafree codes](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/concepts/commafree-code/), [Dynamic ordering of choices (minimum remaining values)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/concepts/dynamic-variable-ordering/), [Langford pairs](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/concepts/langford-pairs/), [Monte Carlo estimation of backtrack cost](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/concepts/backtrack-cost-estimation/), [n queens problem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/concepts/n-queens-problem/), [Reversible memory: UNDO stack with stamping](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/concepts/reversible-memory-stack/), [Theorem 7.2.2E and Corollary 7.2.2E (unbiased Monte Carlo cost of a backtrack tree)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/concepts/theorem-7-2-2e/), [Word rectangles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/concepts/word-rectangle/).

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/inventory/concepts-backtracking/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | operation | Concept records may carry an optional `content` array of located statements (kinds definition, contract, method, invariant, formula, theorem, proof, assumption, cost, data, construction, example, limitation, history), each with `at`, `standing` and `evidence`; 15 records for Section 7.2.2 use it (101 items). | [`inventory/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/README.md) section 'Content: the concept's mathematics, condensed'; [`inventory/concepts/algorithm-7-2-2e.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-2e.toml) — Assumes: records without `content` remain valid; the public site does not yet render it |
| [2](#finding-2) | observation | MSC2020 codes 00A08 05A05 05A15 65C05 68P05 68R05 68T20 68W20 68W40 94A45 94B50 exist with the labels used in the 7.2.2 concept records. | [`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv) (msc2020.org/MSC_2020.csv, sha256 f7c88935...) — Assumes: the CSV served on 2026-12-04 is the current MSC2020 |
| [3](#finding-3) | observation | OEIS A000170, A319283, A319235 and A140518 agree term-for-term with the n-queens counts, backtrack-tree sizes, 8-queens profile and 8x8 king-path count printed in pf5b pp.3-5, 23; A014552 counts Langford pairings up to reversal (half of Knuth's count). | [`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv); [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/sources/#src-fasc5b-ps-gz) pp.3-6, 23 — Assumes: OEIS JSON as retrieved 2026-12-04 |
| [4](#finding-4) | obstruction | Wikidata entity JSON could not be fetched (repeated HTTP 429 from wbgetentities/wbsearchentities after a few requests), so Wikidata facets from this session are search hits only, provisional; ACM CCS (dl.acm.org) returned 403, so no CCS codes could be verified. | [`research/inventory/concepts-backtracking/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/LOG.md) step 4 — Assumes: rate limit is on the shared egress, not permanent |
| [5](#finding-5) | conjecture | The 7.2.2.1 'MRV heuristic' and 7.2.2's 'dynamic ordering of choices' (fewest remaining choices, Golomb and Baumert 1965) are one technique; a separate mrv-heuristic record should relate to, or merge into, dynamic-variable-ordering. | [`inventory/concepts/dynamic-variable-ordering.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/dynamic-variable-ordering.toml) (pf5b p.26) — Assumes: 7.2.2.1 uses the term for the same rule |
