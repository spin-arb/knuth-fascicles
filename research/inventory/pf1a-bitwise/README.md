# Section 7.1.3 (Bitwise tricks and techniques), located and condensed from pre-fascicle 1a

Investigation `fascicle-inventory--pf1a-bitwise` (4 December 2026), also entering
`classification-crosswalk`. Source: Knuth's free pre-fascicle 1a, "A draft of Section 7.1.3",
zeroth printing (revision 6), 22 December 2008 (`sources/registry.tsv:fasc1a.ps.gz`).

| product | content |
|---|---|
| `inventory/units/pf1a/7.1.3.toml` | pp.1-51 main text, 22 run-in subsections; Algorithms B, R, V, T in the text and K, M, Q, S, C, I, N in answers; Program R; Lemmas A, B, Theorems R, P, R′, P′, Corollaries I, W, L, M; Figs. 11-19; Tables 1-2; equations (1)-(183); cross-references |
| `inventory/units/pf1a/7.1.3.exercises.tsv` | all 217 exercises: page, rating, recommended mark (73), answer page (61 and 129 have none printed), research-level flags, Knuth's open-question markers |
| `inventory/concepts/` (65 files) | operative concept records: a short summary, then 159 located `content` statements in all (definitions, contracts, methods, formulas, theorems, proofs, costs, examples, limitations) with page and equation locators, 119 typed evidenced relations and 207 provisional facets (MSC2020 93, Wikidata 40, Wikipedia 40, ACM CCS 2012 22, OEIS 12) checked against pinned authority data |
| `inventory/vocabularies/msc2020/codes.tsv` | regenerated from every concept record: 74 codes (was 17) |

Concept families: 2-adic bitwise algebra (bitwise operations, 2-adic integers, nim sum,
packing, endianness); the three word functions rho, lambda, nu and the magic masks; bit
reversal, delta-swaps, Benes permutation networks, perfect shuffle, extraction, sheep-and-goats,
Chung-Wong mappings; submask enumeration and scattered accumulators; SWAR and the zero-byte
test; broadword computing, Fredman-Willard, Paterson-Knuth, broadword chains, the basic RAM and
the Brodnik-Miltersen-Munro lower bounds (Lemmas A, B, Theorems R, P, R′, P′ and corollaries);
Brodal's Algorithm B; reachability by bit sets; three-valued encodings and Łukasiewicz logic;
sideways heaps, Schieber-Vishkin nearest common ancestors, navigation piles, range minimum
query; negaFibonacci codes and pentagrid navigation; pixel algebra, 3x3 cellular automata,
Guo-Hall thinning, Levialdi shrinking, surroundedness trees, edge-parity filling, Pitteway's
three-register conic algorithm, squines; branchless code, MOR/MXOR, CRC; nim, mex, Conway's
nim multiplication, Gosper's hack, Moody-Hollis maximal cliques.

Pages are the 2008 draft's own; Volume 4A (2011) paginates differently, so
`incorporated_into = "v4a:7.1.3"` is provisional. Method, failures, the frozen rule and the
accuracy check (25/25 seeded; 482/482 over the whole locator population after hand review):
[`LOG.md`](LOG.md). Statements and next steps: [`findings.tsv`](findings.tsv).

Rebuild: fetch `fasc1a.ps.gz` into `sources/cache/`, check its digest, gunzip,
`tools/repair_glyphs.py`, `gs -sDEVICE=pdfwrite`, `pdftotext -raw` and `-layout`; run
`../initial-research-surface/tools/prefascicle.py`, `../prefascicles-5-7/tools/ex_heads.py`
and `stepblocks.py` (exercise/answer regions as LOG.md states), then
`tools/build_unit.py STRUCT HEADS BLOCKS inventory/units/pf1a < concept-id-list`; fetch the
MSC2020 CSV, CCS SKOS and OEIS entries named in LOG.md and run
`tools/write_concepts.py MSC CCS OEIS_DIR .` (it reads `concept_data.py`, `summaries.py`,
`split_content.py`, `wikidata_facets.py` and `data/`) and `tools/msc_codes.py MSC .`; `tools/accuracy_check.py` re-reads locators.
