# Counting Boolean functions by class (Tables 3-5)

> Counts of arbitrary, self-dual, monotone, monotone self-dual, Horn, Krom, threshold, symmetric and canalizing functions of n <= 6 variables, as functions, up to permutation of variables, and up to complementation and permutation; all printed values are reproducible exactly from the definitions.

Source page: https://spin-arb.github.io/knuth-fascicles/concepts/boolean-function-classification/

Concept `boolean-function-classification`, type mathematical-object.

# Counting Boolean functions by class (Tables 3-5)

Counts of arbitrary, self-dual, monotone, monotone self-dual, Horn, Krom, threshold, symmetric and canalizing functions of n <= 6 variables, as functions, up to permutation of variables, and up to complementation and permutation; all printed values are reproducible exactly from the definitions.

- **Record**: `boolean-function-classification` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/boolean-function-classification.toml))
- **Type**: mathematical-object
- **Aliases**: NPN equivalence, NP equivalence, canalizing function, forcing function, Boolean function equivalence classes

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf0b](https://spin-arb.github.io/knuth-fascicles/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/works/pf0b/7.1.1/), p. 32 (draft pagination); observed): Canalizing (forcing) functions: n = 0, or some variable xj whose value 0 or whose value 1 makes f constant; introduced by Stuart Kauffman (1972, 1974), important in chemistry and biology (exercises 125-129).
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc0b-ps-gz) p.32

### Results

