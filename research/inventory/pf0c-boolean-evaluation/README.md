# Section 7.1.2 (Boolean evaluation), located, condensed and recomputed from pre-fascicle 0c

Investigation `fascicle-inventory--pf0c-boolean-evaluation` (6 December 2026). Source: Knuth's free
pre-fascicle 0c, "A draft of Section 7.1.2", zeroth printing (revision 8), 30 January 2008
(`sources/registry.tsv:fasc0c.ps.gz`).

| product | content |
|---|---|
| `inventory/units/pf0c/7.1.2.toml` | pp.0-28 main text, 16 run-in subsections; Algorithm L, Algorithm U (answer 11), step algorithms S (ex. 37) and T (ex. 43); Theorems S and L; Figs. 9-10; Tables 1-3; equations (1)-(71) |
| `inventory/units/pf0c/7.1.2.exercises.tsv` | all 88 exercises with page, rating, recommended mark (28), answer page, research-level flags (5), open-question markers |
| `inventory/concepts/` (14 new) | Boolean chains (C, L, D), Algorithm L, the footprint heuristic, minimum-memory evaluation, exact-cost search by top-down/bottom-up/special chains, Theorems S and L, adders and sideways sums, binary decoders, partial functions, functional decomposition, lower bounds, the tic-tac-toe chain, cost-7 S-boxes |
| `tools/` | independent reproductions (below); `run_all.sh WORKDIR` rebuilds everything |
| `data/reproduction-run.txt` | the full run log |
| `data/cost-depth-n4.tsv` | new: for all 222 classes of 4-variable functions, C, L, D, least depth of a minimum-cost chain, least cost at minimum depth |

**Reproduced exactly from definitions, with our own code.** Table 1 (C, L, D by class and function
count; C by exhaustive canonical chain enumeration, not by the text's footprints or special
chains); Table 3 (all 17 rows of don't-care costs); the 13 classes with Cm != C (5 + 8) and
formula (18); the single class missed by top-down plus bottom-up chains; Algorithm U giving U = C
for every 4-variable function; answer 20's canalizing Uc, Lc, Dc columns and Cc up to 6; Table 2's
function counts for C <= 5 and D <= 4; 29 printed chains, formulas and small tables
(tools/checks_text.py), including answer 46's bounds, which (32) gives exactly (the n = 11 bound
exceeds 1).

**New, independent of the source.** Cost against depth for n = 4: 32 of 222 classes (11456
functions) cannot attain minimum cost and minimum depth together; the penalty is always one level;
reaching minimum depth costs one extra gate for 30 classes and two for 06b9 and 07f1. The full
minimum-memory tally (Cm = 0..7 in 2, 2, 5, 20, 34, 70, 69, 20 classes).

**Not reproduced.** Answer 58's 9656 S-box classes: our exact count under the stated equivalence is
2338 (Burnside-confirmed); the cause is unknown and recorded in `cost-seven-s-box`.
