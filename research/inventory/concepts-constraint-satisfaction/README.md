# fascicle-inventory--concepts-constraint-satisfaction

Concept layer for Section 7.2.2.3 (Constraint satisfaction) pp.38-79 of pre-fascicle 7a, the free
draft of Volume 4 Fascicle 7: CSP-to-SAT encodings, consistency (Definition V, FC, DC) and domain
filtering (Algorithm D), domain representations, dancing cells (Algorithm C), variable-ordering
heuristics (MRV, WTD, FRB), XCC supports (Algorithm S), and sparse-set MCC solving (Algorithm F).
`LOG.md` holds the frozen rules and attempts, `findings.tsv` the reusable findings, `tools/` the
condensation data and the checked writer.

Regenerate the records: fetch MSC_2020.csv and the ACM CCS 2012 SKOS file named in `LOG.md`, then
`python3 tools/write_cs.py MSC_2020.csv ccs.xml REPO_ROOT`; accuracy check:
`python3 tools/accuracy_check.py LAYOUT_TXT SEED 24` with the `-layout` rendering of the
glyph-repaired draft.
