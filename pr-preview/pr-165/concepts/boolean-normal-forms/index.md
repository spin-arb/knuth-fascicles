# Disjunctive and conjunctive normal forms

> ORs of ANDs of literals (DNF) and ANDs of ORs (CNF); every function has a unique full DNF of minterms and full CNF of minclauses, and a unique disjunctive prime form (all prime implicants), while a shortest DNF may use fewer prime implicants and is NP-hard to find in general.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/concepts/boolean-normal-forms/

Concept `boolean-normal-forms`, type mathematical-object.

# Disjunctive and conjunctive normal forms

ORs of ANDs of literals (DNF) and ANDs of ORs (CNF); every function has a unique full DNF of minterms and full CNF of minclauses, and a unique disjunctive prime form (all prime implicants), while a shortest DNF may use fewer prime implicants and is NP-hard to find in general.

- **Record**: `boolean-normal-forms` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/boolean-normal-forms.toml))
- **Type**: mathematical-object
- **Aliases**: DNF, CNF, full disjunctive normal form, disjunctive prime form, conjunctive prime form, minterm, minclause, implicant

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/pf0b/7.1.1/), p. 7 (draft pagination); observed): Full disjunctive normal form: an OR of minterms, unique up to order; full conjunctive normal form (Peirce 1880): an AND of minclauses, one per 0 of the truth table; 0 is the empty disjunction and 1 the empty conjunction. DNF and CNF in general (names after Bernays 1918) are (24) and (25), with literals x or NOT x.
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/sources/#src-fasc0b-ps-gz) p.7
- **definition** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/pf0b/7.1.1/), p. 7 (draft pagination); observed): An implicant is a term of a DNF (its truth implies f); a prime implicant (Quine 1952) is one from which no literal can be dropped. The disjunctive prime form is the OR of all prime implicants; a prime clause and the conjunctive prime form are defined dually.
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/sources/#src-fasc0b-ps-gz) p.7-8

### How it works

- **construction** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/pf0b/7.1.1/), p. 10 (draft pagination); observed): 3CNF: every clause has three literals; 3SAT is not really easier than SAT (exercise 39). A 3CNF whose clauses each involve three distinct variables is satisfiable if it has at most 7 clauses (each clause kills 1/8 of the points), so interesting instances have at least 8 clauses; Rivest's 8-clause formula (32), from the associative block design of 6.5-(13), is unsatisfiable while any 7 of its clauses have exactly 2 solutions.
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/sources/#src-fasc0b-ps-gz) p.10

### Results

- **formula** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/pf0b/7.1.1/), p. 6 (draft pagination); observed): Boole's law of development (20): f(x1..xn) = (g AND NOT xn) OR (h AND xn) with g = f(..., 0), h = f(..., 1); iterating it with the distributive law yields the disjunction of minterms (conjunctions in which every variable or its complement occurs), one per 1 in the truth table.
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/sources/#src-fasc0b-ps-gz) p.6

### Cost and measurements

- **data** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/pf0b/7.1.1/), p. 10 (draft pagination); observed): Executed: (32) is unsatisfiable, each 7-subset has exactly 2 solutions, and the first seven force x1x2x3 = 001.
  Evidence: [`research/inventory/pf0b-boolean-basics/data/readback-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0b-boolean-basics/data/readback-output.txt) (tools/readback.py); second reading 2026-12-08: (32) read on a 300 dpi render of p.10; unsatisfiability, two solutions for each 7-subset and the forced 001 reproduced ([`research/verify/pf0b-content-second-reader/data/readback2-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf0b-content-second-reader/data/readback2-output.txt))

### Examples

