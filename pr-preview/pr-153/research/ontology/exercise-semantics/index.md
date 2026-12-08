# exercise-semantics

> Investigation research/ontology/exercise-semantics/ of the knuth-fascicles inventory: 4 recorded findings, 2 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-153/research/ontology/exercise-semantics/

Investigation `research/ontology/exercise-semantics/`.

# exercise-semantics

- **Record**: [`research/ontology/exercise-semantics/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/ontology/exercise-semantics/)
- **Programme**: `ontology-design`
- **Log**: [`research/ontology/exercise-semantics/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/ontology/exercise-semantics/LOG.md)
- **Data files**: 0

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/ontology/exercise-semantics/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/ontology/exercise-semantics/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | schema | An exercise's semantics fits a ten-column sidecar beside the located table (task, problem, result, typed links to concepts/terms/items/printed refs, attribution, errata, at, standing, evidence) without touching any existing record; all 72 exercises of pf3b 7.2.1.4 fitted it | [`inventory/units/pf3b/7.2.1.4.exercise-semantics.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/pf3b/7.2.1.4.exercise-semantics.tsv); [`research/ontology/exercise-semantics/tools/build.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/ontology/exercise-semantics/tools/build.py) — Assumes: one row per exercise is fine-grained enough; multi-part exercises are summarised in one row |
| [2](#finding-2) | observation | `term:` link targets rank the concepts a section's exercises need but the inventory lacks: 49 for 7.2.1.4, led by majorization (6), generating-function (5), z-nomial-theorem and distinct-part-partition (3 each) | [`inventory/units/pf3b/7.2.1.4.exercise-semantics.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/pf3b/7.2.1.4.exercise-semantics.tsv) links column — Assumes: term names are this reader's; a second reader may merge or split them |
| [3](#finding-3) | observation | Two of the draft's answers are wrong as printed (answer 53's conjugate partition; answer 11's product range); both errors were found by recomputation before consulting the errata, and Knuth's err4f3 entries 161 and 141 make exactly those corrections | [`research/ontology/exercise-semantics/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/ontology/exercise-semantics/LOG.md) (Attempt 1); err4f3.textxt:141, :161 |
| [4](#finding-4) | operation | Attaching printed-fascicle errata to pre-fascicle exercises by exercise/answer number within the aligned page zones links 35 of 72 exercises to 56 errata entries mechanically | [`research/ontology/exercise-semantics/tools/build.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/ontology/exercise-semantics/tools/build.py) — Assumes: draft and print share exercise numbering up to the 2009 insertion (answer 73 formerly 72) |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/build.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/ontology/exercise-semantics/tools/build.py)
- [`tools/rows_pf3b_7214.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/ontology/exercise-semantics/tools/rows_pf3b_7214.py)
