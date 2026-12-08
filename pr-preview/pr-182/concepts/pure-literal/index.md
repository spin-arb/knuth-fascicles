# Pure literal

> A literal whose complement occurs in no (active) clause; it can be set true without loss.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/concepts/pure-literal/

Concept `pure-literal`, type mathematical-object.

# Pure literal

A literal whose complement occurs in no (active) clause; it can be set true without loss.

- **Record**: `pure-literal` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/pure-literal.toml))
- **Type**: mathematical-object

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf6a/7.2.2.2/), p. 29 (draft pagination); observed): If no clause contains ~l, asserting l cannot falsify anything, so l may be assumed true without loss of generality.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc6a-ps-gz) p.29

### How it works

- **method** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf6a/7.2.2.2/), p. 29 (draft pagination); observed): Algorithm A detects pure literals from its occurrence counts and records them with move codes 4 and 5, avoiding a two-way branch.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc6a-ps-gz) p.29

### Results

- **theorem** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf6a/7.2.2.2/), p. 44 (draft pagination); observed): A pure literal is the one-literal case of an autarky.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc6a-ps-gz) p.44

### Limitations

- **limitation** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf6a/7.2.2.2/), p. 31 (draft pagination); observed): Lazy (watched-literal) structures lack the occurrence counts needed to recognise pure literals; in practice the shortcut matters little, since problems it helps are usually solved quickly without it.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc6a-ps-gz) p.31

## Where it is treated

| How | Section |
|---|---|
| defined | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf6a/7.2.2.2/) |
| defined | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/v4f6/7.2.2.2/) |
| defined | v4b [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/v4b/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → specialises | [Autarky](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/concepts/autarky/) | (observed) | pf6a p.44 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc6a-ps-gz)) |
| ← implemented by | [Algorithm 7.2.2.2A (Satisfiability by backtracking)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/concepts/algorithm-7-2-2-2a/) | (observed) | pf6a p.29 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc6a-ps-gz)) |
| ← generalised by | [Autarky](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/concepts/autarky/) | (observed) | pf6a p.44 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc6a-ps-gz)) |
| ← generalised by | [Resolution (inference rule on clauses)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/concepts/resolution-rule/) | (provisional) | judgement: pure-literal elimination is the case q = 0 of variable elimination (pf6a p.60) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4b.textxt:221`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/errata/#err4b-textxt-221) | [v4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/v4b/) | p. 632, in answer 410 | answer | Three corrections in answer 410: an index (x_2 for x_1), the subscripts s_i, and an added pair of unit clauses after which unit propagation and pure-literal removal shrink the encoding. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [wikidata-oeis-7-2-2-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/research/crosswalk/wikidata-oeis-7-2-2-backtracking/) | `research/crosswalk/wikidata-oeis-7-2-2-backtracking/` | 5 observation, 1 obstruction | 7 |
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/classifications/msc2020/) | [`68R07`](https://zbmath.org/classification/?q=cc%3A68R07) Computational aspects of satisfiability | related | (observed) | code and label 'Computational aspects of satisfiability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p29, match agreed |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/classifications/wikidata/) | [`Q14235582`](https://www.wikidata.org/wiki/Q14235582) | broader external class | (observed) | Wikidata item 'literal' (in logic, atomic formula (atom) or its negation), enwiki sitelink en:Literal_(mathematical_logic), fetched from Special:EntityData rev 2526610921 2026-12-08T00:39:59Z ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); match strength is a classification judgement: a pure literal is a literal (the record's definition); second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item 'literal' (in logic, atomic formula (atom) or its negation), enwiki sitelink Literal (mathematical logic), not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/classifications/wikipedia/) | [`en:Literal_(mathematical_logic)`](https://en.wikipedia.org/wiki/Literal_(mathematical_logic)) | broader external class | (observed) | enwiki sitelink of Wikidata Q14235582 ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); same match as the item: a pure literal is a literal (the record's definition); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page 'Literal (mathematical logic)' is an article, not a redirect, with wikibase_item=Q14235582 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
