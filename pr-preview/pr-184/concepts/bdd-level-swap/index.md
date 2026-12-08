# Swapping adjacent levels of a BDD base (Rudell's swap in place)

> Interchanging the order of two adjacent variables in a BDD base by rewriting only the nodes on those two levels: solitary nodes move down, visible ones move up, tangled ones are transmogrified (extended truth table abcd becomes acbd), hidden ones die and newbies may appear; no pointer from outside t

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/concepts/bdd-level-swap/

Concept `bdd-level-swap`, type technique.

# Swapping adjacent levels of a BDD base (Rudell's swap in place)

Interchanging the order of two adjacent variables in a BDD base by rewriting only the nodes on those two levels: solitary nodes move down, visible ones move up, tangled ones are transmogrified (extended truth table abcd becomes acbd), hidden ones die and newbies may appear; no pointer from outside the two levels changes.

- **Record**: `bdd-level-swap` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/bdd-level-swap.toml))
- **Type**: technique
- **Aliases**: swap in place, adjacent variable swap, level exchange, jump-up, jump-down

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf1b/7.1.4/), p. 38 (draft pagination); observed): Before swapping x1 and x2: a top-level node is tangled if it has level-2 descendants, else solitary; a level-2 node is visible if it is a source function, else hidden (reachable only from level 1). Nodes created by the swap are newbies.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc1b-ps-gz) p.38
- **assumption** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf1b/7.1.4/), p. 40 (draft pagination); observed): Works for any adjacent pair xj, xk because the upper levels define source functions for a lower BDD base; all sources keep their memory addresses and sinks their identity.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc1b-ps-gz) p.40

### How it works

- **method** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf1b/7.1.4/), p. 39 (draft pagination); observed): Treat lower nodes as sinks: a source f(x1, x2) has extended truth table abcd = f(0,0) f(0,1) f(1,0) f(1,1); after the swap it is acbd. abcd points to a solitary node when a = b != c = d, to a visible node when a = c != b = d, otherwise to a tangled node (unless all equal). A tangled node with LO = ab, HI = cd becomes LO = ac, HI = bd (newbies, visibles or sinks). (tangled, solitary, visible, hidden) become (tangled, visible, solitary, newbie).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc1b-ps-gz) p.39
- **method** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf1b/7.1.4/), p. 40 (draft pagination); observed): Any reordering is a sequence of adjacent swaps; jump-up brings xk to the top with k - 1 swaps (Theorem J+), jump-down is its inverse (Theorem J-).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc1b-ps-gz) p.40

### Results

- **theorem** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf1b/7.1.4/), p. 39 (draft pagination); observed): The size decreases iff hidden nodes outnumber newbies; with (s, t, v, h, nu) solitary, tangled, visible, hidden and newbie nodes the top two levels end with s + t + v + nu \<= m + 2t nodes for m sources, so one swap at most doubles the size plus the number of sources (p.40).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc1b-ps-gz) p.39

### History

- **history** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf1b/7.1.4/), p. 39 (draft pagination); observed): Richard Rudell, IEEE/ACM ICCAD-93 (1993), 42-47; implementation with Algorithm U conventions and reference counts in exercise 147 (Algorithm T in its answer).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc1b-ps-gz) p.39

## Where it is treated

| How | Section |
|---|---|
| defined | pf1b [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf1b/7.1.4/) |
| defined | v4f1 [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/v4f1/7.1.4/) |
| defined | v4a [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/v4a/7.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [BDD base (shared BDD)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/concepts/bdd-base/) | (observed) | pf1b p.38 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc1b-ps-gz)) |
| → requires | [Unique table](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/concepts/unique-table/) | (observed) | pf1b p.39 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc1b-ps-gz)) |
| ← implemented by | [Algorithm J (Sifting a variable)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/concepts/algorithm-7-1-4j/) | (observed) | pf1b p.41 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc1b-ps-gz)) |
| ← analysed by | [Theorem J- (jump-down can square a BDD base)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/concepts/theorem-7-1-4j-minus/) | (observed) | pf1b p.40 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc1b-ps-gz)) |
| ← analysed by | [Theorem J+ (jump-up at most doubles a BDD base)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/concepts/theorem-7-1-4j-plus/) | (observed) | pf1b p.40 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc1b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f1.textxt:40`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/errata/#err4f1-textxt-40) | [v4f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/v4f1/) | p. 108, line $-6$ | wording | Says transmogrified nodes are turned into (circled) 2-nodes. | (observed) |
| [`err4f1.textxt:41`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/errata/#err4f1-textxt-41) | [v4f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/v4f1/) | p. 108, line $-2$ | wording | Makes the position of a node precise ('above t_2 at the right'). | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [wikidata-oeis-7-1-boolean](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/research/crosswalk/wikidata-oeis-7-1-boolean/) | `research/crosswalk/wikidata-oeis-7-1-boolean/` | 4 observation | 10 |
| [wikidata-oeis-7-1-boolean-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/) | `research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/` | 6 observation, 1 obstruction | 4 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/classifications/msc2020/) | [`68P05`](https://zbmath.org/classification/?q=cc%3A68P05) Data structures | related | (observed) | code and label 'Data structures' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07 ([`research/crosswalk/pf1b-msc-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1b-msc-second-reader)): code and label re-read in MSC_2020.csv (sha256 f7c889354c20…); class scope, parent headings and cross-references checked against the record's located content; placement agreed |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/classifications/acm-ccs-2012/) | `10010583.10010682.10010690` | related | (observed) | concept 'Hardware → Electronic design automation → Logic synthesis' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): concept and path 'Hardware → Electronic design automation → Logic synthesis' re-read in the pinned acm_ccs2012-1626988337597.xml (sha256 49f791172553…, digest checked); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/classifications/wikidata/) | [`Q864155`](https://www.wikidata.org/wiki/Q864155) | related | (observed) | Wikidata item 'binary decision diagram' (data structure), enwiki sitelink en:Binary_decision_diagram, fetched from Special:EntityData rev 2575499174 2026-12-08T05:24:30Z ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); match strength is a classification judgement: an operation on a BDD base; the item is the data structure; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): item Q864155 label 'binary decision diagram' re-read in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf1b p.41 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/classifications/wikipedia/) | [`en:Binary_decision_diagram`](https://en.wikipedia.org/wiki/Binary_decision_diagram) | related | (observed) | enwiki sitelink of Wikidata Q864155 ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); same match as the item: an operation on a BDD base; the item is the data structure; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): title en:Binary_decision_diagram re-read as the enwiki sitelink of the paired item in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf1b p.41 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
