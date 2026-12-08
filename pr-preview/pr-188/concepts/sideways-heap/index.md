# Sideways heap

> Harel's implicit binary tree on the positive integers, with node j at height rho j and inorder equal to numeric order; parents, children, ancestors and nearest common ancestors come from a few bitwise operations.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/concepts/sideways-heap/

Concept `sideways-heap`, type data-structure.

# Sideways heap

Harel's implicit binary tree on the positive integers, with node j at height rho j and inorder equal to numeric order; parents, children, ancestors and nearest common ancestors come from a few bitwise operations.

- **Record**: `sideways-heap` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/sideways-heap.toml))
- **Type**: data-structure
- **Aliases**: Harel's sideways heap, implicit inorder tree

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf1a/7.1.3/), p. 32 (draft pagination); observed): An implicit binary tree on the positive integers (D. Harel 1980): leaves are the odd numbers, their parents the odd multiples of 2, grandparents odd multiples of 4, so node j stands at height rho j and the inorder (symmetric order) is 1, 2, 3, ... (pf1a p.32-33, Fig. (133) for n = 10, where reaching a parent may exceed n, e.g. 10 -\> 12 -\> 8). The n = 1 case has infinitely many leaves and no root.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc1a-ps-gz) p.32-33

### Results

- **formula** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf1a/7.1.3/), p. 32 (draft pagination); observed): Navigation with k = j & -j: parent (j - k) | (k \<\< 1) (eq. (134)); children j - (k \>\> 1) and j + (k \>\> 1) for even j (eq. (135)); descendants form the interval \[j - 2^(rho j) + 1 .. j + 2^(rho j) - 1\], a complete tree of 2^(1 + rho j) - 1 nodes (eq. (136)); ancestor at height h \>= rho j: (j | (1 \<\< h)) & -(1 \<\< h) = ((j \>\> h) | 1) \<\< h (eq. (137)).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc1a-ps-gz) p.32, p.33
- **formula** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf1a/7.1.3/), p. 33 (draft pagination); observed): Nearest common ancestor l of nodes i \<= j: rho l = max{rho x : i \<= x \<= j} = lambda(j & -i) (eq. (138), exercise 146), then apply (137). Contrast the ordinary heap (eq. (132)): parent j \>\> 1, children 2j, 2j + 1.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc1a-ps-gz) p.33, p.32

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf1a/7.1.3/) |
| defined | v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/v4f1/7.1.3/) |
| defined | v4a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/v4a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Ruler function rho x](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/concepts/ruler-function/) | (observed) | pf1a p.32-33 eqs. (134)-(137) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc1a-ps-gz)) |
| → requires | [Binary logarithm lambda x = floor(lg x)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/concepts/binary-logarithm-function/) | (observed) | pf1a p.33 eq. (138) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc1a-ps-gz)) |
| → applied-to | [Nearest common ancestor problem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/concepts/nearest-common-ancestor-problem/) | (observed) | pf1a p.33 eq. (138) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc1a-ps-gz)) |
| ← implemented by | [Algorithm 7.1.3V (Nearest common ancestors, Schieber-Vishkin)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/concepts/algorithm-7-1-3v/) | (observed) | pf1a p.33-35 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc1a-ps-gz)) |
| ← implemented by | [Navigation pile](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/concepts/navigation-pile/) | (observed) | pf1a p.35 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f1.textxt:16`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/errata/#err4f1-textxt-16) | [v4f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/v4f1/) | p. 33, line 5 | wording | Adds a remark that descendants of a node in the sideways-heap tree include the node itself. | (observed) |
| [`err4f1.textxt:17`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/errata/#err4f1-textxt-17) | [v4f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/v4f1/) | p. 33, line $-13$ | wording | Makes the definition of 'ancestor' explicitly inclusive. | (observed) |
| [`err4f1.textxt:18`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/errata/#err4f1-textxt-18) | [v4f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/v4f1/) | p. 33, line $-2$ | wording | States that ancestor means inclusive ancestor in the following sentence. | (observed) |
| [`err4f3.textxt:117`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/errata/#err4f3-textxt-117) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/v4f3/) | p. 90, addendum to answer 19 | new-text | Adds that the left-child/right-sibling form of the infinite tree is the sideways heap. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-1-boolean](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/research/crosswalk/wikidata-oeis-7-1-boolean/) | `research/crosswalk/wikidata-oeis-7-1-boolean/` | 4 observation | 10 |
| [wikidata-oeis-7-1-boolean-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/) | `research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/` | 6 observation, 1 obstruction | 4 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/classifications/msc2020/) | [`68P05`](https://zbmath.org/classification/?q=cc%3A68P05) Data structures | broader external class | (observed) | code and label 'Data structures' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.32, p.33: the sideways heap, an implicit binary tree on the positive integers; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'Data structures' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/classifications/msc2020/) | [`05C05`](https://zbmath.org/classification/?q=cc%3A05C05) Trees | related | (observed) | code and label 'Trees' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.32, p.33: the sideways heap, an implicit binary tree on the positive integers; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'Trees' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/classifications/acm-ccs-2012/) | `10003752.10003809.10010031` | related | (observed) | concept 'Theory of computation → Design and analysis of algorithms → Data structures design and analysis' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.32, p.33: the sideways heap, an implicit binary tree on the positive integers; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: concept 'Theory of computation → Design and analysis of algorithms → Data structures design and analysis' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/classifications/wikidata/) | [`Q16707838`](https://www.wikidata.org/wiki/Q16707838) | related | (observed) | Wikidata item 'implicit data structure' (data structure that stores very little information other than the main or required data), enwiki sitelink en:Implicit_data_structure, fetched from Special:EntityData rev 2575710166 2026-12-08T05:24:30Z ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); match strength is a classification judgement: an implicit tree; the item is implicit data structures in general; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): item Q16707838 label 'implicit data structure' re-read in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf1a p.32, pf1a p.33 (data/probe.txt); match judged agree (note: the record's 'implicit binary tree' (pf1a pp.32-33) could license broadMatch to implicit data structures, but the sideways heap is a numbering of an infinite tree rather than stored data, so relatedMatch stands); match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/classifications/wikipedia/) | [`en:Implicit_data_structure`](https://en.wikipedia.org/wiki/Implicit_data_structure) | related | (observed) | enwiki sitelink of Wikidata Q16707838 ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); same match as the item: an implicit tree; the item is implicit data structures in general; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): title en:Implicit_data_structure re-read as the enwiki sitelink of the paired item in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf1a p.32, pf1a p.33 (data/probe.txt); match judged agree (note: the record's 'implicit binary tree' (pf1a pp.32-33) could license broadMatch to implicit data structures, but the sideways heap is a numbering of an infinite tree rather than stored data, so relatedMatch stands); match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
