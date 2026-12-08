# Algorithm 7.2.2.2S (Survey propagation)

> Iterate survey, flexibility and reinforcement messages until the clauses look pseudo-satisfied, then fix the strongly biased variables and leave a residual problem for another solver. Knuth's implementation, per his programs page, is SAT9.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/concepts/algorithm-7-2-2-2s/

Concept `algorithm-7-2-2-2s`, type algorithm.

# Algorithm 7.2.2.2S (Survey propagation)

Iterate survey, flexibility and reinforcement messages until the clauses look pseudo-satisfied, then fix the strongly biased variables and leave a residual problem for another solver. Knuth's implementation, per his programs page, is SAT9.

- **Record**: `algorithm-7-2-2-2s` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-2-2s.toml))
- **Type**: algorithm
- **Aliases**: Algorithm 7.2.2.2S (survey propagation SAT solver), Algorithm S (7.2.2.2), SP with reinforcement

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf6a/7.2.2.2/), p. 93 (draft pagination); observed): Input: m nonempty clauses on n variables and parameters kappa (reinforcement damping), N0 and N (minimum and maximum iterations), epsilon (convergence tolerance) and psi (confidence). Output: values for most variables so that the remaining clauses are easy, or unsuccessful termination.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/sources/#src-fasc6a-ps-gz) p.93

### How it works

- **method** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf6a/7.2.2.2/), p. 93 (draft pagination); observed): S1-S8: random surveys, zero reinforcements and flexibilities; on odd iterations i \>= N0, strengthen the reinforcement (which starts at 0 and approaches 1 exponentially under the damping factor kappa), update reinforcements by (158), failing if some pi_l = pi_~l = 0, and test pseudo-satisfiability (every clause has a literal not apparently false, in the sense of exercise 358), exiting to S8 if so; otherwise recompute flexibilities (154) and surveys (157), tracking the largest change delta, looping while delta \>= epsilon; S8 fixes every variable whose field has |p - q| \>= psi (exercise 362).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/sources/#src-fasc6a-ps-gz) p.93

### Cost and measurements

- **data** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf6a/7.2.2.2/), p. 93 (draft pagination); observed): Defaults kappa = .995, N0 = 5, N = 1000, epsilon = .01, psi = .50.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/sources/#src-fasc6a-ps-gz) p.93
- **data** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf6a/7.2.2.2/), p. 93 (draft pagination); observed): Random 3SAT with 42,000 clauses on 10,000 variables: pseudo-satisfiable at i = 143 (delta about .43), S8 fixed 8,282 variables and unit propagation 57 more, about 218 Mmu; the residual 1526 2-clauses and 196 3-clauses on 1464 variables took WalkSAT 626 steps and 42 Kmu.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/sources/#src-fasc6a-ps-gz) p.93
- **data** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf6a/7.2.2.2/), p. 94 (draft pagination); observed): Random 3SAT with n = 10^6, m = 4.2n: more than 800,000 variables eliminated in 32.8 Gmu, then WalkSAT finished with 8.5 Mmu.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/sources/#src-fasc6a-ps-gz) p.94
- **data** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf6a/7.2.2.2/), p. 94 (draft pagination); observed): With 4,250,000 clauses on a million variables the defaults failed; kappa = .9999, N0 = 9 gave a poorly biased distribution of (pi_v, pi_~v) after 110 iterations (delta about 0.0098); epsilon = .001 with N = 2000 reached pseudo-satisfaction at i = 1373 with strong biases; psi had to be raised to .99, after which more than 800,000 variables were set and a solution found in 210 Gmu (21 Mmu of it WalkSAT).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/sources/#src-fasc6a-ps-gz) p.94

### Limitations

- **limitation** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf6a/7.2.2.2/), p. 95 (draft pagination); observed): Success is not guaranteed; best used as preliminary screening to set the most delicate variables, not run to full satisfaction (p.93).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/sources/#src-fasc6a-ps-gz) p.95

### History

- **history** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf6a/7.2.2.2/), p. 93 (draft pagination); observed): Incorporates two ideas from C. Baldassi's 2012 implementation: reinforcement strength starting at 0 and approaching 1 exponentially, and rating variables 1, 0 or \* by the largest component of their field, stopping when every clause has a literal that is true or \*.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/sources/#src-fasc6a-ps-gz) p.93

