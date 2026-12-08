# Horn clauses and Horn functions

> A Horn clause has at most one unnegated literal; a function is a conjunction of Horn clauses iff its set of true points is closed under bitwise AND; definite Horn functions have a least solution (the core), computable in linear time.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/concepts/horn-function/

Concept `horn-function`, type mathematical-object.

# Horn clauses and Horn functions

A Horn clause has at most one unnegated literal; a function is a conjunction of Horn clauses iff its set of true points is closed under bitwise AND; definite Horn functions have a least solution (the core), computable in linear time.

- **Record**: `horn-function` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/horn-function.toml))
- **Type**: mathematical-object
- **Aliases**: Horn clause, definite Horn clause, definite Horn function, core of a definite Horn function

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/works/pf0b/7.1.1/), p. 11 (draft pagination); observed): A Horn clause is an OR of literals with at most one unbarred literal, so it reads u1 AND ... AND uk =\> v (or =\> false); parameterised Horn clauses underlie Prolog.
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/sources/#src-fasc0b-ps-gz) p.11
- **definition** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/works/pf0b/7.1.1/), p. 12 (draft pagination); observed): Horn function: f satisfying (33); definite if moreover f(1..1) = 1, which for a conjunction of Horn clauses means every clause has exactly one unbarred literal. A definite Horn function has a least true vector, the bitwise AND of all solutions; its core is the set of variables true there, which are true whenever f is.
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/sources/#src-fasc0b-ps-gz) p.12

### Results

- **theorem** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/works/pf0b/7.1.1/), p. 11 (draft pagination); observed): Theorem H: f is a conjunction of Horn clauses iff f(x) = f(y) = 1 implies f(x AND y) = 1 (33).
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/sources/#src-fasc0b-ps-gz) p.11
- **theorem** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/works/pf0b/7.1.1/), p. 33 (draft pagination); provisional): Derived and checked: the true-point sets of Horn functions are the AND-closed families of points; a nonempty AND-closed family either contains 1..1 or stays AND-closed when 1..1 is added, so Horn(n) = 2 \* M(n), M(n) the number of AND-closed families containing 1..1 (Moore families); Table 3's Horn row halved equals OEIS A102896 for n = 0..6, and the n \<= 5 values were recomputed exhaustively.
  Evidence: [`research/inventory/pf0b-boolean-basics/data/oeis_match-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0b-boolean-basics/data/oeis_match-output.txt); data/tables_small-output.txt, data/boolcount-n5-output.txt, data/burnside-output.txt; second reading 2026-12-08: the halving reproduced for n <= 4 and the Horn row for n <= 5 ([`research/verify/pf0b-content-second-reader/data/extras-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf0b-content-second-reader/data/extras-output.txt), tables-output.txt); OEIS A102896 not re-fetched

### Cost and measurements

- **cost** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/works/pf0b/7.1.1/), p. 11 (draft pagination); observed): Satisfiability of Horn clauses, definite or not, is decidable in O(N) steps for formulas of length N (a slight change to Algorithm C, exercise 48).
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/sources/#src-fasc0b-ps-gz) p.11-14
- **data** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/works/pf0b/) [§7.1.1, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/works/pf0b/7.1.1/exercises/), p. 59 (draft pagination); observed): Answer 46: Algorithm C puts 88 pairs xy in the core for this grammar.
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/sources/#src-fasc0b-ps-gz) p.59
- **data** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/works/pf0b/7.1.1/), p. 13 (draft pagination); provisional): Executed: Algorithm C on the 640 clauses yields a core of 148 of the 275 propositions, 88 of them adjacency pairs, and these pairs (and the start/end propositions) coincide with those seen in 20,000 random derivations from each nonterminal of (34); a++b and a\*-b are rejected by a parser of (34).
  Evidence: [`research/inventory/pf0b-boolean-basics/data/readback-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0b-boolean-basics/data/readback-output.txt) (tools/readback.py); second reading 2026-12-08: core 148 of 275 and 88 pairs reproduced; the core equals the propositions realised by all 664840 expressions of length <= 7 ([`research/verify/pf0b-readbacks-second-reader/data/horn-grammar-N7.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf0b-readbacks-second-reader/data/horn-grammar-N7.txt))
