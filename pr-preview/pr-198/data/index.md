# Data

> Machine-readable exports of the inventory generated with each build: JSON of every work, section, item, exercise, concept and relation, a SKOS/JSON-LD view of the concepts, the locator index, llms.txt and per-page Markdown.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/data/

Every export is regenerated from the records on each deployment, so it matches the pages. Standing and evidence travel with every assertion; a provisional mapping stays provisional in every format.

| File | Contents |
|---|---|
| [`data/inventory.json`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/data/inventory.json) | works, sections (with named items and exercises), concepts and errata rows, as recorded |
| [`data/concepts.jsonld`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/data/concepts.jsonld) | concepts as SKOS concepts in JSON-LD; mappings and relations as reified statements that keep their standing and evidence |
| [`data/locators.json`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/data/locators.json) | the locator index used by [Find](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/find/) |
| [`llms.txt`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/llms.txt) | an index of the site's pages for language models, linking the Markdown copies |
| [`llms-full.txt`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/llms-full.txt) | every page's Markdown copy in one file |
| `<page>/index.md` | the Markdown copy of any page, beside its HTML |

The canonical records themselves are in the repository: [`inventory/`](https://github.com/spin-arb/knuth-fascicles/tree/master/inventory) (schema in [`inventory/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/README.md)).