- **example** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/pf0b/7.1.1/), p. 6 (draft pagination); observed): The function with truth table 1100 1001 0000 1111 (22) has 8 true points (28) and 5 maximal subcubes (29), hence 5 prime implicants (30); two of them are interchangeable, so a shortest DNF has 4 terms.
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/sources/#src-fasc0b-ps-gz) p.6-9
- **example** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/pf0b/7.1.1/), p. 8 (draft pagination); provisional): Recomputed: the maximal subcubes of (28) are \*100, \*111, 0\*00, 000\*, 11\*\* (position order wxyz) and no 3 of them cover the 8 points, so the minimum DNF has exactly 4 terms.
  Evidence: [`research/inventory/pf0b-boolean-basics/data/readback-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0b-boolean-basics/data/readback-output.txt) (tools/readback.py); second reading 2026-12-08: (29) re-read on a render of p.8 and the five maximal subcubes and the least cover of 4 reproduced ([`research/verify/pf0b-content-second-reader/data/readback2-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf0b-content-second-reader/data/readback2-output.txt)); minimality is not printed

### Limitations

- **limitation** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/pf0b/7.1.1/), p. 9 (draft pagination); observed): Finding a best DNF is NP-complete (Section 7.9); for small problems see McCluskey (1965) and Fiser and Hlavicka (2003).
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/sources/#src-fasc0b-ps-gz) p.9

## Where it is treated