- **data** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/works/pf0b/7.1.1/), p. 33 (draft pagination); observed): Table 3 counts Horn functions: 2, 4, 14, 122, 4960, 2771104, 151947502948 for n = 0..6; Table 4 counts them up to permutation: 2, 4, 10, 38, 368, 29328, 216591692.
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/sources/#src-fasc0b-ps-gz) p.33

### Examples

- **example** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/works/pf0b/7.1.1/), p. 12 (draft pagination); observed): Adjacency in the expression grammar (34): propositions Xx (X can end with x), xX (X can start with x) and xy (x can be followed by y), 7\*11 + 11\*7 + 11\*11 = 275 of them, and the schematic clauses (35) expand to 24\*11 + 3\*11\*11 + 13 = 640 definite Horn clauses whose core is the set of true propositions; -E is in it, so '(-' can occur, while '++' and '\*-' cannot.
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/sources/#src-fasc0b-ps-gz) p.12-13

## Where it is treated

| How | Section |
|---|---|
| defined | pf0b [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/works/pf0b/7.1.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Disjunctive and conjunctive normal forms](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/concepts/boolean-normal-forms/) | (observed) | pf0b p.11 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/sources/#src-fasc0b-ps-gz)) |
| → requires | [Theorem H (Horn functions are the AND-closed functions)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/concepts/theorem-7-1-1h/) | (observed) | pf0b p.11 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/sources/#src-fasc0b-ps-gz)) |
| ← solved by | [Algorithm C (Core computation for definite Horn clauses)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/concepts/algorithm-7-1-1c/) | (observed) | pf0b p.13 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/sources/#src-fasc0b-ps-gz)) |
| ← required by | [Algorithm C (Core computation for definite Horn clauses)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/concepts/algorithm-7-1-1c/) | (observed) | pf0b p.12 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/sources/#src-fasc0b-ps-gz)) |
| ← required by | [Counting Boolean functions by class (Tables 3-5)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/concepts/boolean-function-classification/) | (observed) | pf0b p.33 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/sources/#src-fasc0b-ps-gz)) |
| ← required by | [Domain filtering (constraint propagation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/concepts/domain-filtering/) | (provisional) | judgement: filtering is stated as Horn-clause propagation, pf7a p.49; second reading 2026-12-08, [`research/crosswalk/pf7a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-facets-second-reader), p.49: kept provisional: p.49 offers Horn clauses as 'one way to understand such propagations' (and they are dual Horn clauses), and identifies filtering with the Horn core computation of Algorithm 7.1.1C, already recorded as observed; an aid to understanding, not stated as a prerequisite |
| ← proved by | [Theorem H (Horn functions are the AND-closed functions)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/concepts/theorem-7-1-1h/) | (observed) | pf0b p.11 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/sources/#src-fasc0b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all4a-pre.ps.gz:66`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/errata/#all4a-pre-ps-gz-66) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/works/v4a/) | p. 59, beginning at line 3 after (36) and continuing into page 60 | algorithm | The description of the data structures for Algorithm C (core computation for Horn clauses) and the algorithm itself are rewritten, with fields CONCLUSION, COUNT, TRUTH, LAST, PREV, START, an array MEM and a stack, in six steps C1-C6. | (observed) |
| [`err4b.textxt:91`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/errata/#err4b-textxt-91) | [v4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/works/v4b/) | p. 350, line 3 of exercise {363(g)} | wording | In exercise 363(g) 'strict Horn clauses' becomes 'definite Horn clauses'. | (observed) |
| [`err4f0.textxt:37`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/errata/#err4f0-textxt-37) | [v4f0](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/works/v4f0/) | p. 60, line 22 and 23 | bibliography | A single vague journal reference on linear-time Horn satisfiability is replaced by two named papers (Dowling and Gallier 1984; Scutella 1990). | (observed) |
| [`err4f7.textxt:241`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/errata/#err4f7-textxt-241) | [v4f7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/works/v4f7/) | p. 216, lines 7--9 of answer 272 | answer | Replaces lines 7-9 of answer 272 with corrected counts (34 values ruled out immediately, 17 further Horn-core deductions) and example implications. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [wikidata-oeis-7-1-boolean](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/research/crosswalk/wikidata-oeis-7-1-boolean/) | `research/crosswalk/wikidata-oeis-7-1-boolean/` | 4 observation | 10 |
| [pf0b-boolean-basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/research/inventory/pf0b-boolean-basics/) | `research/inventory/pf0b-boolean-basics/` | 6 observation, 4 next, 2 operation | 12 |
| [pf0b-content-second-reader](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/research/verify/pf0b-content-second-reader/) | `research/verify/pf0b-content-second-reader/` | 3 observation | 5 |
| [pf0b-readbacks-second-reader](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/research/verify/pf0b-readbacks-second-reader/) | `research/verify/pf0b-readbacks-second-reader/` | 4 observation | 5 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/classifications/msc2020/) | [`03B05`](https://zbmath.org/classification/?q=cc%3A03B05) Classical propositional logic | related | (observed) | code and label 'Classical propositional logic' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched again 2026-12-06 with the same digest); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): code and label 'Classical propositional logic' re-read in the pinned MSC_2020.csv (sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/classifications/msc2020/) | [`68R07`](https://zbmath.org/classification/?q=cc%3A68R07) Computational aspects of satisfiability | related | (observed) | code and label 'Computational aspects of satisfiability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched again 2026-12-06 with the same digest); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): code and label 'Computational aspects of satisfiability' re-read in the pinned MSC_2020.csv (sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/classifications/msc2020/) | [`06E30`](https://zbmath.org/classification/?q=cc%3A06E30) Boolean functions | broader external class | (observed) | code and label 'Boolean functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched again 2026-12-06 with the same digest); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): code and label 'Boolean functions' re-read in the pinned MSC_2020.csv (sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/classifications/oeis/) | [`A102896`](https://oeis.org/A102896) | related | (observed) | entry name 'Number of ACI algebras (or semilattices) on n generators with no annihilator.' read in the OEIS JSON response of 2026-12-06 ([`research/inventory/pf0b-boolean-basics/data/oeis/A102896.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0b-boolean-basics/data/oeis/A102896.json)); terms compared in data/oeis_match-output.txt; match strength is a judgement; match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): entry name 'Number of ACI algebras (or semilattices) on n generators with no annihilator.' re-read in the OEIS JSON fetched 2026-12-08 (digest in [`research/crosswalk/prefascicle-facets-second-reader/data/pins.sha256`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/pins.sha256)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/classifications/wikidata/) | [`Q933932`](https://www.wikidata.org/wiki/Q933932) | close match | (provisional) | Wikidata item 'Horn clause' (clause (a disjunction of literals) with at most one positive, i.e. unnegated, literal), enwiki sitelink en:Horn_clause, fetched from Special:EntityData rev 2515888953 2026-12-08T05:24:30Z ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); match strength is a classification judgement: the record covers Horn clauses and the functions they define; the item is Horn clauses |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/classifications/wikipedia/) | [`en:Horn_clause`](https://en.wikipedia.org/wiki/Horn_clause) | close match | (provisional) | enwiki sitelink of Wikidata Q933932 ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); same match as the item: the record covers Horn clauses and the functions they define; the item is Horn clauses |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/classifications/oeis/) | [`A102897`](https://oeis.org/A102897) | related | (provisional) | entry name 'Number of ACI algebras (or semilattices) on n generators.' (offset 0,1) read in the OEIS JSON fetched 2026-12-08T05:18:04Z ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/oeis-ids-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/oeis-ids-20261208.json)); terms compared mechanically by tools/oeis_compare.py (data/oeis-compare-output.txt): the record's Table 3 counts of Horn functions of n variables, n = 0..6 (pf0b p.33), are A102897(0..6), 'ACI algebras (semilattices) on n generators'; A193675's name ('Number of nonisomorphic systems enumerated by A102897; that is, the number of inequivalent Horn functions') identifies A102897's objects with Horn functions; counts instances of the concept; match strength is a classification judgement |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/classifications/oeis/) | [`A193675`](https://oeis.org/A193675) | related | (provisional) | entry name 'Number of nonisomorphic systems enumerated by A102897; that is, the number of inequivalent Horn functions, under permutation of variables.' (offset 0,1) read in the OEIS JSON fetched 2026-12-08T05:18:04Z ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/oeis-ids-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/oeis-ids-20261208.json)); terms compared mechanically by tools/oeis_compare.py (data/oeis-compare-output.txt): the record's Table 4 counts of Horn functions up to permutation of variables, n = 0..6 (pf0b p.33), are A193675(0..6), whose name says 'inequivalent Horn functions, under permutation of variables'; counts instances of the concept; match strength is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
