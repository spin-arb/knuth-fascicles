# LOG: pf6a MSC2020 / ACM CCS 2012 second reading

> Investigation research/crosswalk/pf6a-msc-ccs-second-reading/ of the knuth-fascicles inventory: 6 recorded findings, 3 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-110/research/crosswalk/pf6a-msc-ccs-second-reading/

Investigation `research/crosswalk/pf6a-msc-ccs-second-reading/`.

# LOG: pf6a MSC2020 / ACM CCS 2012 second reading

- **Record**: [`research/crosswalk/pf6a-msc-ccs-second-reading/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/crosswalk/pf6a-msc-ccs-second-reading/)
- **Programme**: `classification-crosswalk`
- **Log**: [`research/crosswalk/pf6a-msc-ccs-second-reading/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf6a-msc-ccs-second-reading/LOG.md)
- **Data files**: 4

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/crosswalk/pf6a-msc-ccs-second-reading/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf6a-msc-ccs-second-reading/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | 85 of 85 codes exist with the quoted label or CCS path; every CCS id is a skos:narrower chain | data/check-a.tsv; MSC_2020.csv sha256 f7c88935…d3c78c; CCS 2012 SKOS sha256 49f79117…dc045 |
| [2](#finding-2) | observation | all 30 concepts found on a located pf6a draft page | data/verdicts.tsv page column; fasc6a.ps.gz sha256 a2004921…634cbf |
| [3](#finding-3) | correction | MSC 68R07 exactMatch -> broadMatch (MSC vocabulary rule; 68R07 is wider than the decision problem) | data/verdicts.tsv; [`inventory/vocabularies/msc2020/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/vocabularies/msc2020/README.md) |
| [4](#finding-4) | correction | MSC 68Q87 closeMatch -> broadMatch (the class is all of probability in computer science) | data/verdicts.tsv |
| [5](#finding-5) | correction | MSC 68R07 relatedMatch -> broadMatch (a family of SAT solvers, consistent with dpll-procedure and Algorithm C) | data/verdicts.tsv; pf6a p.62 |
| [6](#finding-6) | observation | 82 agreeing facets raised to observed; 23 of them carry a note in data/verdicts.tsv | data/verdicts.tsv; data/check-a-after.tsv |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/apply.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf6a-msc-ccs-second-reading/tools/apply.py)
- [`tools/check_a.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf6a-msc-ccs-second-reading/tools/check_a.py)
- [`tools/verdicts.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf6a-msc-ccs-second-reading/tools/verdicts.py)
