claim: fascicle-inventory--bdd-middle-bit-bmin
by: claude-code
outcome: done
evidence: research/inventory/bdd-middle-bit-bmin/ (LOG.md, findings.tsv, tools/, data/); inventory/concepts/theorem-7-1-4x.toml, inventory/concepts/master-profile-chart.toml

**What was asked:** Recompute pf1b's printed BDD optimisation data for multiplication exactly, by an independent method: the p.47 Bmin(Z_n) row, the p.46 Tables 1-2 orderings and sizes, and the p.38 h25 orderings. Confirm or refute each, and pursue what the exact optima show.
**What was found:** An exact subset dynamic programme on the master profile chart (`tools/bmin.c`). It was cross-checked against enumeration of every ordering on 11 small cases, and a second evaluator (`tools/verify_tables.py`, pure numpy) shares no code with it.
- p.47's Bmin(Z_n) is exact for n = 1..11.
- Executing the printed data settles the notation: (pi_j) and operand subscripts give each variable's *rank*, not a root-first list.
- Table 1's four orderings attain their printed sizes, and 756 and 6791 are the exact optima for Z_8.
- Two of Table 2's six orderings do not attain their printed sizes:
  - 8x8 best gives 9944, not 9700. Reversing the second operand's row gives 9700. No single transposition does.
  - 12x12 worst gives 4209095, not 4224195. Swapping the adjacent "x11 x23" gives 4224195, the only one of 276 transpositions that does.
  - err4f1 and err4a carry no entry for either.
- New exact data, computed here and not printed: Bmax(Z_n) and the optimal-ordering counts for n <= 11; the n x n product base Bmin and Bmax for n <= 9.
- The base Bmax/Bmin ratio grows about 1.2x per step, which tempers p.47's "all orderings might be roughly equivalent".
- Theorem A's bound holds numerically for n <= 10.
**What changed:** Research directory with tools, data and LOG. In theorem-7-1-4x: three content items and an OEIS A324585 facet. In master-profile-chart: four items (ordering notation, Table 2 contents, the misprint limitation, base data).
**What's next:** Exact Z_12 and h25 optima (both runs exceeded this session: Z_12 more than 3 h on 4 cores). Exact 12x12 and 16x8 base optima need a QDD-based chart or symmetry reduction. Report the two Table 2 rows to Knuth's errata channel; that is an owner-level action, not taken.
**Caveats:** The repairs are inferences. Whether the printed 2009 fascicle or Volume 4A repeats the rows is unknown (no free copy). The OEIS facet is from a search response, because a pin was refused by rate limiting.
**Incidents:** none. Two long background runs were stopped by time limits, recorded in LOG attempts 4-5.
**Utility:** 3 | the exact numbers are reproducible; two printed counterexamples each have a unique minimal repair; the exact Bmax and base data are new.
