# Nontransitive dice

> Three dice A, B, C with A beating B, B beating C and C beating A, each with probability 5/9 in MPR's first example; Fibonacci-sized dice approach the optimum 1/phi. Related exercises give Lake Wobegon dice (each likelier than not to beat the average) and a nontransitive Bingo.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/concepts/nontransitive-dice/

Concept `nontransitive-dice`, type puzzle.

# Nontransitive dice

Three dice A, B, C with A beating B, B beating C and C beating A, each with probability 5/9 in MPR's first example; Fibonacci-sized dice approach the optimum 1/phi. Related exercises give Lake Wobegon dice (each likelier than not to beat the average) and a nontransitive Bingo.

- **Record**: `nontransitive-dice` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/nontransitive-dice.toml))
- **Type**: puzzle
- **Aliases**: Fibonacci dice, Lake Wobegon dice, Nontransitive Bingo, NanoBingo

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### How it works

- **construction** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf5a/) [§mpr, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf5a/mpr/exercises/), p. 27 (draft pagination); observed): Fibonacci dice: A has F(m-2) faces 1 and F(m-1) faces 4, B has Fm faces 3, C has F(m-1) faces 2 and F(m-2) faces 5; Pr(C \> A) = F(m-2)F(m+1)/Fm^2 with F(m-2)F(m+1) = F(m-1)Fm - (-1)^m. Part (b) has a unique solution using at most six spots per face.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc5a-ps-gz) p.27 (answer 1)

### Results

- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf5a/mpr/), p. 12 (draft pagination); observed): min(Pr(A \> B), Pr(B \> C), Pr(C \> A)) \< 1/phi for any number of faces, so the Fibonacci construction is asymptotically optimal.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc5a-ps-gz) p.12 (exercise 2)

### Examples

- **example** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf5a/mpr/), p. 12 (draft pagination); observed): Three six-sided dice with Pr(A \> B) = Pr(B \> C) = Pr(C \> A) = 5/9; part (b) asks for dice exceeding 5/9; Fibonacci dice with Fm faces achieve F(m-1)/Fm for two pairs and F(m-1)/Fm +- 1/Fm^2 for the third.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc5a-ps-gz) p.12 (exercise 1)
- **example** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf5a/mpr/), p. 12 (draft pagination); observed): Lake Wobegon dice: three dice each beating the average of the three rolls with probability at least 16/27 (exercise 3); Nontransitive Bingo on NanoBingo cards (exercise 4).
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc5a-ps-gz) p.12 (exercises 3-4)

### History

- **history** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf5a/) [§mpr, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf5a/mpr/exercises/), p. 27 (draft pagination); observed): R. P. Savage, Jr., AMM 101 (1994), 429-436 (n faces give 1/phi - O(1/n)); J. Buhler, R. Graham and A. Hales, AMM 125 (2018), 387-399.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc5a-ps-gz) p.27 (answer 1)

## Where it is treated

| How | Section |
|---|---|
| defined | pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf5a/mpr/) |
| defined | v4f5 [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/v4f5/mpr/) |
| defined | v4b [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/v4b/mpr/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → attributed-to | `person:r-p-savage` (no concept record yet) | (observed) | pf5a:mpr p.27 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc5a-ps-gz)): answer 1 |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [mpr-facets-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/research/crosswalk/mpr-facets-second-reader/) | `research/crosswalk/mpr-facets-second-reader/` | 3 observation | 4 |
| [mpr-first-placements: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/research/crosswalk/mpr-first-placements/) | `research/crosswalk/mpr-first-placements/` | – | 1 |
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/classifications/msc2020/) | [`60C05`](https://zbmath.org/classification/?q=cc%3A60C05) Combinatorial probability | broader external class | (observed) | code and label 'Combinatorial probability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); placement is a classification judgement: combinatorial probability of dice; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) code and label 'Combinatorial probability' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.12: nontransitive dice A, B, C each beating the next; match judged agree (match strength remains a classification judgement) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/classifications/msc2020/) | [`00A08`](https://zbmath.org/classification/?q=cc%3A00A08) Recreational mathematics | related | (observed) | code and label 'Recreational mathematics' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); placement is a classification judgement: a recreational subject; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) code and label 'Recreational mathematics' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.12: nontransitive dice A, B, C each beating the next; match judged agree (match strength remains a classification judgement) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/classifications/msc2020/) | [`91A60`](https://zbmath.org/classification/?q=cc%3A91A60) Probabilistic games; gambling | related | (observed) | code and label 'Probabilistic games; gambling' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); placement is a classification judgement: probabilistic games; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) code and label 'Probabilistic games; gambling' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.12: nontransitive dice A, B, C each beating the next; match judged agree (match strength remains a classification judgement) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/classifications/acm-ccs-2012/) | `10002950.10003648` | broader external class | (observed) | concept 'Mathematics of computing → Probability and statistics' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-08); match strength is a classification judgement: a probability example; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) concept 'Mathematics of computing → Probability and statistics' re-read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, fetched afresh, digest checked); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.12: nontransitive dice A, B, C each beating the next; match judged agree (match strength remains a classification judgement) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/classifications/wikidata/) | [`Q591254`](https://www.wikidata.org/wiki/Q591254) | exact match | (observed) | Wikidata Query Service 2026-12-08: the English Wikipedia article 'Intransitive dice' is about Q591254 ('intransitive dice') ([`research/crosswalk/mpr-first-placements/data/wikidata-entitysearch-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-entitysearch-2026-12-08.json)); match strength is a judgement: intransitive dice, the same phenomenon; found by entity search for 'Nontransitive dice'; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) item Q591254 returned as intransitive dice (enwiki 'Intransitive dice'; [`research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json)) in this reader's Wikidata Query Service answer ([`research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json)); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.12: nontransitive dice A, B, C each beating the next; match judged agree (match strength remains a classification judgement) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/classifications/wikipedia/) | `en:Intransitive dice` | exact match | (observed) | article title confirmed as the enwiki sitelink of Q591254 by the Wikidata Query Service, 2026-12-08 ([`research/crosswalk/mpr-first-placements/data/wikidata-entitysearch-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-entitysearch-2026-12-08.json)); match strength is a judgement: as for the Wikidata facet; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) title confirmed as the enwiki sitelink of Q591254 in this reader's Wikidata Query Service answer ([`research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json)); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.12: nontransitive dice A, B, C each beating the next; match judged agree (match strength remains a classification judgement) |
