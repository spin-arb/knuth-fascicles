# Initial research surface: what the free sources hold, and where discovery starts

Investigation `fascicle-inventory--initial-research-surface` (with its sibling
`fascicle-inventory--concept-seed`), 4 December 2026. This page is the entry point for a
participant who has not read the sources. Everything below is either **located** (a page, item or
catalogue entry in a pinned source, `standing = observed`) or explicitly marked as **ours** (an
interpretation, proposed computation or suspected connection). The machine-readable rows are in
[`findings.tsv`](findings.tsv) (searchable with `frontier.py evidence TERM` once merged); the method
and accuracy check are in [`LOG.md`](LOG.md).

## 1. What source material exists, and what it can establish

| source (all pinned in `sources/registry.tsv`, digests checked 2026-12-04) | form | what it establishes | what it cannot |
|---|---|---|---|
| Pre-fascicle 8a (`fasc8a.ps.gz`, 8 May 2026 printing), Section 7.2.2.4 *Hamiltonian paths and cycles* | full text, 133 pp. | every page, subsection, algorithm, step, figure, exercise (rating, recommended mark, answer page), Knuth's research/attribution lists | the eventual 4C pagination |
| Pre-fascicle 9b (`fasc9b.ps.gz`, 5 Nov 2026), Section 7.2.2.8 *A potpourri of puzzles* | full text, 48 pp. | the same | idem |
| Volume 1-3 *Index to Algorithms and Theorems* sheets (`1-appc`, `2-appc`, `3-appc`) | 2 pp. each | every named algorithm, program, theorem, lemma, law, definition of Volumes 1-3, by section and page | section titles, exercises |
| Knuth's errata TeX files (14, vendored unmodified) | 2,232 head lines | 2,176 dated changes keyed by work, page, line; new and replaced exercises with ratings; corrected numbers | the unit/section a page belongs to (except where the body says) |
| Knuth's programs page (`programs.html`) | 276 program files | which CWEB program implements which named algorithm (17 explicit), section or exercise (8 more) | the program's correctness |
| Knuth's TAOCP page (`taocp.html`) | catalogue | editions, fascicles, the planned outline 7.2.2.3-7.10 and chapter 8 | contents of unpublished sections |
| MMIX fascicle draft of 2004 (`fasc1.ps.gz`) | full text, 140 pp. | the 2004 draft only | the 2005 printing (a schema decision is open: see findings `unknown`) |
| Fascicles 0-7, Volumes 4A/4B | **not freely available as text** | only indirectly (errata keys, pre-fascicle contents and cross-references, publisher previews) | titles, spans, items directly (scoped obstruction in `findings.tsv`) |

## 2. What this contribution built

**Records (inventory layer, `standing` on every assertion):**

- `inventory/units/pf8a/7.2.2.4.toml` and `inventory/units/pf9b/7.2.2.8.toml`: page span,
  run-in subsections with pages, every algorithm (with step labels), Knuth's program for each,
  figures, cross-references to other sections, and the 4A/4B/F7 page anchors pf8a's contents page
  gives. Sidecars `*.exercises.tsv`: one row per exercise (215 in pf8a, 70 in pf9b) with page,
  rating, recommended mark, answer page, research level, and which of Knuth's preface lists name it.
- `inventory/units/v1|v2|v3/*.toml`: 80 sections, 484 named items with pages, from the index sheets.
- `inventory/concepts/*.toml`: 48 seed concepts (Hamiltonian-cycle algorithms of 7.2.2.4, the
  exact-cover and SAT algorithm families, decision diagrams, the 7.2.2.8 puzzle families) with 79
  typed relations (60 observed with a page or catalogue locator, 19 provisional) and provisional
  facets only.

**Data and reusable tools (`data/`, `tools/`; rerun from the cached pinned sources):**

