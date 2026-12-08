# person-identifiers (ontology-design)

> Investigation research/ontology/person-identifiers/ of the knuth-fascicles inventory: 3 recorded findings, 3 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/ontology/person-identifiers/

Investigation `research/ontology/person-identifiers/`.

# person-identifiers (ontology-design)

- **Record**: [`research/ontology/person-identifiers/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/ontology/person-identifiers/)
- **Programme**: `ontology-design`
- **Log**: [`research/ontology/person-identifiers/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/ontology/person-identifiers/LOG.md)
- **Data files**: 6

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/ontology/person-identifiers/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/ontology/person-identifiers/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | schema | Person ids are a documented namespace: person:<kebab-case name>, one row each in inventory/vocabularies/people/people.tsv (id, label, wikidata, standing, evidence); only attributed-to and named-after take a person; counts may take oeis:A000000; any other scheme:value target is rejected | [`inventory/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/README.md) (Identifiers; People; Relations); software/validate/validate.py rules person, person-ref, concept-ref; test_validate.py 7 new fixtures; validate.py 0 problems — Assumes: existing ids keep their spelling; no record migrated |
| [2](#finding-2) | observation | All 78 prefixed relation targets in the inventory are 75 person: (66 ids) and 3 oeis:; before this change any prefix:value string passed the validator as external | data/census.tsv; validate.py RE_EXTERNAL at the base commit — Assumes: census over inventory/concepts, units, errata at the base commit |
| [3](#finding-3) | observation | Of the 66 person ids, 51 match a Wikidata item whose label, description and dates fit the cited field and year (observed), 5 have one plausible but unsettled item (provisional), 10 have none found by exact label or alias (unknown); no QID matches two ids, so no person is recorded twice | data/decisions.tsv; data/candidates.tsv; data/candidates-2.tsv — Assumes: exact-label/alias SPARQL search only (the fuzzy search API was rate-limited); unknown rows may have items under other spellings |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/census.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/ontology/person-identifiers/tools/census.py)
- [`tools/lookup.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/ontology/person-identifiers/tools/lookup.py)
- [`tools/sparql.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/ontology/person-identifiers/tools/sparql.py)
