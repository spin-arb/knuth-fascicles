# About this inventory

> What this site is, how it relates to Knuth's books, how to read its identifiers and standing marks, where its data and colours come from, and what it does not reproduce.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-140/about/

This is an independent reference to Donald E. Knuth's *The Art of Computer Programming*. It is not affiliated with Knuth, Stanford University or the publisher, and it does not reproduce the books: it records where things are (sections, pages, named algorithms, theorems, exercises), what concepts they treat, how editions correspond and where Knuth's corrections fall, with links to the sources. To read the text, use [Knuth's own pages](https://www-cs-faculty.stanford.edu/~knuth/taocp.html) and the published volumes.

## Three layers, kept apart

- **Knuth's organisation**: works, sections, pages and named items, exactly as printed in each edition. A draft section and its published counterpart are different records.
- **Concepts**: the inventory's own semantic layer, with typed relations (`solves`, `implements`, `variant-of`, …), each carrying its evidence.
- **External classifications**: mappings to MSC2020, ACM CCS, OEIS, Wikidata, Wikipedia and others, with a SKOS match strength. They never replace Knuth's structure.

## Standing

Every record, relation and mapping says what kind of assertion it is:

| Mark | Meaning |
|---|---|
| (observed) | read in a pinned primary source |
| (provisional) | a judgement or secondary source not yet checked by a second reader |
| (conjecture) | plausible, unverified |
| (unknown) | explicitly not established |

Unknown is never “none”: an empty list of exercises with count `unknown` means the count is not established, not that there are no exercises.

## Reading identifiers

| Form | Example | Meaning |
|---|---|---|
| work | `v4f5`, `v4b`, `pf5c` | Volume 4 Fascicle 5; Volume 4B; Pre-fascicle 5c |
| section | `pf5c:7.2.2.1` | Section 7.2.2.1 as it appears in Pre-fascicle 5c |
| item | `pf5c:7.2.2.1:alg-X`, `…:ex-12` | Algorithm X; exercise 12 of that section |
| page | `pf5c p.36` | a page in that work's own pagination |
| concept | `dancing-links` | a concept record |
| erratum | `err4f2.textxt:31` | the 31st entry of Knuth's errata file for Volume 4 Fascicle 2 |

Pages of a pre-fascicle are the draft's own and differ from the published fascicle's. Where an investigation has tested a correspondence (for example by locating the printed errata in the draft), the [lineage](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-140/lineage/) pages show its evidence and its range of validity.

## Mathematics

Mathematical notation in a record is written in TeX between `\(` and `\)` and typeset here with KaTeX; for example, a record writing `\(\binom{n}{k}\)` shows \(\binom{n}{k}\), and `\(O(n \log n)\)` shows \(O(n \log n)\). A dollar sign in a record stays text, because Knuth's own names use it (Algorithm X$). The Markdown copies keep the TeX source.

## Colour and type

The colours follow the physical books, verified from publisher cover images and Knuth's photograph of the series: cream and pale-yellow grounds; one accent per volume (Volume 1 slate, Volume 2 maroon, Volume 3 terracotta, Volume 4 green) carried into its fascicles, sections and items; navy for Volume 1 Fascicle 1's numeral; the boxed sets' navy and gold for the dark theme. Pre-fascicles have no printed covers and are drawn in outline. The values are approximations adjusted for contrast, not reproductions; the sources and samples are recorded in [`site/design/cover-colours.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/site/design/cover-colours.md). No cover artwork or publisher mark is used.

## How the site is made

Every page is generated from the inventory's TOML and TSV records on the repository's master branch by [`site/build.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/site/build.py) and built with Zensical; nothing is maintained by hand except this page's explanations. When new records are merged, the site is rebuilt and published automatically. Machine-readable copies: [llms.txt](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-140/llms.txt), a Markdown copy of each page (`index.md` beside it), and [JSON exports](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-140/data/).

## Copyright

The books, drafts and errata are Knuth's. The inventory publishes factual locators, identifiers, short labels and its own one-sentence descriptions, with links to the sources; it does not transcribe text, exercises or answers. Knuth's TeX errata files are vendored unmodified, as their headers permit, and only their entry heads (locator and date) are shown here. No licence for the inventory's own records has been chosen yet.