## Where it is treated

| How | Section |
|---|---|
| defined | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf6a/7.2.2.2/) |
| defined | v4b [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/v4b/7.2.2.2/) |
| defined | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/v4f6/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → implements | [Survey propagation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/concepts/survey-propagation/) | (observed) | pf6a p.93 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/sources/#src-fasc6a-ps-gz)) |
| → solves | [Satisfiability (SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/concepts/satisfiability-problem/) | (observed) | pf6a p.93 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/sources/#src-fasc6a-ps-gz)) |
| → requires | [Unit propagation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/concepts/unit-propagation/) | (observed) | pf6a p.93 (applied to the reduced problem) ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/sources/#src-fasc6a-ps-gz)) |
| → requires | [Algorithm 7.2.2.2W (WalkSAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/concepts/algorithm-7-2-2-2w/) | (observed) | pf6a p.93-94 (finishes the residual problem) ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/sources/#src-fasc6a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f6.textxt:54`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/errata/#err4f6-textxt-54) | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/v4f6/) | p. 94, new paragraph at bottom of page | new-text | Adds a paragraph: results improve further if step S8 may backtrack, resetting less-biased variables, citing Marino, Parisi and Ricci-Tersenghi (Nature Communications, 2016). | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [facetless-first-placements: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/research/crosswalk/facetless-first-placements/) | `research/crosswalk/facetless-first-placements/` | – | 1 |
| [printed-facets-second-reader: second reading of the facets on printed-work concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/research/crosswalk/printed-facets-second-reader/) | `research/crosswalk/printed-facets-second-reader/` | 3 observation, 1 counterexample, 1 obstruction | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/classifications/msc2020/) | [`68R07`](https://zbmath.org/classification/?q=cc%3A68R07) Computational aspects of satisfiability | broader external class | (observed) | code and label 'Computational aspects of satisfiability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-07); placement is a classification judgement: a SAT-solving algorithm (programs.html SAT9, already the record's relation); second reading 2026-12-08: code re-read in the authority (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/classifications/msc2020/) | [`68T20`](https://zbmath.org/classification/?q=cc%3A68T20) Problem solving in the context of artificial intelligence (heuristics, search strategies, etc.) | related | (observed) | code and label 'Problem solving in the context of artificial intelligence (heuristics, search strategies, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-07); placement is a classification judgement: a message-passing heuristic, not a complete search; second reading 2026-12-08: code re-read in the authority (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/classifications/acm-ccs-2012/) | `10003752.10003790.10003794` | broader external class | (observed) | concept 'Theory of computation → Logic → Automated reasoning' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-07); match strength is a classification judgement: SAT solving under automated reasoning, as for satisfiability-problem; second reading 2026-12-08: code re-read in the authority (ACM CCS 2012 SKOS sha256 49f791172553…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/classifications/wikidata/) | [`Q875276`](https://www.wikidata.org/wiki/Q875276) | related | (observed) | Wikidata Query Service 2026-12-07: the English Wikipedia article 'Boolean satisfiability problem' is about Q875276 ('boolean satisfiability problem') ([`research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json)); match strength is a judgement: the problem the algorithm addresses; no Wikidata item for survey propagation as a method was found (entity search hits are untitled items, data/wikidata-entitysearch-2026-12-07.json); match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (Wikidata Query Service 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/classifications/wikidata/) | [`Q4060686`](https://www.wikidata.org/wiki/Q4060686) | related | (observed) | Wikidata Query Service 2026-12-07: the English Wikipedia article 'Belief propagation' is about Q4060686 ('belief propagation') ([`research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json)); match strength is a judgement: survey propagation is a message-passing method of the belief-propagation family; our judgement, not a located statement of Knuth's; match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (Wikidata Query Service 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/classifications/wikipedia/) | `en:Boolean satisfiability problem` | related | (observed) | article title confirmed as the enwiki sitelink of Q875276 by the Wikidata Query Service, 2026-12-07 ([`research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json)); match strength is a judgement: enwiki sitelink of Q875276; match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (Wikipedia pageprops 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/classifications/acm-ccs-2012/) | `10010583.10010717.10010721.10010727` | related | (provisional) | concept 'Hardware → Hardware validation → Functional verification → Theorem proving and SAT solving' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-08); match strength is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