| file | content |
|---|---|
| `data/errata-heads.tsv`, `data/errata-refs.tsv` | every errata head (id `file:ordinal` per the schema), kind, date, page, location, new exercises, anomalies; references in bodies |
| `data/appc-index.tsv` | the Volume 1-3 index as rows with item ids |
| `data/programs-oracle.tsv` | program -> algorithm/section/exercise |
| `data/pf8a-structure.json`, `data/pf9b-structure.json` | full extraction incl. Knuth's margin index hints per page (a free concept vocabulary, "often flaky" in his words) |
| `tools/prefascicle.py`, `appc_index.py`, `errata_heads.py`, `programs_oracle.py`, `build_records.py` | the extractors; `../concept-seed/concepts_seed.py` the concept table |

Rebuild: fetch the pinned files into `sources/cache/`, check digests, `gs -sDEVICE=pdfwrite`, then
`pdftotext -bbox|-raw`, then the tools (exact commands in `LOG.md`).

## 3. Capability families and how they connect

The fascicles are a stack of reusable machinery. Arrows are relations recorded in
`inventory/concepts/` (observed unless marked *prov.*).

| family | located home | named algorithms (Knuth's program) | composes with |
|---|---|---|---|
| Backtracking | 7.2.2 (4B p.30) | 7.2.2B | everything below; cited by both pre-fascicles |
| Exact cover, dancing links | 7.2.2.1 (4B p.65) | X (DLX1), C colours (DLX2), M multiplicities (DLX3), C$ min-cost (DLX5), Z with ZDDs (DLX6) | sparse-set "dancing cells" rewrites (SSXCC, SSMCC, XCCDC); dissections and Enigma in 7.2.2.8 (*prov.*) |
| Satisfiability | 7.2.2.2 (4B p.185) | A, B, D, L, W, S, C (SAT0 ... SAT13) | 7.2.2.4C extends 7.2.2.2C (pf8a p.47); Enigma (*prov.*) |
| Constraint satisfaction | 7.2.2.3 (F7 p.1) | (not located in free text) | sparse sets / dancing cells |
| Hamiltonian paths and cycles | 7.2.2.4 (pf8a) | W Warnsdorf, F flipping (Euler), H exhaustive (SSHAM), E/E+ dynamic enumeration (DYNAHAM/P), B (di/bidirected), C CEGAR cuts (HAMSAT) | transfer-matrix method (E), sparse sets (H, B), SAT (C), ZDDs (SIMPATH, *ours*) |
| Puzzles | 7.2.2.8 (pf9b) | P perfect digital invariants (BACK-PDI) | Enigma: permutations, union-find, XC/SAT (*prov.*); dissections: rookwise connectivity, matching (*prov.*), DLX (BACK-DISSECT) |
| Decision diagrams | 7.1.4 | (BDD14, BDD15, SIMPATH) | 7.2.2.1Z; Hamiltonian path counting |
| Generation | 7.2.1.x (4A p.281) | 7.2.1.1R, D (CO-DEBRUIJN) | Hamiltonian cycles in de Bruijn-like digraphs SB(m,n) (pf8a ex 223-225) |

Volumes 1-3 supply the prerequisites: their 248 indexed algorithms (`data/appc-index.tsv`) include
the ones the pre-fascicles cite (2.2.3T, 2.3.3E, Theorem 2.3.1A, and Section 5.1.4, 6.3).

## 4. Where knowledge ends, by Knuth's own statement

Research level (rated 46+; both prefaces' lists match the ratings exactly):

| item | question (our paraphrase) | what is known, as stated | computational angle (*ours, untested*) |
|---|---|---|---|
| pf8a ex 161 [46] (p.58) | can closed n x n knight's tours have fewer than 12n+O(1) crossings? | ex 160 [39]: Jelliss's 8x8 tour with 76 crossings; minimum "a task for computers" (ans 160) | exact 8x8 minimum by SAT/XC with crossing costs (7.2.2.4C, 7.2.2.1C$) |
| pf8a ex 210 [HM46] (p.61) | is Q+_m(z) a multiple of Q_m(z)^3 for m >= 5 (denominators of open/closed knight's-tour generating functions)? | rationality follows from Algorithm E's periodicity | compute the rational functions for m = 5, 6 (DYNAHAM/P as oracle): evidence, not proof |
| pf8a ex 225 [46] (p.63) | Hamiltonian cycle in SB(m,3) for all m > 1 | ex 224: none when m mod 4 = 3 and n even | find cycles for small m (Algorithm B, SAT); look for a uniform construction |
| pf8a ex 205 [HM46] (p.61) | average pointer count of a compact trie of random marked involutions | — | simulation for conjectured asymptotics |
| pf9b ex 40 [HM46] (p.24) | infinitely many radices with exactly 2 / more than 2 solutions of x = pi_m x? | ans 40: data for m <= 180 support both (Schwartz 1970) | push the search past m = 180 (Algorithm P) |
| pf9b ex 89 [M46] (p.27) | which Pythagorean triples admit the square dissections? | ans 89: Shisheng Li settled w < 100; smallest open (56,90,106), (60,91,109), (80,84,116) | three finite targets for XC with connectivity |

Project level (40-45): pf8a ex 163, 275 (dynamic enumeration for bidirected graphs); pf9b ex 95
(8x8 square into the Sierpinski carpet in <= 6 connected pieces), ex 96 (dissection algorithms
that prune disconnected pieces early). Errata add research-level exercises elsewhere: 4B p.317
ex 5 [HM47], F2 p.33 ex 48 [HM48] and 45 [M40], F2 p.75 ex 113 [HM43], F5 p.53 ex 15 [HM42], V3
p.197 ex 37 [HM39]. Further unsolved questions sit in pf8a answers 281, 369, 370, 375 (preface),
not yet read out. Attribution requests: 51 pf8a exercises and 16 pf9b exercises (see
`knuth_lists` in the sidecars), plus pf9b answer 39's "tagging algorithm".

Suspected compositions (*ours*, `conjecture` rows): one CEGAR-style lazy connectivity module could
serve 7.2.2.4C, pf9b ex 96 and crossing-constrained tour searches; transfer-matrix counting (E) and
ZDD counting (SIMPATH) are independent oracles for each other.

## 5. What can be executed here

Established in this session's container: Python 3 (standard library), Ghostscript and Poppler
(PostScript to text), gcc/clang, `ctangle` (CWEB) and the packaged Stanford GraphBase (`sgb`).
Knuth's `dlx1.w` and `dynaham.w` (fetched from his programs directory; SHA-256 in `LOG.md`)
tangle and compile against it. Running them was not done here (the session's permission policy
declined executing downloaded programs); a participant whose environment allows it can use them as
oracles. Four cores, about 15 GB of memory; no SAT solver package was present.

## 6. Programmes opened for this surface

- [`reproduce-and-verify`](../../../frontier/claims/reproduce-and-verify.toml): independent
  computation of Knuth's located numbers, tables and corrected values.
- [`open-questions`](../../../frontier/claims/open-questions.toml): research problems, stated
  unknowns and attribution requests, by computation or literature.

Both are non-exclusive entry points; neither allocates items. The existing programmes remain:
`fascicle-inventory` (the v4* units are the largest gap), `errata-resolution` (the heads index
locates every row by page already), `classification-crosswalk` (every facet here is provisional),
`ontology-design` (three schema counterexamples in `findings.tsv`).

## 7. Searching

`frontier.py evidence TERM` reaches `findings.tsv`. For records: `grep -l TERM inventory/concepts/*`,
`grep -P '\t4[6-9]\t|\t50\t' inventory/units/*/*.exercises.tsv` (research level),
`awk -F'\t' '$11!=""' research/inventory/initial-research-surface/data/errata-heads.tsv` (new
exercises in errata). Knuth's margin index hints per page are the best free keyword index of the
pre-fascicles: `data/pf8a-structure.json` → `sidenotes`.
