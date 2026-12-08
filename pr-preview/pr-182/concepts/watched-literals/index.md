# Watched literals (lazy clause data structure)

> Each clause watches one non-false literal; only the clauses watching a literal must be visited when it becomes false, and nothing is updated on backtracking.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/concepts/watched-literals/

Concept `watched-literals`, type data-structure.

# Watched literals (lazy clause data structure)

Each clause watches one non-false literal; only the clauses watching a literal must be visited when it becomes false, and nothing is updated on backtracking.

- **Record**: `watched-literals` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/watched-literals.toml))
- **Type**: data-structure
- **Aliases**: watch lists, lazy data structure (SAT), two-watched-literal scheme

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf6a/7.2.2.2/), p. 30 (draft pagination); observed): In a consistent partial assignment every clause has a non-false literal; keep one of them first in the clause as its 'watchee'. When the watchee becomes false, swap in another non-false literal of the clause; if none exists the clause has become a unit (or empty).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc6a-ps-gz) p.30

### How it works

- **method** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf6a/7.2.2.2/), p. 32 (draft pagination); observed): Unit clauses can be detected by inspecting watches alone (Algorithm D's active ring), as Brown and Purdom showed.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc6a-ps-gz) p.32
- **construction** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf6a/7.2.2.2/), p. 30 (draft pagination); observed): Per literal l a singly linked watch list W_l of the clauses currently watching l; one link per clause, 2n + m links in total, against two links per cell for the doubly linked occurrence lists of Algorithm A.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc6a-ps-gz) p.30
- **invariant** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf6a/7.2.2.2/), p. 30 (draft pagination); observed): Backtracking needs no update of the watch lists: undoing assignments only turns known values into unknown ones, so it never makes a watched literal false. This is why such structures are called lazy, as against the eager structures of Algorithm A.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc6a-ps-gz) p.30

### Limitations

- **limitation** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf6a/7.2.2.2/), p. 31 (draft pagination); observed): No occurrence counts are kept, so pure literals cannot be identified.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc6a-ps-gz) p.31

### History

- **history** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf6a/7.2.2.2/), p. 30 (draft pagination); observed): C. A. Brown and P. W. Purdom, Jr., IEEE Trans. PAMI-4 (1982), 309-316, introduced watched literals.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc6a-ps-gz) p.30

## Where it is treated

| How | Section |
|---|---|
| defined | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf6a/7.2.2.2/) |
| defined | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/v4f6/7.2.2.2/) |
| defined | v4b [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/v4b/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Satisfiability (SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/concepts/satisfiability-problem/) | (observed) | pf6a p.30 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc6a-ps-gz)) |
| → applied-to | [Unit propagation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/concepts/unit-propagation/) | (observed) | pf6a p.32 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc6a-ps-gz)) |
| ← implemented by | [Algorithm 7.2.2.2B (Satisfiability by watching)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/concepts/algorithm-7-2-2-2b/) | (observed) | pf6a p.30-31 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc6a-ps-gz)) |
| ← implemented by | [Algorithm 7.2.2.2C (Satisfiability by CDCL)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/concepts/algorithm-7-2-2-2c/) | (observed) | pf6a p.65-66 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc6a-ps-gz)) |
| ← implemented by | [Algorithm 7.2.2.2D (Satisfiability by cyclic DPLL)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/concepts/algorithm-7-2-2-2d/) | (observed) | pf6a p.32 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc6a-ps-gz)) |
| ← required by | [Conflict-driven clause learning (CDCL)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/concepts/conflict-driven-clause-learning/) | (observed) | pf6a p.65-66 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc6a-ps-gz)) |
| ← required by | [Unit propagation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/concepts/unit-propagation/) | (provisional) | judgement: one of the two mechanisms the pages give (lazy watches, eager BIMP tables) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4b.textxt:73`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/errata/#err4b-textxt-73) | [v4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/v4b/) | p. 214, lines 26 and 27 | algorithm | Replaces the description of what happens when a watched literal becomes false: one tries to find another nonfalse literal to swap into its place. | (observed) |
| [`err4b.textxt:74`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/errata/#err4b-textxt-74) | [v4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/v4b/) | p. 214, bottom line | new-text | Adds a sentence defining W_l, when nonzero, as pointing to the first clause that watches literal l. | (observed) |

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
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/classifications/msc2020/) | [`68P05`](https://zbmath.org/classification/?q=cc%3A68P05) Data structures | broader external class | (observed) | code and label 'Data structures' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p31, match agreed |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/classifications/msc2020/) | [`68R07`](https://zbmath.org/classification/?q=cc%3A68R07) Computational aspects of satisfiability | related | (observed) | code and label 'Computational aspects of satisfiability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p31, match agreed |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/classifications/acm-ccs-2012/) | `10010583.10010717.10010721.10010727` | related | (observed) | concept 'Hardware → Hardware validation → Functional verification → Theorem proving and SAT solving' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p31, match agreed |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/classifications/wikidata/) | [`Q875276`](https://www.wikidata.org/wiki/Q875276) | related | (observed) | Wikidata item 'boolean satisfiability problem' (problem of determining if a Boolean formula could be made true), enwiki sitelink en:Boolean_satisfiability_problem, fetched from Special:EntityData rev 2572851062 2026-12-08T00:39:59Z ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); match strength is a classification judgement: relation applied-to:satisfiability-problem; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item 'boolean satisfiability problem' (problem of determining if a Boolean formula could be made true), enwiki sitelink Boolean satisfiability problem, not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/classifications/wikipedia/) | [`en:Boolean_satisfiability_problem`](https://en.wikipedia.org/wiki/Boolean_satisfiability_problem) | related | (observed) | enwiki sitelink of Wikidata Q875276 ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); same match as the item: relation applied-to:satisfiability-problem; match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page 'Boolean satisfiability problem' is an article, not a redirect, with wikibase_item=Q875276 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
