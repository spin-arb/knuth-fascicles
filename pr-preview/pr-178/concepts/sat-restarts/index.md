# Literal flushing and restarts in CDCL

> Periodically undo the trail down to the first level whose decision is no longer among the most active variables, gated by an agility measure; a partial restart that keeps useful work.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/concepts/sat-restarts/

Concept `sat-restarts`, type technique.

# Literal flushing and restarts in CDCL

Periodically undo the trail down to the first level whose decision is no longer among the most active variables, gated by an agility measure; a partial restart that keeps useful work.

- **Record**: `sat-restarts` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/sat-restarts.toml))
- **Type**: technique
- **Aliases**: literal flushing, partial restart, agility, reusing the trail

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### How it works

- **method** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/pf6a/7.2.2.2/), p. 75 (draft pagination); observed): Let x_k be the unassigned variable of maximum activity. Restarting from level 0 with saved phases would essentially reassign every variable more active than x_k as before, so jump back only partway: d' = 0; while ACT(|L_(i_(d'+1))|) \>= ACT(k), d' += 1; if d' \< d, backjump to level d' (eq. (126)), flushing levels d'+1..d and keeping the rest.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/sources/#src-fasc6a-ps-gz) p.75

### Results

- **formula** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/pf6a/7.2.2.2/), p. 76 (draft pagination); observed): Agility (127): on every literal placed on the trail, AGILITY \<- AGILITY - (AGILITY \>\> 13) + (((OVAL(|l|) - VAL(|l|)) & 1) \<\< 19); i.e. a = AGILITY/2^32 decays by the factor 1 - delta and gains delta when l's polarity differs from its previous one, delta = 2^-13 ~ 0.0001. High agility: many recent flips; low: the solver is in a rut.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/sources/#src-fasc6a-ps-gz) p.76
- **formula** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/pf6a/7.2.2.2/), p. 76 (draft pagination); observed): Flush schedule (Table 4): when M reaches M_f, set M_f = M + Delta_f with Delta_f from the reluctant doubling sequence 1, 1, 2, 1, 1, 2, 4, 1, ... (exercise 293), and flush only if a \<= theta^j psi for Delta_f = 2^j, with psi = 1/6 and theta = 17/16 (thresholds about .17, .18, .19, ..., .39 for Delta_f = 1, 2, 4, ..., 16384); psi can be raised or lowered to flush more or less.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/sources/#src-fasc6a-ps-gz) p.76

### Examples

- **example** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/pf6a/7.2.2.2/), p. 76 (draft pagination); observed): In Table 3, if ACT(49) exceeds every other unassigned variable's activity and the decision activity on level 15, while the decisions on levels 1-14 are at least ACT(49), the literals above level 14 are flushed and a new level 15 starts.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/sources/#src-fasc6a-ps-gz) p.76

### Limitations

- **limitation** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/pf6a/7.2.2.2/), p. 76 (draft pagination); observed): Flushing can be extremely helpful but harmful when it abandons a productive line of search; agility is the guard.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/sources/#src-fasc6a-ps-gz) p.76

### History

- **history** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/pf6a/7.2.2.2/), p. 75 (draft pagination); observed): Literal flushing with trail reuse from P. van der Tak, A. Ramos and M. Heule, J. Satisfiability, Boolean Modeling and Comp. 7 (2011), 133-138; agility from A. Biere, LNCS 4996 (2008), 28-33.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/sources/#src-fasc6a-ps-gz) p.75

## Where it is treated

| How | Section |
|---|---|
| defined | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/pf6a/7.2.2.2/) |
| defined | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/v4f6/7.2.2.2/) |
| defined | v4b [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/v4b/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Conflict-driven clause learning (CDCL)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/concepts/conflict-driven-clause-learning/) | (observed) | pf6a p.75 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/sources/#src-fasc6a-ps-gz)) |
| ← implemented by | [Algorithm 7.2.2.2C (Satisfiability by CDCL)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/concepts/algorithm-7-2-2-2c/) | (observed) | pf6a p.75-77 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/sources/#src-fasc6a-ps-gz)) |
| ← required by | [Reluctant doubling (Luby-Sinclair-Zuckerman restart sequence)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/concepts/reluctant-doubling/) | (provisional) | judgement: the p.77 use inside the flushing schedule of Algorithm C ties it to the restart machinery recorded there |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [oeis-named-sequences](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/research/crosswalk/oeis-named-sequences/) | `research/crosswalk/oeis-named-sequences/` | 5 gap, 1 observation, 1 lead | 4 |
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [wikidata-oeis-7-2-2-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/research/crosswalk/wikidata-oeis-7-2-2-backtracking/) | `research/crosswalk/wikidata-oeis-7-2-2-backtracking/` | 5 observation, 1 obstruction | 7 |
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/classifications/msc2020/) | [`68R07`](https://zbmath.org/classification/?q=cc%3A68R07) Computational aspects of satisfiability | related | (observed) | code and label 'Computational aspects of satisfiability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p75, match agreed |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/classifications/acm-ccs-2012/) | `10010583.10010717.10010721.10010727` | related | (observed) | concept 'Hardware → Hardware validation → Functional verification → Theorem proving and SAT solving' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p75, match agreed |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/classifications/oeis/) | [`A182105`](https://oeis.org/A182105) | related | (observed) | entry name 'Number of elements merged by bottom-up merge sort.'; quoted terms compared with the entry data in [`research/crosswalk/oeis-named-sequences/data/oeis/id-A182105.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/oeis-named-sequences/data/oeis/id-A182105.json) (oeis.org JSON, sha256 864152db302f…, 2026-12-07): entry is the reluctant doubling (Luby) sequence: its references cite pre-fascicle 6A Section 7.2.2.2 eq. (97) and Fascicle 6 eq. (130), and its links Luby, Sinclair and Zuckerman 1993; match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/classifications/wikidata/) | [`Q17008878`](https://www.wikidata.org/wiki/Q17008878) | related | (observed) | Wikidata item 'Conflict Driven Clause Learning' (SAT solving algorithm), enwiki sitelink en:Conflict-driven_clause_learning, fetched from Special:EntityData rev 2565970888 2026-12-08T00:39:59Z ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); match strength is a classification judgement: restarts in CDCL; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item 'Conflict Driven Clause Learning' (SAT solving algorithm), enwiki sitelink Conflict-driven clause learning, not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/classifications/wikipedia/) | [`en:Conflict-driven_clause_learning`](https://en.wikipedia.org/wiki/Conflict-driven_clause_learning) | related | (observed) | enwiki sitelink of Wikidata Q17008878 ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); same match as the item: restarts in CDCL; match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page 'Conflict-driven clause learning' is an article, not a redirect, with wikibase_item=Q17008878 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
