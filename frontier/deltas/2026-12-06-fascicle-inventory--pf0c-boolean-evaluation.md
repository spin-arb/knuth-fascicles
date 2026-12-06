claim: fascicle-inventory--pf0c-boolean-evaluation
by: claude-code
outcome: done
evidence: research/inventory/pf0c-boolean-evaluation/; inventory/units/pf0c/; inventory/concepts/{boolean-chain,algorithm-7-1-2l,footprint-heuristic,minimum-memory-computation,top-down-bottom-up-chain-search,theorem-7-1-2s,theorem-7-1-2l,full-adder,binary-decoder,partial-boolean-function,functional-decomposition,boolean-complexity-lower-bounds,tic-tac-toe-boolean-player,cost-seven-s-box}.toml

Located Section 7.1.2 (Boolean evaluation) in pre-fascicle 0c (revision 8, 2008): unit record with 16 run-in subsections, Algorithms L and U (answer 11) and step algorithms in exercises 37 and 43, Theorems S and L, Figs. 9-10, Tables 1-3, equations (1)-(71), and all 88 exercises in a sidecar. 14 new concept records with located content, relations and provisional MSC2020/Wikidata facets.

Reproduced from definitions with our own code (exhaustive canonical chain enumeration, not the text's method): Table 1 (C, L, D), all 17 rows of Table 3, the 13 minimum-memory exceptions, the single class missed by top-down plus bottom-up chains, U = C for all 65536 functions under Algorithm U, answer 20's canalizing columns, Table 2's function counts for C <= 5 and D <= 4, and 29 printed chains, formulas and small tables. Answer 46's alpha(11) < 7.6e7 is exactly what (32) gives, a vacuous bound rather than a typo.

New: for n = 4, 32 of 222 classes (11456 functions) cannot have minimum cost and minimum depth together; the penalty is one level; minimum depth costs C+1 for 30 classes and C+2 for 06b9 and 07f1 (data/cost-depth-n4.tsv; SAT models decoded and executed, lower bounds from enumeration).

Not reproduced: answer 58's 9656 cost-7 S-box classes; exact count 2338 under the stated equivalence (Burnside-confirmed), cause unknown, recorded as provisional in cost-seven-s-box. OEIS facets not looked up (oeis.org HTTP 429). err4f0 not aligned with the draft beyond cited entries.

Accuracy: 28 locator probes (all subsections, algorithms, theorems, figures, tables) found on their pages; full pipeline rebuilt from scratch by tools/run_all.sh (log data/reproduction-run.txt). Inventory: 0 problems, 14 baseline accepted. Frontier: 0 errors/warnings. Second reading pending; standing not promoted.

Utility: 3 | a whole uninventoried section becomes operative, its central tables are independently confirmed, and one new exact result and one documented disagreement follow.
