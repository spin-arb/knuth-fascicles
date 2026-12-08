# Algorithm C (Core computation for definite Horn clauses)

> Computes the core of a set of definite Horn clauses by counting the unasserted hypotheses of each clause and propagating newly true propositions from a stack through per-proposition lists of hypothesis occurrences.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/concepts/algorithm-7-1-1c/

Concept `algorithm-7-1-1c`, type algorithm.

# Algorithm C (Core computation for definite Horn clauses)

Computes the core of a set of definite Horn clauses by counting the unasserted hypotheses of each clause and propagating newly true propositions from a stack through per-proposition lists of hypothesis occurrences.

- **Record**: `algorithm-7-1-1c` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-1-1c.toml))
- **Type**: algorithm
- **Aliases**: Horn core, forward chaining, unit propagation for definite Horn clauses

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf0b/7.1.1/), p. 13 (draft pagination); observed): Input: propositions P and clauses u1 AND ... AND uk =\> v with k \>= 0 (36). Output: the set Q of propositions true whenever all clauses are true (the core).
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc0b-ps-gz) p.13

### How it works

- **method** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf0b/7.1.1/), p. 13 (draft pagination); observed): Fields: CONCLUSION(c), COUNT(c) (hypotheses not yet asserted), TRUTH(p), LAST(p) (last hypothesis record naming p), CLAUSE(h), PREV(h) (previous hypothesis naming the same proposition); a stack of propositions known true but not yet asserted. Initialise: facts (k = 0) go true onto the stack; every hypothesis gets a record linked into its proposition's list. Then pop p and walk p's hypothesis list, decrementing COUNT of each clause; a clause reaching 0 makes its conclusion true and stacked if it was not already.
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc0b-ps-gz) p.13-14

### Results

- **theorem** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf0b/7.1.1/), p. 14 (draft pagination); observed): Algorithm 2.2.3T (topological sorting) is the special case in which every proposition is the conclusion of exactly one clause; the order in which C brings propositions into the core is a topological sort (exercise 47; answer 47 on p.59).
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc0b-ps-gz) p.14

### Cost and measurements

- **cost** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf0b/7.1.1/), p. 13 (draft pagination); observed): O(N + n) for clauses of total length N on n propositions, with no searching for progress.
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc0b-ps-gz) p.13

### Examples

- **example** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf0b/7.1.1/), p. 14 (draft pagination); provisional): Readback: implemented literally from steps C1-C6; on the grammar clauses (35) it reproduces answer 46's 88 adjacency pairs and the text's -E true, ++ and \*- false.
  Evidence: [`research/inventory/pf0b-boolean-basics/data/readback-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0b-boolean-basics/data/readback-output.txt) (tools/readback.py); second reading 2026-12-08: (35) re-encoded and Algorithm C re-implemented from C1-C6; 88 pairs equal answer 46 as read on p.59, -E true, ++ and *- false ([`research/verify/pf0b-readbacks-second-reader/data/horn-grammar-N7.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf0b-readbacks-second-reader/data/horn-grammar-N7.txt))

### History

- **history** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf0b/7.1.1/), p. 14 (draft pagination); observed): Dowling and Gallier, J. Logic Programming 1 (1984), discuss Horn satisfiability further; exercise 48 adapts C to non-definite Horn clauses.
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc0b-ps-gz) p.14

## Where it is treated

