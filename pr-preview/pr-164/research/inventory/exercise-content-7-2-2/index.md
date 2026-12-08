# exercise-content-7-2-2: what the 7.2.2 exercises establish

> Investigation research/inventory/exercise-content-7-2-2/ of the knuth-fascicles inventory: 3 recorded findings, 0 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/research/inventory/exercise-content-7-2-2/

Investigation `research/inventory/exercise-content-7-2-2/`.

# exercise-content-7-2-2: what the 7.2.2 exercises establish

- **Record**: [`research/inventory/exercise-content-7-2-2/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/inventory/exercise-content-7-2-2/)
- **Programme**: `fascicle-inventory`
- **Log**: [`research/inventory/exercise-content-7-2-2/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/exercise-content-7-2-2/LOG.md)
- **Data files**: 0

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Records that cite it

Sections: pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/works/pf5b/7.2.2/).

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/inventory/exercise-content-7-2-2/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/exercise-content-7-2-2/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | operation | Exercise semantics can be recorded without a schema change: a research table (task type, observed concept links, provisional links, missing-concept targets, own-words description) plus exercise-located content items in the concept records (at = exercise page, evidence = exercise and answer page). 79/79 pf5b 7.2.2 exercises done this way; 41 results promoted. | [`research/inventory/exercise-content-7-2-2/exercises.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/exercise-content-7-2-2/exercises.tsv); [`research/inventory/exercise-content-7-2-2/promote.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/exercise-content-7-2-2/promote.py) — Assumes: the canonical exercise-semantics form (ontology-design--exercise-semantics) may differ; the table keeps every field it would need |
| [2](#finding-2) | observation | Concepts that 7.2.2 exercises need but that have no record yet: Instant Insanity (exercises 62-65, NP-complete via exact cover), Eastman commafree construction (Algorithm O, exercise 37), connected-subset generation (Algorithm R, exercises 75-78), self-referential questionnaires (71-72), dynamic shortest distances (58), Cayley binary-partition sequence (61). | [`research/inventory/exercise-content-7-2-2/exercises.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/exercise-content-7-2-2/exercises.tsv) targets column |
| [3](#finding-3) | observation | Answer 22 of pf5b states that loose Langford pairs have no solutions when n mod 4 = 3 by a parity argument, and separately that n = 15 was proved impossible by search (397 million nodes, 9.93 gigamems). | [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/sources/#src-fasc5b-ps-gz) p.38 (answer 22) — Assumes: the search may be confirmation rather than a misprinted residue; not checked against 4B |