| How | Section |
|---|---|
| defined | pf0b [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/pf0b/7.1.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Subcubes of the n-cube (wildcard strings)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/concepts/subcube/) | (observed) | pf0b p.8 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/sources/#src-fasc0b-ps-gz)) |
| → requires | [Prime implicants as a ZDD family](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/concepts/prime-implicant/) | (observed) | pf0b p.8 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/sources/#src-fasc0b-ps-gz)) |
| ← required by | [Horn clauses and Horn functions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/concepts/horn-function/) | (observed) | pf0b p.11 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/sources/#src-fasc0b-ps-gz)) |
| ← specialised by | [Krom clauses and Krom functions (2CNF)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/concepts/krom-function/) | (observed) | pf0b p.11 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/sources/#src-fasc0b-ps-gz)) |
| ← required by | [Subcubes of the n-cube (wildcard strings)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/concepts/subcube/) | (observed) | pf0b p.8 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/sources/#src-fasc0b-ps-gz)) |
| ← required by | [Theorem Q (shortest DNF of a monotone function)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/concepts/theorem-7-1-1q/) | (observed) | pf0b p.9 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/sources/#src-fasc0b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all4a-pre.ps.gz:60`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/errata/#all4a-pre-ps-gz-60) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/v4a/) | p. 49, three entries in Table 1 | notation | Three entries in Table 1 of Boolean functions replace a negated-relation notation with the corresponding notation using a vertical bar. | (observed) |
| [`all4a-pre.ps.gz:61`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/errata/#all4a-pre-ps-gz-61) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/v4a/) | p. 49, in Table 1 for truth table 0010 | wording | In Table 1, the English name for truth table 0010 adds and not alongside but not. | (observed) |
| [`all4a-pre.ps.gz:62`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/errata/#all4a-pre-ps-gz-62) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/v4a/) | p. 52, line 2 | math | A definition is completed by saying the constants come together with the variables x_1 to x_n. | (observed) |
| [`err4f0.textxt:34`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/errata/#err4f0-textxt-34) | [v4f0](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/v4f0/) | p. 55, line 7 | wording | Best disjunctive normal form becomes "shortest". | (observed) |
| [`err4f0.textxt:35`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/errata/#err4f0-textxt-35) | [v4f0](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/v4f0/) | p. 55, line 8 | wording | A complexity claim is softened from NP-complete to NP-hard. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [wikidata-oeis-7-1-boolean](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/research/crosswalk/wikidata-oeis-7-1-boolean/) | `research/crosswalk/wikidata-oeis-7-1-boolean/` | 4 observation | 10 |
| [pf0b-boolean-basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/research/inventory/pf0b-boolean-basics/) | `research/inventory/pf0b-boolean-basics/` | 6 observation, 4 next, 2 operation | 12 |
| [pf0b-content-second-reader](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/research/verify/pf0b-content-second-reader/) | `research/verify/pf0b-content-second-reader/` | 3 observation | 5 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/classifications/msc2020/) | [`06E30`](https://zbmath.org/classification/?q=cc%3A06E30) Boolean functions | broader external class | (observed) | code and label 'Boolean functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched again 2026-12-06 with the same digest); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): code and label 'Boolean functions' re-read in the pinned MSC_2020.csv (sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/classifications/msc2020/) | [`03B05`](https://zbmath.org/classification/?q=cc%3A03B05) Classical propositional logic | related | (observed) | code and label 'Classical propositional logic' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched again 2026-12-06 with the same digest); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): code and label 'Classical propositional logic' re-read in the pinned MSC_2020.csv (sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/classifications/msc2020/) | [`94C11`](https://zbmath.org/classification/?q=cc%3A94C11) Switching theory, applications of Boolean algebras to circuits and networks | related | (observed) | code and label 'Switching theory, applications of Boolean algebras to circuits and networks' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched again 2026-12-06 with the same digest); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): code and label 'Switching theory, applications of Boolean algebras to circuits and networks' re-read in the pinned MSC_2020.csv (sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/classifications/wikidata/) | [`Q903789`](https://www.wikidata.org/wiki/Q903789) | related | (provisional) | Wikidata item 'disjunctive normal form' (proposition formula of a special form), enwiki sitelink en:Disjunctive_normal_form, fetched from Special:EntityData rev 2498364203 2026-12-08T05:24:30Z ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); match strength is a classification judgement: the record covers both DNF and CNF; the item is the DNF half (narrower than the record) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/classifications/wikipedia/) | [`en:Disjunctive_normal_form`](https://en.wikipedia.org/wiki/Disjunctive_normal_form) | related | (provisional) | enwiki sitelink of Wikidata Q903789 ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); same match as the item: the record covers both DNF and CNF; the item is the DNF half (narrower than the record) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/classifications/wikidata/) | [`Q846564`](https://www.wikidata.org/wiki/Q846564) | related | (provisional) | Wikidata item 'conjunctive normal form' (concept in Boolean logic), enwiki sitelink en:Conjunctive_normal_form, fetched from Special:EntityData rev 2543129215 2026-12-08T05:24:30Z ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); match strength is a classification judgement: the record covers both DNF and CNF; the item is the CNF half (narrower than the record) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/classifications/wikipedia/) | [`en:Conjunctive_normal_form`](https://en.wikipedia.org/wiki/Conjunctive_normal_form) | related | (provisional) | enwiki sitelink of Wikidata Q846564 ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); same match as the item: the record covers both DNF and CNF; the item is the CNF half (narrower than the record) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/classifications/wikidata/) | [`Q2719417`](https://www.wikidata.org/wiki/Q2719417) | related | (provisional) | Wikidata item 'canonical normal form' (concept in Boolean algebra), enwiki sitelink en:Canonical_normal_form, fetched from Special:EntityData rev 2557689808 2026-12-08T05:24:30Z ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); match strength is a classification judgement: the record's full DNF of minterms and full CNF of minclauses are the canonical normal forms of the item |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/classifications/wikipedia/) | [`en:Canonical_normal_form`](https://en.wikipedia.org/wiki/Canonical_normal_form) | related | (provisional) | enwiki sitelink of Wikidata Q2719417 ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); same match as the item: the record's full DNF of minterms and full CNF of minclauses are the canonical normal forms of the item |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/classifications/wikidata/) | [`Q16843005`](https://www.wikidata.org/wiki/Q16843005) | related | (provisional) | Wikidata item 'Blake canonical form' (Canonical form of Boolean function), enwiki sitelink en:Blake_canonical_form, fetched from Special:EntityData rev 1620155198 2026-12-08T05:24:30Z ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); match strength is a classification judgement: the record's disjunctive prime form (the OR of all prime implicants) is the item's Blake canonical form |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/classifications/wikipedia/) | [`en:Blake_canonical_form`](https://en.wikipedia.org/wiki/Blake_canonical_form) | related | (provisional) | enwiki sitelink of Wikidata Q16843005 ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); same match as the item: the record's disjunctive prime form (the OR of all prime implicants) is the item's Blake canonical form |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