| How | Section |
|---|---|
| defined | pf0b [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf0b/7.1.1/) |
| defined | v4f0 [§7.1.1 Boolean basics (with the opening of Section 7.1)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/v4f0/7.1.1/) |
| defined | `v4a:7.1.1:alg-C` (no unit record yet) |
| defines (unit record) | v4a [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/v4a/7.1.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Horn clauses and Horn functions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/concepts/horn-function/) | (observed) | pf0b p.13 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc0b-ps-gz)) |
| → requires | [Horn clauses and Horn functions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/concepts/horn-function/) | (observed) | pf0b p.12 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc0b-ps-gz)) |
| ← required by | [Domain filtering (constraint propagation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/concepts/domain-filtering/) | (observed) | pf7a p.49 (filtering is the Horn core computation) ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc7a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all4a-pre.ps.gz:66`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/errata/#all4a-pre-ps-gz-66) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/v4a/) | p. 59, beginning at line 3 after (36) and continuing into page 60 | algorithm | The description of the data structures for Algorithm C (core computation for Horn clauses) and the algorithm itself are rewritten, with fields CONCLUSION, COUNT, TRUTH, LAST, PREV, START, an array MEM and a stack, in six steps C1-C6. | (observed) |
| [`err4a.textxt:14`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/errata/#err4a-textxt-14) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/v4a/) | p. 60, line 2 | algorithm | Bug in the setup step of Algorithm C: the start index of each clause's hypothesis list must be recorded (START(c) set to l) before l advances by k. | (observed) |
| [`err4a.textxt:15`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/errata/#err4a-textxt-15) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/v4a/) | p. 60, new steps C3 and C5 | algorithm | Supplies new steps C3 and C5: C3 skips to the next clause when the conclusion is already true and otherwise restores the clause's start index and hypothesis count; C5 marks the conclusion true and pushes it on the stack. | (observed) |
| [`err4f0.textxt:37`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/errata/#err4f0-textxt-37) | [v4f0](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/v4f0/) | p. 60, line 22 and 23 | bibliography | A single vague journal reference on linear-time Horn satisfiability is replaced by two named papers (Dowling and Gallier 1984; Scutella 1990). | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [wikidata-oeis-7-1-boolean](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/research/crosswalk/wikidata-oeis-7-1-boolean/) | `research/crosswalk/wikidata-oeis-7-1-boolean/` | 4 observation | 10 |
| [wikidata-oeis-7-1-boolean-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/) | `research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/` | 6 observation, 1 obstruction | 4 |
| [pf0b-boolean-basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/research/inventory/pf0b-boolean-basics/) | `research/inventory/pf0b-boolean-basics/` | 6 observation, 4 next, 2 operation | 12 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [pf0b-readbacks-second-reader](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/research/verify/pf0b-readbacks-second-reader/) | `research/verify/pf0b-readbacks-second-reader/` | 4 observation | 5 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/classifications/msc2020/) | [`68R07`](https://zbmath.org/classification/?q=cc%3A68R07) Computational aspects of satisfiability | related | (observed) | code and label 'Computational aspects of satisfiability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched again 2026-12-06 with the same digest); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): code and label 'Computational aspects of satisfiability' re-read in the pinned MSC_2020.csv (sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/classifications/msc2020/) | [`68W40`](https://zbmath.org/classification/?q=cc%3A68W40) Analysis of algorithms | related | (observed) | code and label 'Analysis of algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched again 2026-12-06 with the same digest); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): code and label 'Analysis of algorithms' re-read in the pinned MSC_2020.csv (sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/classifications/msc2020/) | [`03B05`](https://zbmath.org/classification/?q=cc%3A03B05) Classical propositional logic | related | (observed) | code and label 'Classical propositional logic' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched again 2026-12-06 with the same digest); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): code and label 'Classical propositional logic' re-read in the pinned MSC_2020.csv (sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/classifications/wikidata/) | [`Q1239194`](https://www.wikidata.org/wiki/Q1239194) | related | (observed) | Wikidata item 'Horn-satisfiability' (computational problem), enwiki sitelink en:Horn-satisfiability, fetched from Special:EntityData rev 2307714118 2026-12-08T05:24:30Z ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); match strength is a classification judgement: the record's text names Horn satisfiability (Dowling and Gallier); computing the core of definite Horn clauses decides it; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): item Q1239194 label 'Horn-satisfiability' re-read in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf0b p.13, pf0b p.14 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/classifications/wikipedia/) | [`en:Horn-satisfiability`](https://en.wikipedia.org/wiki/Horn-satisfiability) | related | (observed) | enwiki sitelink of Wikidata Q1239194 ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); same match as the item: the record's text names Horn satisfiability (Dowling and Gallier); computing the core of definite Horn clauses decides it; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): title en:Horn-satisfiability re-read as the enwiki sitelink of the paired item in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf0b p.13, pf0b p.14 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
