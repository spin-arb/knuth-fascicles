# fascicle-inventory--concepts-satisfiability

Concept layer for Section 7.2.2.2 (Satisfiability) pp.27-77 of pre-fascicle 6a: backtracking
solvers, lookahead, random clauses and thresholds, resolution and its lower bounds, clause
learning and CDCL. `LOG.md` holds the frozen rules and attempts, `findings.tsv` the reusable
findings, `tools/` the condensation data and the checked writer.

Regenerate the records: fetch the two authority files named in `LOG.md`, then
`python3 tools/write_sat.py MSC_2020.csv ccs.xml REPO_ROOT`; accuracy check:
`python3 tools/accuracy_check.py LAYOUT_TXT SEED 24` with the `-layout` rendering of the
glyph-repaired draft.
