# archival-edition-changes: log

> Investigation research/errata/archival-edition-changes/ of the knuth-fascicles inventory: 4 recorded findings, 1 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/research/errata/archival-edition-changes/

Investigation `research/errata/archival-edition-changes/`.

# archival-edition-changes: log

- **Record**: [`research/errata/archival-edition-changes/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/errata/archival-edition-changes/)
- **Programme**: `errata-resolution`
- **Log**: [`research/errata/archival-edition-changes/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/archival-edition-changes/LOG.md)
- **Data files**: 5

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/errata/archival-edition-changes/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/archival-edition-changes/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | err1-2e, err2-2e and err3-1e are errata to printed earlier editions (Volume 1 2nd ed., Volume 2 2nd ed. printed since January 1981, Volume 3 1st ed. printed since March 1975), in scope for row sets: 507, 725 and 705 dated entries (bug/amendment/plan), keyed to the earlier edition's pages; their 54 plans are next-edition intentions kept as kind plan. | [`research/errata/archival-edition-changes/{LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/archival-edition-changes/{LOG.md),data/decide.out,data/*.heads.tsv}; registry rows err1-2e.ps.gz, err2-2e.ps.gz, err3-1e.ps.gz (digests match) — Assumes: the extractor's heads are complete (independent date-line count agrees up to two moved dates) |
| [2](#finding-2) | observation | A free contents scan of Volume 2, 2nd edition (GBV/TU Ilmenau, catalogued 1981) gives every section start page; its 45 contents entries have the 3rd edition's section numbers and titles, every start after p.1 earlier; all 200 answer-keyed err2-2e heads fall in its Answers (pp.516-658), 32 of them before the 3rd edition's Answers. | sources/registry.tsv row v2e2-contents-scan; [`research/errata/archival-edition-changes/data/contents-v2e2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/archival-edition-changes/data/contents-v2e2.tsv) — Assumes: pagination fixed across 2nd-edition printings since 1981 |
| [3](#finding-3) | observation | No free contents scan was found for Volume 1 2nd ed. or Volume 3 1st ed. in the GVK union catalogue. | [`research/errata/archival-edition-changes/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/archival-edition-changes/LOG.md) (06:45Z) — Assumes: absence in one catalogue only |
| [4](#finding-4) | observation | err3-1e's plan (p.x, 1995) for new Sections 6.2.5 and 6.6 was not carried out in Volume 3's 2nd edition, whose Chapter 6 ends at 6.5. | sources/cache/err3-1e.ps.gz p.x head; [`research/errata/v1-v3-contents-units/data/contents-v3.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/v1-v3-contents-units/data/contents-v3.tsv) |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/decide.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/archival-edition-changes/tools/decide.py)
