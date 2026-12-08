# Prime implicants as a ZDD family

> For a monotone Boolean function, the prime implicants are its minimal solutions; regarded as a family of sets they obey PI(f) = PI(f0) union (e1 join (PI(f1) minus PI(f0))), which defines their ZDD recursively and lets BDD and ZDD nodes share one store.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/concepts/prime-implicant/

Concept `prime-implicant`, type mathematical-object.

# Prime implicants as a ZDD family

For a monotone Boolean function, the prime implicants are its minimal solutions; regarded as a family of sets they obey PI(f) = PI(f0) union (e1 join (PI(f1) minus PI(f0))), which defines their ZDD recursively and lets BDD and ZDD nodes share one store.

- **Record**: `prime-implicant` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/prime-implicant.toml))
- **Type**: mathematical-object
- **Aliases**: PI(f), minimal solutions, disjunctive prime form

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf1b/7.1.4/), p. 53 (draft pagination); observed): By Theorem 7.1.1Q a monotone f has a unique shortest OR-of-ANDs, the disjunction of its prime implicants; x(i1) AND ... AND x(is) is a prime implicant iff e(i1) join ... join e(is) is a minimal solution (f(x') = 1 and x' \<= x imply x' = x). A shorter implicant absorbs a longer one.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc1b-ps-gz) p.53
- **definition** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf0b/7.1.1/), p. 8 (draft pagination); observed): Origin of the notion in Section 7.1.1: an implicant from which no literal can be removed (Quine 1952); geometrically a maximal subcube inside f's true points; the disjunctive prime form is the OR of all of them, and for monotone f it is the unique shortest DNF (Theorem Q).
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc0b-ps-gz) p.8-9

### How it works

- **method** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf1b/7.1.4/), p. 54 (draft pagination); observed): BDD nodes (for f) and ZDD nodes (for PI) can coexist in one base, sharing identical (V, LO, HI) nodes, provided memos record which kind of fact they state and variables are not reordered.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc1b-ps-gz) p.54
- **method** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf0b/) [§7.1.1, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf0b/7.1.1/exercises/), p. 55 (draft pagination); observed): Answer 30 (Algorithm P, after Morreale 1967-68) lists all prime implicants from the m true points by j-buddy scans on sorted lists, in time about mn plus the number of subcubes of V; Algorithm E (exercise 31) works from subcubes by consensus.
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc0b-ps-gz) p.55

### Results

- **formula** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf1b/7.1.4/), p. 54 (draft pagination); observed): f = (x1-bar ? f0 : f1) = (x1-bar AND f0) OR (x1 AND f1) (eq. (136)); for monotone f also f = f0 OR (x1 AND f1) since f0 is contained in f1; and PI(f) = PI(f0) union (e1 join (PI(f1) minus PI(f0))) (eq. (137), exercise 253), with PI(0) = FALSE and PI(1) = TRUE as ZDDs. For general f (exercise 253): PI(f) = A union (e1' join B) union (e1 join C) with A = PI(f0 AND f1).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc1b-ps-gz) p.54

### Cost and measurements

- **data** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf1b/7.1.4/), p. 54 (draft pagination); observed): Y12 (a self-dual function of 91 variables, exercise 7.1.1-67) has B = 748,416 and 2,178,889,774 prime implicants, yet Z(PI(Y12)) = 217,388 (about 13 gigamems, 660 MB).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc1b-ps-gz) p.54

### History

- **history** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf1b/7.1.4/), p. 56 (draft pagination); observed): Maghout (1959): maximal independent sets and minimal dominating sets of a graph as prime implicants of a monotone function; Coudert (Integration 17, 1994) surveys BDD-based two-level minimisation.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc1b-ps-gz) p.56

## Where it is treated

