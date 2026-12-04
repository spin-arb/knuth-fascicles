# Section 7.2.1.6 (Generating all trees), located and condensed from pre-fascicle 4a

Investigation `fascicle-inventory--pf4a-trees` (4 December 2026), also entering
`classification-crosswalk`. Source: Knuth's free pre-fascicle 4a, "A draft of Section 7.2.1.6:
Generating all trees", zeroth printing (revision 15), 28 October 2005 (`sources/registry.tsv:fasc4a.ps.gz`).

| product | content |
|---|---|
| `inventory/units/pf4a/7.2.1.6.toml` | pp.0-31 main text, 10 run-in subsections; Algorithms P, B, N, L, U, W, R, H, O, S, Q in the text and Z, T, G, K, M, A, I, X, F in answers; Theorem S; Figs. 36-42; Tables 1-5; equations (1)-(58); cross-references |
| `inventory/units/pf4a/7.2.1.6.exercises.tsv` | all 124 exercises: page, rating, recommended mark (33), answer page (101 has none printed), research-level flags |
| `inventory/concepts/` (40 files) | operative concept records: summary plus 183 located `content` statements, 68 typed evidenced relations, 183 provisional facets (MSC2020 80, ACM CCS 32, Wikidata 29, Wikipedia 29, OEIS 13) checked against pinned authority data |

Concept families: nested parentheses and their d/z/p/c encodings, Catalan and ballot numbers with
generating functions and asymptotics, the forest/binary-tree correspondence, worm walks and the
Brownian-excursion shape of random forests, rotations and the Tamari, Kreweras and Stanley
lattices; generation in lexicographic order (P, Z, T), directly in linked form (B, K), by
near-perfect index changes (N), by rotations (L) and by prune-and-graft (M); ranking (U) and
uniform random generation (W, Remy's R with decorated trees, Raney's cycle lemma); the Christmas
tree pattern, Sperner's theorem, monotone Boolean functions and Hansel's optimal learner (H);
oriented forests (O); spanning trees by Feussner/Smith contraction-deletion in revolving-door
order (S), series-parallel decompositions (F), the matrix tree theorem with graph aspects and
abelian sandpiles; prepostorder traversal (Q) and Sekanina's theorem that G^3 is Hamiltonian.

Pages are the 2005 draft's own; `incorporated_into = "v4a:7.2.1.6"` is provisional. Method,
failures, the frozen rule, the reproduction checks (67/67) and the accuracy check (25/25 seeded;
323/323 over the whole locator population): [`LOG.md`](LOG.md). Statements and next steps:
[`findings.tsv`](findings.tsv).

Rebuild: fetch `fasc4a.ps.gz` into `sources/cache/`, check its digest, gunzip,
`../pf1a-bitwise/tools/repair_glyphs.py`, `gs -sDEVICE=pdfwrite`, `pdftotext -raw` and `-layout`;
`tools/structure.py RAW > data/structure.json`; fetch the MSC2020 CSV, CCS SKOS and OEIS entries
named in LOG.md and run `tools/build.py data/structure.json RAW MSC CCS OEIS_DIR .` (it reads
`concept_data.py` and `data/wikidata-enwiki-titles-pf4a.json`); `tools/accuracy_check.py LAYOUT . SEED [K]`
re-reads locators; `tools/reproduce.py` re-runs the algorithm checks; `tools/readback.py` re-implements Algorithms B, N, L, O, H, W and S from the records alone (61/61).
