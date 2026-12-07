# v4f3-concepts-printed

Locates the 43 concept records of pre-fascicles 3a/3b (Sections 7.2.1.3-7.2.1.5) in the printed
Fascicle 3 and gives their MSC2020 facets a second reading, with first ACM CCS placements.
Rule, attempts and sample check: [LOG.md](LOG.md).

- `data/defining-pages.tsv`: each concept's defining draft page and the term looked for there.
- `data/printed-locators.tsv`: printed section, item and page per concept, with standing (`tools/locate.py`).
- `data/facet-review.tsv`: verdict on every provisional MSC2020 facet.
- `data/ccs-placements.tsv`: ACM CCS first placements.
- `tools/apply.py CACHE [--check]`: writes or checks the records; CACHE holds the digest-pinned authority files.