| How | Section |
|---|---|
| defined | pf0b [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf0b/7.1.1/) |
| defined | pf1b [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf1b/7.1.4/) |
| defined | v4f1 [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/v4f1/7.1.4/) |
| defined | v4f0 [§7.1.1 Boolean basics (with the opening of Section 7.1)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/v4f0/7.1.1/) |
| defined | v4a [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/v4a/7.1.1/) |
| defined | v4a [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/v4a/7.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Zero-suppressed decision diagram (ZDD)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/concepts/zero-suppressed-decision-diagram/) | (observed) | pf1b p.54 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc1b-ps-gz)) |
| → requires | [Family algebra (join, meet, delta of set families)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/concepts/family-algebra/) | (observed) | pf1b p.53 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc1b-ps-gz)) |
| ← required by | [Algorithm E (Find maximal subcubes)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/concepts/algorithm-7-1-1e/) | (observed) | pf0b p.37 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc0b-ps-gz)) |
| ← required by | [Disjunctive and conjunctive normal forms](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/concepts/boolean-normal-forms/) | (observed) | pf0b p.8 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc0b-ps-gz)) |
| ← required by | [Sweet Boolean function](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/concepts/sweet-boolean-function/) | (observed) | pf1b p.54 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc1b-ps-gz)) |
| ← required by | [Theorem S (characterisation of sweet functions)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/concepts/theorem-7-1-4s/) | (observed) | pf1b p.54 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc1b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all4a-pre.ps.gz:263`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/errata/#all4a-pre-ps-gz-263) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/v4a/) | p. 539, lines -10 and -9 of answer 31 | history | Answer 31 credits Archie Blake's 1937 Chicago dissertation (page 25) with the first definition, under the name syllogistic result. | (observed) |
| [`all4a-pre.ps.gz:264`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/errata/#all4a-pre-ps-gz-264) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/v4a/) | p. 540, lines 2 and 3 | math | Lines 2-3 of page 540 replace an iff condition with a statement that this subcube is the only possible generalized consensus. | (observed) |
| [`all4a-pre.ps.gz:151`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/errata/#all4a-pre-ps-gz-151) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/v4a/) | p. 278, line 3 of exercise 253 | math | In exercise 253, PI(f2) is corrected to PI(f1). | (observed) |
| [`err4f0.textxt:63`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/errata/#err4f0-textxt-63) | [v4f0](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/v4f0/) | p. 166, replacement for answer 68 | answer | Answer 68 is replaced: a new 15-stone example with 59 black stones, and the list of optimum counts for n=1..15 (2 to 59), noting ZDDs represent the prime implicants compactly. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [prefascicle-corrections-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/research/crosswalk/prefascicle-corrections-second-reader/) | `research/crosswalk/prefascicle-corrections-second-reader/` | 5 observation, 1 negative | 2 |
| [pf1b-bdd](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/research/inventory/pf1b-bdd/) | `research/inventory/pf1b-bdd/` | 9 observation, 4 next, 1 obstruction | 5 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/classifications/msc2020/) | [`06E30`](https://zbmath.org/classification/?q=cc%3A06E30) Boolean functions | broader external class | (observed) | code and label 'Boolean functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf0b ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc0b-ps-gz), sha256 f704c4ba…) p.8: prime implicants defined (an implicant no literal of which can be removed; Quine 1952) as maximal subcubes inside the true points; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0b-pf9b-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0b-pf9b-facets-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/classifications/msc2020/) | [`94C11`](https://zbmath.org/classification/?q=cc%3A94C11) Switching theory, applications of Boolean algebras to circuits and networks | related | (observed) | code and label 'Switching theory, applications of Boolean algebras to circuits and networks' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf0b ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc0b-ps-gz), sha256 f704c4ba…) p.9: shortest DNF via prime implicants, with McCluskey's Introduction to the Theory of Switching Circuits cited as the practical reference; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0b-pf9b-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0b-pf9b-facets-second-reader)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/classifications/wikidata/) | [`Q1291626`](https://www.wikidata.org/wiki/Q1291626) | broader external class | (observed) | Wikidata Query Service 2026-12-04: the English Wikipedia article 'Implicant' is about Q1291626 ('implicant') ([`research/inventory/pf1b-bdd/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1b-bdd/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement; second reading 2026-12-08, [`research/crosswalk/pf0b-pf9b-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0b-pf9b-facets-second-reader:) item Q1291626 labelled implicant (enwiki 'Implicant'; [`research/inventory/pf1b-bdd/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1b-bdd/data/wikidata-enwiki-titles-2026-12-04.json)) in the saved Wikidata Query Service answer; read on pf0b ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc0b-ps-gz), sha256 f704c4ba…) p.8: match corrected from closeMatch to broadMatch: the record is the prime implicant (and the family of prime implicants as a ZDD); the item is 'implicant', a strictly broader notion of which a prime implicant is the irreducible case; kept provisional (one reader for the correction); further reading 2026-12-08, [`research/crosswalk/prefascicle-corrections-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-corrections-second-reader:) item Q1291626 'implicant' ("covering" of one or more minterms in a sum of products of a boolean function in Boolean logic; aliases none; enwiki 'Implicant', rev 2575377021) in this reading's Special:EntityData answer ([`research/crosswalk/prefascicle-corrections-second-reader/data/wikidata-items.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-corrections-second-reader/data/wikidata-items.json)); read on pf0b ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc0b-ps-gz), sha256 f704c4ba…, digest checked) p.8: p.8 defines a prime implicant as an implicant that cannot be weakened further; the item is implicants in general, broader; match agreed by this further reader, so the placement now has two readers; match strength is a classification judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/classifications/wikipedia/) | [`en:Implicant`](https://en.wikipedia.org/wiki/Implicant) | broader external class | (observed) | article title confirmed to exist by the same query ([`research/inventory/pf1b-bdd/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1b-bdd/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement; second reading 2026-12-08, [`research/crosswalk/pf0b-pf9b-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0b-pf9b-facets-second-reader:) article title is the enwiki sitelink of Q1291626 ([`research/inventory/pf1b-bdd/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1b-bdd/data/wikidata-enwiki-titles-2026-12-04.json)); read on pf0b ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc0b-ps-gz), sha256 f704c4ba…) p.8: match corrected from closeMatch to broadMatch: the article is about implicants in general (prime implicants are one of its topics); the record's concept is narrower; kept provisional (one reader for the correction); further reading 2026-12-08, [`research/crosswalk/prefascicle-corrections-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-corrections-second-reader:) article 'Implicant' body read in its raw wikitext (rev 1362292619, sha256 9461e2893d02…, 2026-12-08; [`research/crosswalk/prefascicle-corrections-second-reader/data/wikipedia-structure.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-corrections-second-reader/data/wikipedia-structure.tsv)); read on pf0b ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc0b-ps-gz), sha256 f704c4ba…, digest checked) p.8: the article (raw wikitext read) is about implicants, with a 'Prime implicant' section; as a whole it is broader; match agreed by this further reader, so the placement now has two readers; match strength is a classification judgement |
