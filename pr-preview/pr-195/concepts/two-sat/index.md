# 2SAT

> Satisfiability with clauses of at most two literals: solvable through the implication digraph, with random threshold exactly one clause per variable.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/two-sat/

Concept `two-sat`, type problem.

# 2SAT

Satisfiability with clauses of at most two literals: solvable through the implication digraph, with random threshold exactly one clause per variable.

- **Record**: `two-sat` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/two-sat.toml))
- **Type**: problem
- **Aliases**: 2-satisfiability, 2-CNF satisfiability

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf6a/7.2.2.2/), p. 52 (draft pagination); observed): Instances of SAT all of whose clauses have two literals; every instance corresponds to an implication digraph on the literals.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc6a-ps-gz) p.52

### Results

- **theorem** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf6a/7.2.2.2/), p. 52 (draft pagination); observed): Decided by strong components: satisfiable iff no variable shares a strong component with its complement (Theorem 7.1.1K).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc6a-ps-gz) p.52
- **theorem** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf6a/7.2.2.2/), p. 51 (draft pagination); observed): Random threshold alpha_2 = 1 (Theorem C).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc6a-ps-gz) p.51
- **theorem** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf0b/7.1.1/), p. 11 (draft pagination); observed): Section 7.1.1 introduces 2SAT through Krom clauses and decides it with Theorem K in linear time using Tarjan's strong-component algorithm; median sets are exactly 2SAT solution sets (Theorem S).
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc0b-ps-gz) p.11-16

### Cost and measurements

- **data** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf6a/7.2.2.2/), p. 49 (draft pagination); observed): Random 2SAT on n = 5 variables has expected stopping time 11.60 +- 3.04.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc6a-ps-gz) p.49
- **data** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf6a/7.2.2.2/), p. 52 (draft pagination); observed): Fig. 47: with n = 100 the satisfaction probability stays non-negligible until roughly 180 clauses; the transition around n clauses sharpens for n = 10^4 and 10^6.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc6a-ps-gz) p.52

### Examples

- **example** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf0b/7.1.1/), p. 14 (draft pagination); observed): The comedians' festival (37)-(42): 7 variables, 16 Krom clauses, unsatisfiable through the cycle (42); without v it is solved by tuwxyz = 110000.
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc0b-ps-gz) p.14-16

## Where it is treated

| How | Section |
|---|---|
| defined | pf0b [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf0b/7.1.1/) |
| defined | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf6a/7.2.2.2/) |
| defined | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4f6/7.2.2.2/) |
| defined | v4b [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4b/7.2.2.2/) |
| defined | v4f0 [§7.1.1 Boolean basics (with the opening of Section 7.1)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4f0/7.1.1/) |
| defined | v4a [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4a/7.1.1/) |
| occurs | pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf7a/7.2.2.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → specialises | [Satisfiability (SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/satisfiability-problem/) | (observed) | pf6a p.51 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc6a-ps-gz)) |
| → requires | [Implication digraph of 2SAT clauses](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/implication-digraph/) | (observed) | pf6a p.52 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc6a-ps-gz)) |
| ← analysed by | [Algorithm 7.2.2.2P (Satisfiability by random walk)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/algorithm-7-2-2-2p/) | (provisional) | judgement: the text reports Papadimitriou's observation that the walk suits 2SAT (p.77); recorded as the algorithm being applied to that problem |
| ← approached by | [Implication digraph of 2SAT clauses](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/implication-digraph/) | (observed) | pf6a p.52 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc6a-ps-gz)) |
| ← approached by | [Krom clauses and Krom functions (2CNF)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/krom-function/) | (observed) | pf0b p.11 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc0b-ps-gz)) |
| ← solved by | [Theorem K (2SAT via strong components)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/theorem-7-1-1k/) | (observed) | pf0b p.16 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc0b-ps-gz)) |
| ← analysed by | [Theorem 7.2.2.2C (the 2SAT threshold is 1)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/theorem-7-2-2-2c/) | (observed) | pf6a p.52 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc6a-ps-gz)) |
| ← generalised by | [Theorem 7.2.2.3I (implicational CSPs are solvable in linear time)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/theorem-7-2-2-3i/) | (provisional) | judgement: the binding digraph with bad components is the implication-digraph method for 2SAT lifted to larger domains (pf7a p.81; Section 7.2.2.2 treats 2SAT that way); Knuth does not say so on these pages |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all4a-pre.ps.gz:269`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/errata/#all4a-pre-ps-gz-269) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4a/) | p. 544, replacement for answer 54 | answer | Answer 54 is replaced by a short argument that a strong component containing x and not-x is closed under complementation. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [wikidata-oeis-7-2-2-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/research/crosswalk/wikidata-oeis-7-2-2-backtracking/) | `research/crosswalk/wikidata-oeis-7-2-2-backtracking/` | 5 observation, 1 obstruction | 7 |
| [printed-pf0-handoff-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/research/inventory/printed-pf0-handoff-locators/) | `research/inventory/printed-pf0-handoff-locators/` | – | 2 |
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/msc2020/) | [`68R07`](https://zbmath.org/classification/?q=cc%3A68R07) Computational aspects of satisfiability | broader external class | (observed) | code and label 'Computational aspects of satisfiability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): code and label 'Computational aspects of satisfiability' re-read in the pinned MSC_2020.csv (sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/msc2020/) | [`68Q25`](https://zbmath.org/classification/?q=cc%3A68Q25) Analysis of algorithms and problem complexity | related | (observed) | code and label 'Analysis of algorithms and problem complexity' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): code and label 'Analysis of algorithms and problem complexity' re-read in the pinned MSC_2020.csv (sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/wikidata/) | [`Q4596967`](https://www.wikidata.org/wiki/Q4596967) | exact match | (observed) | Wikidata item '2-satisfiability' (theoretical computer science problem), enwiki sitelink en:2-satisfiability, fetched from Special:EntityData rev 2565954515 2026-12-08T00:39:59Z ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); match strength is a classification judgement: the item is 2-satisfiability, the record's concept; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item '2-satisfiability' (theoretical computer science problem), enwiki sitelink 2-satisfiability, not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/wikipedia/) | [`en:2-satisfiability`](https://en.wikipedia.org/wiki/2-satisfiability) | exact match | (observed) | enwiki sitelink of Wikidata Q4596967 ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); same match as the item: the item is 2-satisfiability, the record's concept; match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page '2-satisfiability' is an article, not a redirect, with wikibase_item=Q4596967 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