- **formula** ([pf0b](https://spin-arb.github.io/knuth-fascicles/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/works/pf0b/7.1.1/), p. 33 (draft pagination); provisional): Horn(n) = 2 M(n), M the number of Moore families (OEIS A102896), and the Table 3 and Table 5 arbitrary rows equal OEIS A000609 (threshold) and A000370 (NPN classes) terms.
  Evidence: [`research/inventory/pf0b-boolean-basics/data/oeis_match-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0b-boolean-basics/data/oeis_match-output.txt); second reading 2026-12-08: Horn = 2 x (AND-closed families containing 1..1) reproduced for n <= 4 ([`research/verify/pf0b-content-second-reader/data/extras-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf0b-content-second-reader/data/extras-output.txt)); the OEIS identifications were not re-fetched

### Cost and measurements

- **data** ([pf0b](https://spin-arb.github.io/knuth-fascicles/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/works/pf0b/7.1.1/), p. 32 (draft pagination); observed): Table 3 counts functions of n = 0..6 variables by class, Table 4 classes under permutation of variables, Table 5 classes under permutation, complementation of variables and complementation of the function; under the last, the 256 functions of three variables fall into 14 classes, listed with representatives and class sizes in (95).
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc0b-ps-gz) p.32-33
- **data** ([pf0b](https://spin-arb.github.io/knuth-fascicles/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/works/pf0b/7.1.1/), p. 33 (draft pagination); observed): Recomputed: every printed value of Tables 3-5 for n \<= 5 and (95)'s class sizes, from the definitions (exhaustively over all 2^32 functions at n = 5); for n = 6 every arbitrary, self-dual and canalizing entry of Tables 3-5 (Burnside's lemma over conjugacy classes, with canalizing functions by inclusion-exclusion over the 2n constant-cofactor events and a parity union-find), Table 3's monotone and both entries, and Table 5's both entry. No disagreement.
  Evidence: [`research/inventory/pf0b-boolean-basics/data/tables_small-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0b-boolean-basics/data/tables_small-output.txt), data/boolcount-n5-output.txt, data/burnside-output.txt; data/table5_both-output.txt; second reading 2026-12-08: every value of Tables 3-5 (p.33) and the class sizes of (95) (p.32) re-read in the pinned draft (text layer; fasc0b.ps.gz digest checked) and reproduced by independent code (lists by top-variable splitting, explicit orbits, Burnside with signed union-find and inclusion-exclusion; [`research/verify/pf0b-content-second-reader/data/tables-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf0b-content-second-reader/data/tables-output.txt), extras-output.txt)
- **data** ([pf0b](https://spin-arb.github.io/knuth-fascicles/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/works/pf0b/7.1.1/), p. 33 (draft pagination); provisional): The row 'both' means different things in different tables: in Tables 3 and 4 it counts monotone self-dual functions (2646 and 30 at n = 6, OEIS A008840 for Table 4), but in Table 5 it counts self-dual threshold functions (21 classes at n = 6, OEIS A001532, which continues with answer 123's 135 and 2470). The two readings agree for n \<= 5 and split at n = 6, where 1684 of the 2646 monotone self-dual functions are threshold, in 21 classes. Answer 123 supports the Table 5 reading.
  Evidence: [`research/inventory/pf0b-boolean-basics/data/table5_both-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0b-boolean-basics/data/table5_both-output.txt); data/oeis_match-output.txt; second reading 2026-12-08: reproduced independently (2646 monotone self-dual, 1684 threshold among them, 30 and 21 S6-classes, 21 NPN classes; [`research/verify/pf0b-content-second-reader/data/orb6-classes-*.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf0b-content-second-reader/data/orb6-classes-*.txt)); the reading of 'both' remains an interpretation, not printed

### Limitations

- **limitation** ([pf0b](https://spin-arb.github.io/knuth-fascicles/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/works/pf0b/7.1.1/), p. 33 (draft pagination); provisional): Not recomputed here: the n = 6 entries for Horn, Krom and threshold functions in Tables 3 and 4, monotone in Table 4, threshold in Table 5 (the threshold and Horn n = 6 values match OEIS terms only).
  Evidence: [`research/inventory/pf0b-boolean-basics/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0b-boolean-basics/LOG.md)

## Where it is treated

| How | Section |
|---|---|
| defined | pf0b [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/works/pf0b/7.1.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Self-dual Boolean functions](https://spin-arb.github.io/knuth-fascicles/concepts/self-dual-boolean-function/) | (observed) | pf0b p.33 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc0b-ps-gz)) |
| → requires | [Horn clauses and Horn functions](https://spin-arb.github.io/knuth-fascicles/concepts/horn-function/) | (observed) | pf0b p.33 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc0b-ps-gz)) |
| → requires | [Krom clauses and Krom functions (2CNF)](https://spin-arb.github.io/knuth-fascicles/concepts/krom-function/) | (observed) | pf0b p.33 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc0b-ps-gz)) |
| → requires | [Threshold functions](https://spin-arb.github.io/knuth-fascicles/concepts/threshold-function/) | (observed) | pf0b p.33 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc0b-ps-gz)) |
| → requires | [Symmetric Boolean functions](https://spin-arb.github.io/knuth-fascicles/concepts/symmetric-boolean-function/) | (observed) | pf0b p.33 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc0b-ps-gz)) |
| → requires | [Monotone Boolean functions](https://spin-arb.github.io/knuth-fascicles/concepts/monotone-boolean-function/) | (observed) | pf0b p.33 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc0b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all4a-pre.ps.gz:307`](https://spin-arb.github.io/knuth-fascicles/errata/#all4a-pre-ps-gz-307) | [v4a](https://spin-arb.github.io/knuth-fascicles/works/v4a/) | p. 581, near the top | table | Counts of function classes with cost 6 and 7 near the top of page 581 are corrected (353 to 354 and 99 to 98, with their sizes), crediting E. Testa's 2019 verification. | (observed) |
| [`err4f0.textxt:31`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f0-textxt-31) | [v4f0](https://spin-arb.github.io/knuth-fascicles/works/v4f0/) | p. 49, in the heading line of Table 1 | table | Heading of Table 1 (the sixteen two-variable operations) now announces new and old notations. | (observed) |
| [`err4f0.textxt:32`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f0-textxt-32) | [v4f0](https://spin-arb.github.io/knuth-fascicles/works/v4f0/) | p. 49, in Table 1 | table | Table 1 gains the names first dictator and second dictator for the left and right projection rows. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [wikidata-oeis-7-1-boolean](https://spin-arb.github.io/knuth-fascicles/research/crosswalk/wikidata-oeis-7-1-boolean/) | `research/crosswalk/wikidata-oeis-7-1-boolean/` | 4 observation | 10 |
| [pf0b-boolean-basics](https://spin-arb.github.io/knuth-fascicles/research/inventory/pf0b-boolean-basics/) | `research/inventory/pf0b-boolean-basics/` | 6 observation, 4 next, 2 operation | 12 |
| [pf0b-content-second-reader](https://spin-arb.github.io/knuth-fascicles/research/verify/pf0b-content-second-reader/) | `research/verify/pf0b-content-second-reader/` | 3 observation | 5 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/classifications/msc2020/) | [`06E30`](https://zbmath.org/classification/?q=cc%3A06E30) Boolean functions | broader external class | (observed) | code and label 'Boolean functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched again 2026-12-06 with the same digest); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): code and label 'Boolean functions' re-read in the pinned MSC_2020.csv (sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/classifications/msc2020/) | [`05A15`](https://zbmath.org/classification/?q=cc%3A05A15) Exact enumeration problems, generating functions | related | (observed) | code and label 'Exact enumeration problems, generating functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched again 2026-12-06 with the same digest); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): code and label 'Exact enumeration problems, generating functions' re-read in the pinned MSC_2020.csv (sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/classifications/msc2020/) | [`05E18`](https://zbmath.org/classification/?q=cc%3A05E18) Group actions on combinatorial structures | related | (observed) | code and label 'Group actions on combinatorial structures' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched again 2026-12-06 with the same digest); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): code and label 'Group actions on combinatorial structures' re-read in the pinned MSC_2020.csv (sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/classifications/oeis/) | [`A000370`](https://oeis.org/A000370) | related | (observed) | entry name 'Number of NPN-equivalence classes of Boolean functions of n or fewer variables.' read in the OEIS JSON response of 2026-12-06 ([`research/inventory/pf0b-boolean-basics/data/oeis/A000370.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0b-boolean-basics/data/oeis/A000370.json)); terms compared in data/oeis_match-output.txt; match strength is a judgement; match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): entry name 'Number of NPN-equivalence classes of Boolean functions of n or fewer variables.' re-read in the OEIS JSON fetched 2026-12-08 (digest in [`research/crosswalk/prefascicle-facets-second-reader/data/pins.sha256`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/pins.sha256)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/classifications/oeis/) | [`A001532`](https://oeis.org/A001532) | related | (observed) | entry name 'Number of NP-equivalence classes of self-dual threshold functions of n or fewer variables;' read in the OEIS JSON response of 2026-12-06 ([`research/inventory/pf0b-boolean-basics/data/oeis/A001532.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0b-boolean-basics/data/oeis/A001532.json)); terms compared in data/oeis_match-output.txt; match strength is a judgement; match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): entry name 'Number of NP-equivalence classes of self-dual threshold functions of n or fewer variables; number of majority (i.e., decisive and weighted) games with n players.' re-read in the OEIS JSON fetched 2026-12-08 (digest in [`research/crosswalk/prefascicle-facets-second-reader/data/pins.sha256`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/pins.sha256)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/classifications/oeis/) | [`A008840`](https://oeis.org/A008840) | related | (observed) | entry name 'Number of monotone self-dual Boolean functions of n variables that are inequivalent under ' read in the OEIS JSON response of 2026-12-06 ([`research/inventory/pf0b-boolean-basics/data/oeis/A008840.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0b-boolean-basics/data/oeis/A008840.json)); terms compared in data/oeis_match-output.txt; match strength is a judgement; match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): entry name 'Number of monotone self-dual Boolean functions of n variables that are inequivalent under the symmetric group.' re-read in the OEIS JSON fetched 2026-12-08 (digest in [`research/crosswalk/prefascicle-facets-second-reader/data/pins.sha256`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/pins.sha256)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/classifications/wikidata/) | [`Q942353`](https://www.wikidata.org/wiki/Q942353) | related | (provisional) | Wikidata item 'Boolean function' (any mathematical function with Boolean arguments and result), enwiki sitelink en:Boolean_function, fetched from Special:EntityData rev 2547076852 2026-12-08T05:24:30Z ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); match strength is a classification judgement: counts Boolean functions by class; the item is the general notion |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/classifications/wikipedia/) | [`en:Boolean_function`](https://en.wikipedia.org/wiki/Boolean_function) | related | (provisional) | enwiki sitelink of Wikidata Q942353 ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); same match as the item: counts Boolean functions by class; the item is the general notion |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
