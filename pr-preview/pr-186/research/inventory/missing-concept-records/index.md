# missing-concept-records: create the concept records other records already point to

> Investigation research/inventory/missing-concept-records/ of the knuth-fascicles inventory: 3 recorded findings, 3 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/research/inventory/missing-concept-records/

Investigation `research/inventory/missing-concept-records/`.

# missing-concept-records: create the concept records other records already point to

- **Record**: [`research/inventory/missing-concept-records/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/inventory/missing-concept-records/)
- **Programme**: `fascicle-inventory`
- **Log**: [`research/inventory/missing-concept-records/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records/LOG.md)
- **Data files**: 1

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/inventory/missing-concept-records/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | The 8 dangling concept targets and 48 pf3b term: links named by the 8 December coverage synthesis are all notions Knuth uses on located draft pages; 55 now have records and one (bitwise-operations) was a duplicate of bitwise-boolean-operations. Coverage rerun: 0 dangling targets, 0 missing terms, 598 concepts. | data/decisions.tsv; tools/records.py; tools/rewrite.py |
| [2](#finding-2) | observation | Six of the new records (heap, doubly-linked-list, generating-function, euler-summation-formula, stirling-approximation, mellin-transform) are defined in Volumes 1-3 sections the drafts cite (2.2.5, 5.2.3, 1.2.9, 1.2.11.2, 5.2.2); with no freely available copy their defined_in stays empty rather than guessed. | tools/records.py (content pages pf5c p.53, pf7a p.58, pf3b pp.5-6) |
| [3](#finding-3) | observation | The 2019+ drafts (fasc5c, fasc7a) give pagetext.py no printed folio; it is recoverable from the running head that follows the date line, which tools/grep_pages.py does. | tools/grep_pages.py |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/grep_pages.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records/tools/grep_pages.py)
- [`tools/records.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records/tools/records.py)
- [`tools/rewrite.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records/tools/rewrite.py)
