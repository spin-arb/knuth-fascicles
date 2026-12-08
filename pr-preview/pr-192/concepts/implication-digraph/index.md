# Implication digraph of 2SAT clauses

> The digraph on the 2n literals with arcs ~l -> l' and ~l' -> l for each binary clause (l OR l'); its strong components decide 2SAT.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/implication-digraph/

Concept `implication-digraph`, type mathematical-object.

# Implication digraph of 2SAT clauses

The digraph on the 2n literals with arcs ~l -> l' and ~l' -> l for each binary clause (l OR l'); its strong components decide 2SAT.

- **Record**: `implication-digraph` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/implication-digraph.toml))
- **Type**: mathematical-object
- **Aliases**: binary implication graph, dependency digraph

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf6a/7.2.2.2/), p. 52 (draft pagination); observed): For each clause (l OR l') draw the arcs ~l -\> l' and ~l' -\> l; m clauses on n variables give 2m arcs on 2n vertices, arriving in dual pairs u -\> v, ~v -\> ~u.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc6a-ps-gz) p.52
- **definition** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf0b/7.1.1/), p. 15 (draft pagination); observed): Section 7.1.1: 2n literal vertices and 2m arcs u -\> v, NOT v -\> NOT u for the m clauses NOT u OR v; the digraph is antisymmetric (u -\> v iff NOT v -\> NOT u), so complements of source components are sink components; Fig. 6 shows the comedians' digraph without v, with six strong components.
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc0b-ps-gz) p.15-16
- **assumption** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf6a/7.2.2.2/), p. 52 (draft pagination); observed): For a truly random digraph with cn arcs on n vertices, Karp's theorems (Section 7.4.1) give only O(log n) vertices reachable from any vertex when c \< 1 and a unique giant strong component of size Theta(n) when c \> 1; the 2SAT digraph is only 'halfway random', but behaves similarly.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc6a-ps-gz) p.52

### How it works

- **construction** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf6a/7.2.2.2/), p. 36 (draft pagination); observed): Algorithm L keeps exactly this digraph as its BIMP tables (u in BIMP(~v) and v in BIMP(~u) for each binary clause), and its lookahead takes strong components of the candidates' dependency digraph (pp.41-42).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc6a-ps-gz) p.36

### Results

- **theorem** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf6a/7.2.2.2/), p. 52 (draft pagination); observed): (Theorem 7.1.1K) A set of 2SAT clauses is satisfiable iff no strong component of its implication digraph contains both x and ~x.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc6a-ps-gz) p.52

### Cost and measurements

- **data** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf6a/7.2.2.2/), p. 52 (draft pagination); observed): Random 2SAT with n = 10^6 and m = .99n: only two complementary pairs of nontrivial strong components (sizes 2,2 and 7,7), satisfiable, still so after 0.01n more clauses; with m = n a strong component of 420 literals (210 variables with their complements) made the instance unsatisfiable.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc6a-ps-gz) p.52

## Where it is treated

| How | Section |
|---|---|
| defined | pf0b [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf0b/7.1.1/) |
| defined | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf6a/7.2.2.2/) |
| defined | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/v4f6/7.2.2.2/) |
| defined | v4b [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/v4b/7.2.2.2/) |
| defined | v4f0 [§7.1.1 Boolean basics (with the opening of Section 7.1)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/v4f0/7.1.1/) |
| defined | v4a [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/v4a/7.1.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Strong component](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/strong-component/) | (observed) | pf6a p.52 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc6a-ps-gz)) |
| → applied-to | [2SAT](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/two-sat/) | (observed) | pf6a p.52 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc6a-ps-gz)) |
| ← required by | [Theorem K (2SAT via strong components)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/theorem-7-1-1k/) | (observed) | pf0b p.16 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc0b-ps-gz)) |
| ← required by | [Theorem 7.2.2.2C (the 2SAT threshold is 1)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/theorem-7-2-2-2c/) | (observed) | pf6a p.52 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc6a-ps-gz)) |
| ← required by | [2SAT](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/two-sat/) | (observed) | pf6a p.52 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc6a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all4a-pre.ps.gz:269`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/errata/#all4a-pre-ps-gz-269) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/v4a/) | p. 544, replacement for answer 54 | answer | Answer 54 is replaced by a short argument that a strong component containing x and not-x is closed under complementation. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [wikidata-oeis-7-2-2-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/research/crosswalk/wikidata-oeis-7-2-2-backtracking/) | `research/crosswalk/wikidata-oeis-7-2-2-backtracking/` | 5 observation, 1 obstruction | 7 |
| [printed-pf0-handoff-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/research/inventory/printed-pf0-handoff-locators/) | `research/inventory/printed-pf0-handoff-locators/` | – | 2 |
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/classifications/msc2020/) | [`05C20`](https://zbmath.org/classification/?q=cc%3A05C20) Directed graphs (digraphs), tournaments | related | (observed) | code and label 'Directed graphs (digraphs), tournaments' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): code and label 'Directed graphs (digraphs), tournaments' re-read in the pinned MSC_2020.csv (sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/classifications/msc2020/) | [`68R10`](https://zbmath.org/classification/?q=cc%3A68R10) Graph theory (including graph drawing) in computer science | related | (observed) | code and label 'Graph theory (including graph drawing) in computer science' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): code and label 'Graph theory (including graph drawing) in computer science' re-read in the pinned MSC_2020.csv (sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/classifications/wikidata/) | [`Q17098063`](https://www.wikidata.org/wiki/Q17098063) | exact match | (observed) | Wikidata item 'implication graph' (directed graph representing a Boolean expression), enwiki sitelink en:Implication_graph, fetched from Special:EntityData rev 2393738924 2026-12-08T00:39:59Z ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); match strength is a classification judgement: the item is the implication graph of 2-CNF clauses, the record's concept; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item 'implication graph' (directed graph representing a Boolean expression), enwiki sitelink Implication graph, not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/classifications/wikipedia/) | [`en:Implication_graph`](https://en.wikipedia.org/wiki/Implication_graph) | exact match | (observed) | enwiki sitelink of Wikidata Q17098063 ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); same match as the item: the item is the implication graph of 2-CNF clauses, the record's concept; match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page 'Implication graph' is an article, not a redirect, with wikibase_item=Q17098063 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
