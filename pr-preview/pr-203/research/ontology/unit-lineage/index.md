# unit-lineage: how a draft, a printed fascicle and a hardcover section are linked

> Investigation research/ontology/unit-lineage/ of the knuth-fascicles inventory: 6 recorded findings, 2 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/ontology/unit-lineage/

Investigation `research/ontology/unit-lineage/`.

# unit-lineage: how a draft, a printed fascicle and a hardcover section are linked

- **Record**: [`research/ontology/unit-lineage/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/ontology/unit-lineage/)
- **Programme**: `ontology-design`
- **Log**: [`research/ontology/unit-lineage/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/ontology/unit-lineage/LOG.md)
- **Data files**: 5

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/ontology/unit-lineage/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/ontology/unit-lineage/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | unknown | data/census-before.tsv; data/problems-before.tsv |
| [2](#finding-2) | counterexample | unknown | [`inventory/units/v4f2/7.2.1.1.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/v4f2/7.2.1.1.toml) draft_predecessor; [`inventory/units/v4a/7.2.1.1.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/v4a/7.2.1.1.toml) aligned_from (origin/master at claim) |
| [3](#finding-3) | observation | unknown | data/problems-before.tsv R3 rows |
| [4](#finding-4) | operation | unknown | data/migration.tsv; data/problems-after.tsv |
| [5](#finding-5) | observation | unknown | [taocp.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-taocp-html) |
| [6](#finding-6) | gap | unknown | tools/check.py does; LOG.md Next |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/ontology/unit-lineage/tools/check.py)
- [`tools/migrate.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/ontology/unit-lineage/tools/migrate.py)
