# Sweet Boolean function

> A monotone Boolean function whose BDD is identical to the ZDD of its prime implicants; characterised recursively by Theorem S, and including every graph's connectedness function (Corollary S).

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/concepts/sweet-boolean-function/

Concept `sweet-boolean-function`, type mathematical-object.

# Sweet Boolean function

A monotone Boolean function whose BDD is identical to the ZDD of its prime implicants; characterised recursively by Theorem S, and including every graph's connectedness function (Corollary S).

- **Record**: `sweet-boolean-function` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/sweet-boolean-function.toml))
- **Type**: mathematical-object
- **Aliases**: sweet function

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf1b/7.1.4/), p. 54 (draft pagination); observed): f is sweet if it is monotone and the ZDD for PI(f) is exactly the BDD for f; constants are sweet. Example: x1 OR (x2 AND x3) and \<x1x2x3\> are sweet; g = (x1 AND x3) OR x2 is not (its BDD and PI-ZDD differ).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc1b-ps-gz) p.54

### Examples

- **example** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf1b/7.1.4/), p. 54 (draft pagination); observed): The BDD of Fig. 22 for the 431 connected spanning subgraphs of P3xP3 is also the ZDD of its 192 spanning trees.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc1b-ps-gz) p.54; recomputed by [`research/inventory/pf1b-bdd/tools/verify_numbers.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1b-bdd/tools/verify_numbers.py) (line 'G(z) coefficients z^8..z^12')

## Where it is treated

| How | Section |
|---|---|
| defined | pf1b [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf1b/7.1.4/) |
| defined | v4f1 [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/v4f1/7.1.4/) |
| defined | v4a [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/v4a/7.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Prime implicants as a ZDD family](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/concepts/prime-implicant/) | (observed) | pf1b p.54 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc1b-ps-gz)) |
| → requires | [Theorem S (characterisation of sweet functions)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/concepts/theorem-7-1-4s/) | (observed) | pf1b p.54 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc1b-ps-gz)) |
| ← exemplified by | [Corollary S (graph connectedness functions are sweet)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/concepts/corollary-7-1-4s/) | (observed) | pf1b p.54 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc1b-ps-gz)) |
| ← proved by | [Theorem S (characterisation of sweet functions)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/concepts/theorem-7-1-4s/) | (observed) | pf1b p.54 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc1b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f1.textxt:49`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/errata/#err4f1-textxt-49) | [v4f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/v4f1/) | p. 124, line 12 | wording | Names the function f in the definition of a sweet function. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-1-boolean](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/research/crosswalk/wikidata-oeis-7-1-boolean/) | `research/crosswalk/wikidata-oeis-7-1-boolean/` | 4 observation | 10 |
| [wikidata-oeis-7-1-boolean-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/) | `research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/` | 6 observation, 1 obstruction | 4 |
| [pf1b-bdd](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/research/inventory/pf1b-bdd/) | `research/inventory/pf1b-bdd/` | 9 observation, 4 next, 1 obstruction | 5 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/classifications/msc2020/) | [`06E30`](https://zbmath.org/classification/?q=cc%3A06E30) Boolean functions | related | (observed) | code and label 'Boolean functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07 ([`research/crosswalk/pf1b-msc-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1b-msc-second-reader)): code and label re-read in MSC_2020.csv (sha256 f7c889354c20…); class scope, parent headings and cross-references checked against the record's located content; placement agreed |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/classifications/wikidata/) | [`Q942353`](https://www.wikidata.org/wiki/Q942353) | broader external class | (observed) | Wikidata item 'Boolean function' (any mathematical function with Boolean arguments and result), enwiki sitelink en:Boolean_function, fetched from Special:EntityData rev 2547076852 2026-12-08T05:24:30Z ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); match strength is a classification judgement: sweet functions are a class of monotone Boolean functions; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): item Q942353 label 'Boolean function' re-read in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf1b p.54 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/classifications/wikipedia/) | [`en:Boolean_function`](https://en.wikipedia.org/wiki/Boolean_function) | broader external class | (observed) | enwiki sitelink of Wikidata Q942353 ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); same match as the item: sweet functions are a class of monotone Boolean functions; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): title en:Boolean_function re-read as the enwiki sitelink of the paired item in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf1b p.54 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
