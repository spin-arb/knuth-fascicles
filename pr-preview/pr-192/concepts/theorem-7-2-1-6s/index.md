# Theorem 7.2.1.6S (Sekanina: the cube of a connected graph is Hamiltonian)

> Every connected graph's vertices can be listed cyclically with consecutive vertices at distance at most 3; for n > 2 this says G^3 is Hamiltonian. Proof: traverse a spanning tree in prepostorder. It guarantees a 'quasi-Gray code' for any family of patterns connected by short moves.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/theorem-7-2-1-6s/

Concept `theorem-7-2-1-6s`, type theorem.

# Theorem 7.2.1.6S (Sekanina: the cube of a connected graph is Hamiltonian)

Every connected graph's vertices can be listed cyclically with consecutive vertices at distance at most 3; for n > 2 this says G^3 is Hamiltonian. Proof: traverse a spanning tree in prepostorder. It guarantees a 'quasi-Gray code' for any family of patterns connected by short moves.

- **Record**: `theorem-7-2-1-6s` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/theorem-7-2-1-6s.toml))
- **Type**: theorem
- **Aliases**: Theorem S (7.2.1.6), Sekanina's theorem

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **assumption** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf4a/7.2.1.6/), p. 30 (draft pagination); observed): Use as a general quasi-Gray code: form the graph of all patterns with edges between 'close' patterns; if it is connected, all patterns can be listed with each step a composition of at most three close moves.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc4a-ps-gz) p.30

### Results

- **theorem** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf4a/7.2.1.6/), p. 30 (draft pagination); observed): The vertices of any connected graph can be listed in a cyclic order v0...v_{n-1} such that dist(v_k, v_{(k+1) mod n}) \<= 3 for all k; equivalently, for n \> 2 the cube G^3 (u - v iff a path of length \<= 3) is Hamiltonian.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc4a-ps-gz) p.30
- **proof** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf4a/7.2.1.6/), p. 30 (draft pagination); observed): Take a spanning tree and list it in prepostorder; consecutive nodes are at most three steps apart, including the wrap-around.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc4a-ps-gz) p.30

### Limitations

- **limitation** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf4a/) [§7.2.1.6, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf4a/7.2.1.6/exercises/), p. 44 (draft pagination); observed): Squares are not enough: exercise 120 asks whether bridgeless connectivity suffices for G^2 Hamiltonian, and exercise 121 (F. Neuman 1964) characterises trees whose square has a Hamiltonian path; T^2 has a Hamiltonian cycle iff T is a caterpillar.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc4a-ps-gz) p.44; exercises 120-121 p.44; answer 121

### History

- **history** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf4a/7.2.1.6/), p. 30 (draft pagination); observed): Milan Sekanina, Spisy Prirodovedecke Fakulty University v Brne, No. 412 (1960).
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc4a-ps-gz) p.30

## Where it is treated

| How | Section |
|---|---|
| defined | pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf4a/7.2.1.6/) |
| defined | `v4f4:7.2.1.6:thm-S` (no unit record yet) |
| defined | `v4a:7.2.1.6:thm-S` (no unit record yet) |
| defines (unit record) | v4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/v4a/7.2.1.6/) |
| defines (unit record) | v4f4 [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/v4f4/7.2.1.6/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Prepostorder and postpreorder traversal](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/prepostorder/) | (observed) | pf4a p.30 proof ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc4a-ps-gz)) |
| → requires | [Spanning trees of a graph](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/spanning-tree/) | (observed) | pf4a p.30 proof ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc4a-ps-gz)) |
| → generalises | [Hamiltonian path and cycle problems](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/hamiltonian-cycle-problem/) | (observed) | pf4a p.30: Hamiltonicity of G^3 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc4a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f4.textxt:21`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/errata/#err4f4-textxt-21) | [v4f4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/v4f4/) | p. 32, line 16 | bibliography | Corrects the end page of Sekanina's 1960 Brno citation (draft page 29 gives 137-142). | (observed) |
| [`err4f4.textxt:22`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/errata/#err4f4-textxt-22) | [v4f4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/v4f4/) | p. 32, lines 19--21 | typo | States that the text of Theorem S should be set in slanted type. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf4a-facets-confirm: second reading of the pf4a (7.2.1.6) facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/research/crosswalk/pf4a-facets-confirm/) | `research/crosswalk/pf4a-facets-confirm/` | 3 observation, 1 obstruction | 1 |
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [pf4a-trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/research/inventory/pf4a-trees/) | `research/inventory/pf4a-trees/` | 9 observation, 4 next, 2 gap | 6 |
| [printed-v4f4-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/research/inventory/printed-v4f4-concept-locators/) | `research/inventory/printed-v4f4-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/classifications/msc2020/) | [`05C45`](https://zbmath.org/classification/?q=cc%3A05C45) Eulerian and Hamiltonian graphs | broader external class | (observed) | code and label 'Eulerian and Hamiltonian graphs' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: code and label re-read in the pinned file (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/classifications/msc2020/) | [`05C76`](https://zbmath.org/classification/?q=cc%3A05C76) Graph operations (line graphs, products, etc.) | related | (observed) | code and label 'Graph operations (line graphs, products, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: code and label re-read in the pinned file (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/classifications/acm-ccs-2012/) | `10002950.10003624.10003633.10003640` | related | (observed) | concept 'Mathematics of computing → Discrete mathematics → Graph theory → Paths and connectivity problems' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: concept id and prefLabel path re-read in the pinned file (ACM CCS 2012 SKOS sha256 49f791172553…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/classifications/wikidata/) | [`Q5597091`](https://www.wikidata.org/wiki/Q5597091) | related | (observed) | Wikidata item for the English Wikipedia article 'Graph power' (Wikidata Query Service, [`research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json)); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item 'graph power' (graph operation), enwiki sitelink Graph power, not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/classifications/wikipedia/) | `en:Graph power` | related | (observed) | article title confirmed as a sitelink of Q5597091 in [`research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page 'Graph power' is an article, not a redirect, with wikibase_item=Q5597091 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/classifications/wikidata/) | [`Q5458529`](https://www.wikidata.org/wiki/Q5458529) | related | (observed) | Wikidata item for the English Wikipedia article 'Fleischner's theorem' (Wikidata Query Service, [`research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json)); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item 'Fleischner's theorem' (theorem on Hamiltonian graphs), enwiki sitelink Fleischner's theorem, not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/classifications/wikipedia/) | `en:Fleischner's theorem` | related | (observed) | article title confirmed as a sitelink of Q5458529 in [`research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page 'Fleischner's theorem' is an article, not a redirect, with wikibase_item=Q5458529 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
