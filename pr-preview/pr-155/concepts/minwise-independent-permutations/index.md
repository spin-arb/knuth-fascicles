# Minwise independent permutations

> A family of permutations of {1..n} in which every element of every subset is equally likely to map to the subset's minimum; a random member gives set sketches that collide with probability equal to the Jaccard index, the basis of minhash similarity estimation.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/concepts/minwise-independent-permutations/

Concept `minwise-independent-permutations`, type mathematical-object.

# Minwise independent permutations

A family of permutations of {1..n} in which every element of every subset is equally likely to map to the subset's minimum; a random member gives set sketches that collide with probability equal to the Jaccard index, the basis of minhash similarity estimation.

- **Record**: `minwise-independent-permutations` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/minwise-independent-permutations.toml))
- **Type**: mathematical-object
- **Aliases**: minhash, Jaccard index

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/works/pf5a/) [§mpr, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/works/pf5a/mpr/exercises/), p. 23 (draft pagination); observed): A family of N permutations of {1..n} is minwise independent if for every subset {a1, ..., ak} and every j, exactly N/k of the permutations make aj pi the minimum of a1 pi, ..., ak pi; a family of 60 permutations of {1..6} (cyclic shifts of ten listed ones) is an example.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/sources/#src-fasc5a-ps-gz) p.23 (exercise 111)

### Results

- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/works/pf5a/) [§mpr, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/works/pf5a/mpr/exercises/), p. 23 (draft pagination); observed): With sketch S_A = min of a pi over a in A for a random pi from such a family, Pr(S_A = S_B) = |A intersect B|/|A union B|, and for three sets |A intersect B intersect C|/|A union B union C|.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/sources/#src-fasc5a-ps-gz) p.23 (exercise 111(b),(c); answer p.43)
- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/works/pf5a/) [§mpr, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/works/pf5a/mpr/exercises/), p. 23 (draft pagination); observed): The family size is a multiple of every k \< n, hence at least lcm(1, 2, ..., n), and minimum-size families can be built by lifting truncated families; a minwise family is also maxwise independent and more.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/sources/#src-fasc5a-ps-gz) p.23 (exercises 112-113)

### History

- **history** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/works/pf5a/) p. 44 (draft pagination); observed): The ratio |A intersect B|/|A union B| is Jaccard's index (Bulletin de la Societe Vaudoise des Sciences Naturelles 37 (1901), 249); minwise independence was introduced by A. Broder in 1997 for web-page similarity; see Broder, Charikar, Frieze and Mitzenmacher, JCSS 60 (2000), 630-659, and independent work of K. Mulmuley, Algorithmica 16 (1996), 450-463. Perfect families are impractical for huge n, but approximate minhash algorithms work well.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/sources/#src-fasc5a-ps-gz) p.44 (answer 111, pp.43-44)

## Where it is treated

| How | Section |
|---|---|
| defined | pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/works/pf5a/mpr/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → attributed-to | `person:a-z-broder` (no concept record yet) | (observed) | pf5a:mpr p.44 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/sources/#src-fasc5a-ps-gz)): answer 111 |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [mpr-first-placements: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/research/crosswalk/mpr-first-placements/) | `research/crosswalk/mpr-first-placements/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/classifications/msc2020/) | [`68W20`](https://zbmath.org/classification/?q=cc%3A68W20) Randomized algorithms | broader external class | (provisional) | code and label 'Randomized algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); placement is a classification judgement: a randomized technique for set sketches |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/classifications/msc2020/) | [`68P20`](https://zbmath.org/classification/?q=cc%3A68P20) Information storage and retrieval of data | related | (provisional) | code and label 'Information storage and retrieval of data' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); placement is a classification judgement: used for similarity of documents in retrieval |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/classifications/msc2020/) | [`05A05`](https://zbmath.org/classification/?q=cc%3A05A05) Permutations, words, matrices | related | (provisional) | code and label 'Permutations, words, matrices' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); placement is a classification judgement: a family of permutations |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/classifications/acm-ccs-2012/) | `10003752.10003809.10010055.10010057` | broader external class | (provisional) | concept 'Theory of computation → Design and analysis of algorithms → Streaming, sublinear and near linear time algorithms → Sketching and sampling' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-08); match strength is a classification judgement: a sketching technique |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/classifications/acm-ccs-2012/) | `10002951.10003317.10003338.10003342` | related | (provisional) | concept 'Information systems → Information retrieval → Retrieval models and ranking → Similarity measures' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-08); match strength is a classification judgement: estimates the Jaccard similarity |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/classifications/wikidata/) | [`Q11091745`](https://www.wikidata.org/wiki/Q11091745) | close match | (provisional) | Wikidata Query Service 2026-12-08: the English Wikipedia article 'MinHash' is about Q11091745 ('MinHash') ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: MinHash rests on min-wise independent permutation families; the record's alias |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/classifications/wikipedia/) | [`en:MinHash`](https://en.wikipedia.org/wiki/MinHash) | close match | (provisional) | article title confirmed as the enwiki sitelink of Q11091745 by the Wikidata Query Service, 2026-12-08 ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: as for the Wikidata facet |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/classifications/wikidata/) | [`Q865360`](https://www.wikidata.org/wiki/Q865360) | related | (provisional) | Wikidata Query Service 2026-12-08: the English Wikipedia article 'Jaccard index' is about Q865360 ('Jaccard index') ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: the Jaccard index is what the sketches estimate (record alias) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/classifications/wikipedia/) | `en:Jaccard index` | related | (provisional) | article title confirmed as the enwiki sitelink of Q865360 by the Wikidata Query Service, 2026-12-08 ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: as for the Wikidata facet |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
