# Conjugate of a partition

> The partition obtained by transposing the rows and columns of a Ferrers diagram, so conjugation swaps 'number of parts' with 'largest part' (pf3b p.4, Fig. 28(b)); it explains Algorithm 7.2.1.4H's behaviour and makes H a dual of Algorithm 7.2.1.4P.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/concepts/conjugate-partition/

Concept `conjugate-partition`, type mathematical-object.

# Conjugate of a partition

The partition obtained by transposing the rows and columns of a Ferrers diagram, so conjugation swaps 'number of parts' with 'largest part' (pf3b p.4, Fig. 28(b)); it explains Algorithm 7.2.1.4H's behaviour and makes H a dual of Algorithm 7.2.1.4P.

- **Record**: `conjugate-partition` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/conjugate-partition.toml))
- **Type**: mathematical-object
- **Aliases**: transpose partition, alpha^T

## Where it is treated

| How | Section |
|---|---|
| defined | v4f3 [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/v4f3/7.2.1.4/) |
| defined | pf3b [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/pf3b/7.2.1.4/) |
| defined | v4a [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/v4a/7.2.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Ferrers diagram](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/concepts/ferrers-diagram/) | (observed) | pf3b p.4 |
| ← required by | [Algorithm 7.2.1.4H (Partitions into m parts)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/concepts/algorithm-7-2-1-4h/) | (observed) | pf3b p.4: its behaviour is explained by conjugation |
| ← required by | [Gale-Ryser theorem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/concepts/gale-ryser-theorem/) | (observed) | pf3b:7.2.1.4 p.24 ([fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/sources/#src-fasc3b-ps-gz)): kappa^T |
| ← required by | [Majorization of partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/concepts/majorization/) | (observed) | pf3b p.59, answer 54(b),(d): conjugation reverses the order and gives the join |
| ← required by | [Self-conjugate partition](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/concepts/self-conjugate-partition/) | (observed) | pf3b:7.2.1.4 p.18 ([fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/sources/#src-fasc3b-ps-gz)): defined by conjugation |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Exercises

Exercises that the inventory's exercise-semantics records link to this concept, with what each asks. Problems and results are summarised on the exercise pages, in the inventory's own words.

| Exercise | Link | Task | Standing |
|---|---|---|---|
| pf3b [§7.2.1.4 exercise 6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/pf3b/7.2.1.4/exercises/#ex-6-about) | concerns | design | (observed) |
| pf3b [§7.2.1.4 exercise 7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/pf3b/7.2.1.4/exercises/#ex-7-about) | concerns | prove | (observed) |
| pf3b [§7.2.1.4 exercise 8](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/pf3b/7.2.1.4/exercises/#ex-8-about) | concerns | derive | (observed) |
| pf3b [§7.2.1.4 exercise 9](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/pf3b/7.2.1.4/exercises/#ex-9-about) | concerns | prove | (observed) |
| pf3b [§7.2.1.4 exercise 15](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/pf3b/7.2.1.4/exercises/#ex-15-about) | concerns | derive | (observed) |
| pf3b [§7.2.1.4 exercise 43](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/pf3b/7.2.1.4/exercises/#ex-43-about) | uses | derive | (observed) |
| pf3b [§7.2.1.4 exercise 53](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/pf3b/7.2.1.4/exercises/#ex-53-about) | concerns | compute | (observed) |
| pf3b [§7.2.1.4 exercise 54](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/pf3b/7.2.1.4/exercises/#ex-54-about) | concerns | decide, prove, design | (observed) |
| pf3b [§7.2.1.4 exercise 55](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/pf3b/7.2.1.4/exercises/#ex-55-about) | concerns | prove, characterise | (observed) |
| pf3b [§7.2.1.4 exercise 56](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/pf3b/7.2.1.4/exercises/#ex-56-about) | concerns | design | (observed) |
| pf3b [§7.2.1.4 exercise 57](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/pf3b/7.2.1.4/exercises/#ex-57-about) | concerns | prove | (observed) |
| pf3b [§7.2.1.4 exercise 59](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/pf3b/7.2.1.4/exercises/#ex-59-about) | concerns | characterise, compute | (observed) |

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all4a-pre.ps.gz:420`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/errata/#all4a-pre-ps-gz-420) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/v4a/) | p. 755, a better solution to answer 54(b) | answer | A better solution to answer 54(b): via the Ferrers diagram, majorization implies an inequality between sums of min(k, a_j) and min(k, b_j), proved for all k. | (observed) |
| [`err4f3.textxt:139`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/errata/#err4f3-textxt-139) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/v4f3/) | p. 110, improved answer 6 | answer | Answer 6 is rewritten as an algorithm walking the rim of the diagram, with running-time remark. | (observed) |
| [`err4f3.textxt:140`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/errata/#err4f3-textxt-140) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/v4f3/) | p. 110, last line of answer 8 | math | Last line of answer 8 now names the conjugate of the partition. | (observed) |
| [`err4f3.textxt:39`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/errata/#err4f3-textxt-39) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/v4f3/) | p. 40, line 5 before {\eq(11)} | wording | Replaces rows-and-columns transposition by reflecting the Ferrers diagram about its main diagonal. | (observed) |
| [`err4f3.textxt:40`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/errata/#err4f3-textxt-40) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/v4f3/) | p. 40, line 6 after {\eq(11)} | math | The conjugate formula gets the side condition m<n. | (observed) |
| [`err4f3.textxt:51`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/errata/#err4f3-textxt-51) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/v4f3/) | p. 45, line 3 before {\eq(40)} | wording | "By considering" becomes "by transposing". | (observed) |
| [`err4f3.textxt:58`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/errata/#err4f3-textxt-58) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/v4f3/) | p. 50, line 10 | math | The conjugate formula gets the side condition m<n. | (observed) |
| [`err4f3.textxt:61`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/errata/#err4f3-textxt-61) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/v4f3/) | p. 54, new wording for exercise 8 | exercise | Rewords exercise 8 as asking for the rim representation of the conjugate partition. | (observed) |
| [`err4f3.textxt:80`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/errata/#err4f3-textxt-80) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/v4f3/) | p. 60, line 2 of exercise 59 | exercise | Grammar fix in exercise 59 ("the conjugate"). | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [prefascicle-corrections-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/research/crosswalk/prefascicle-corrections-second-reader/) | `research/crosswalk/prefascicle-corrections-second-reader/` | 5 observation, 1 negative | 2 |
| [printed-facets-second-reader: second reading of the facets on printed-work concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/research/crosswalk/printed-facets-second-reader/) | `research/crosswalk/printed-facets-second-reader/` | 3 observation, 1 counterexample, 1 obstruction | 2 |
| [wikidata-7-2-1-generation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/research/crosswalk/wikidata-7-2-1-generation/) | `research/crosswalk/wikidata-7-2-1-generation/` | 3 observation | 4 |
| [concepts-combinations-partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/research/inventory/concepts-combinations-partitions/) | `research/inventory/concepts-combinations-partitions/` | 3 observation, 1 oracle, 1 operation, 1 obstruction | 2 |
| [printed-7-2-1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/research/inventory/printed-7-2-1-concept-locators/) | `research/inventory/printed-7-2-1-concept-locators/` | 5  | 4 |
| [v4f3-concepts-printed: Fascicle 3 concepts located in print, facets second-read](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/research/inventory/v4f3-concepts-printed/) | `research/inventory/v4f3-concepts-printed/` | 3 observation | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/classifications/msc2020/) | [`05A17`](https://zbmath.org/classification/?q=cc%3A05A17) Combinatorial aspects of partitions of integers | broader external class | (observed) | MSC_2020.csv ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)): code exists with this label; classification judgement; second reading 2026-12-07 ([`research/inventory/v4f3-concepts-printed/data/facet-review.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f3-concepts-printed/data/facet-review.tsv)): scope 'Combinatorial aspects of partitions of integers' covers it, broadMatch confirmed |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/classifications/wikidata/) | [`Q20202373`](https://www.wikidata.org/wiki/Q20202373) | related | (observed) | Wikidata item 'Ferrers diagram' (mathematical representation), enwiki sitelink en:Ferrers_diagram, fetched from the Wikidata Query Service 2026-12-07T21:21:15Z ([`research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json)); match strength is a classification judgement: the record's summary: transposing the rows and columns of a Ferrers diagram; second reading 2026-12-08: code re-read in the authority (Wikidata Query Service 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/classifications/wikipedia/) | [`en:Integer_partition#Ferrers_diagram`](https://en.wikipedia.org/wiki/Integer_partition#Ferrers_diagram) | related | (observed) | enwiki sitelink of Wikidata Q20202373 ([`research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json)); same match as the item: the record's summary: transposing the rows and columns of a Ferrers diagram; match strength is a classification judgement; second reading 2026-12-08: en:Ferrers_diagram is a redirect to this section ([`research/crosswalk/printed-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wp-0.json)); corrected, one reader only ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)); further reading 2026-12-08, [`research/crosswalk/prefascicle-corrections-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-corrections-second-reader:) article 'Integer partition' heading or anchor 'Ferrers diagram' found in its raw wikitext (rev 1383144942, sha256 09c3de7c3b49…, 2026-12-08; [`research/crosswalk/prefascicle-corrections-second-reader/data/wikipedia-structure.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-corrections-second-reader/data/wikipedia-structure.tsv)); read on pf3b ([fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/sources/#src-fasc3b-ps-gz), sha256 27406c17…, digest checked) p.4: the anchor is the heading 'Ferrers diagram' in the raw wikitext (en:Ferrers_diagram redirects to it); p.4 obtains the conjugate by transposing the Ferrers diagram, so the diagram section is related; en:Conjugate_partition redirects to the anchor 'Conjugate partitions' of the section 'Conjugate and self-conjugate partitions', a candidate closer facet for a further reader, not added; match agreed by this further reader, so the placement now has two readers; match strength is a classification judgement |
