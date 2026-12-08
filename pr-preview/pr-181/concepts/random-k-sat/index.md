# Random k-SAT

> The probability model of m random k-clauses on n variables, studied through the chance of satisfiability, the number of solutions, and the stopping time at which satisfiability is lost.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/random-k-sat/

Concept `random-k-sat`, type mathematical-object.

# Random k-SAT

The probability model of m random k-clauses on n variables, studied through the chance of satisfiability, the number of solutions, and the stopping time at which satisfiability is lost.

- **Record**: `random-k-sat` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/random-k-sat.toml))
- **Type**: mathematical-object
- **Aliases**: random satisfiability, rand(k,m,n,seed)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf6a/7.2.2.2/), p. 47 (draft pagination); observed): There are N = 2^k C(n,k) clauses of k distinct variables. q_m = Q_m / C(N,m) is the probability that m distinct random clauses are satisfiable, Q_m counting the m-sets of clauses satisfied by at least one vector x1...xn.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc6a-ps-gz) p.47
- **definition** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf6a/7.2.2.2/), p. 49 (draft pagination); observed): The natural generator samples clauses with replacement (all N^m sequences equally likely); its satisfiability probability q^_m satisfies q^_m \>= q_m, never reaches 0 while q_N = 0, and differs noticeably from q_m when N is small (birthday paradox).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc6a-ps-gz) p.49
- **definition** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf6a/7.2.2.2/), p. 50 (draft pagination); observed): S_k(m,n) = Pr(m random kSAT clauses, sampled with replacement, are satisfiable) (eq. (80)); instances rand(k,m,n,seed) are generated pseudorandomly.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc6a-ps-gz) p.50

### Results

- **formula** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf6a/7.2.2.2/), p. 48 (draft pagination); observed): Stopping time P (number of clauses received when they first become unsatisfiable): Pr(P = m) = p_m = q_{m-1} - q_m; by summation by parts E P = sum_m q_m (74) and E P^2 = sum_m (2m+1) q_m (75).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc6a-ps-gz) p.48
- **formula** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf6a/7.2.2.2/), p. 50 (draft pagination); observed): q^_m = sum_{t=0}^{N} {m over t} t! q_t C(N,t) / N^m (eq. (77), Stirling subset numbers); for the stopping time with replacement, E P^ = sum_{m=0}^{N-1} N/(N-m) q_m (78) and E P^2 = sum_{m=0}^{N-1} N/(N-m) q_m (1 + 2(N/(N-1) + ... + N/(N-m))) (79).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc6a-ps-gz) p.50

### Cost and measurements

- **data** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf6a/7.2.2.2/), p. 47 (draft pagination); observed): Exact for k = 3, n = 5 (N = 80, Fig. 40): q20 ~ 0.776, q30 ~ 0.179, q40 ~ 0.016; q8 \< 1 already (exercise 179); Q70 = 32 and q70 = 32/1646492110120 ~ 2\*10^-11. Each vector satisfies exactly (2^k - 1) C(n,k) = (1 - 2^-k) N of the k-clauses.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc6a-ps-gz) p.47
- **data** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf6a/7.2.2.2/), p. 48 (draft pagination); observed): Number T_m of satisfying vectors for k = 3, n = 5 (Fig. 41): T0 = 32, T1 = 28, T2 is 24, 25 or 26 with probabilities (2200, 480, 480)/3160 (mean ~ 24.5, sd ~ 0.743); T20 ~ 1.47 +- 1.17, equal to 1 more than 33% of the time, Pr(T20 \> 4) ~ 0.013; T30 ~ 0.20 +- 0.45, below 2 more than 98% of the time but up to 11; Pr(T40 \> 1) \< 1/4700.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc6a-ps-gz) p.48
- **data** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf6a/7.2.2.2/), p. 49 (draft pagination); observed): For n = 5 the stopping times are 4.06 +- 1.19 (1SAT), 11.60 +- 3.04 (2SAT), 25.22 +- 5.98 (3SAT; variance ~ 35.73), 43.39 +- 7.62 (4SAT). S_{k,n} = E P_{k,n} (eq. (76)).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc6a-ps-gz) p.49
- **data** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf6a/7.2.2.2/), p. 50 (draft pagination); observed): For k = 3, n = 5 the stopping time with replacement is 30.58 +- 9.56, noticeably above P's; for large n, q^_m and q_m are essentially indistinguishable.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc6a-ps-gz) p.50

### Limitations

- **limitation** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf6a/7.2.2.2/), p. 47 (draft pagination); observed): Real-world instances are highly nonrandom, and deviations from randomness change running times dramatically, so random-clause theory can mislead about practice; exact formulas seem out of reach for n \> 5 (p.50).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc6a-ps-gz) p.47

## Where it is treated

| How | Section |
|---|---|
| defined | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf6a/7.2.2.2/) |
| defined | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/v4f6/7.2.2.2/) |
| defined | v4b [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/v4b/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → specialises | [Satisfiability (SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/satisfiability-problem/) | (observed) | pf6a p.47 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc6a-ps-gz)) |
| → requires | [Stirling numbers of the second kind (set partitions into m blocks)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/stirling-subset-number/) | (observed) | pf6a p.50 eq. (77) ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc6a-ps-gz)) |
| ← analysed by | [Satisfiability threshold (phase transition of random k-SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/sat-threshold/) | (observed) | pf6a p.50 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc6a-ps-gz)) |
| ← approached by | [Survey propagation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/survey-propagation/) | (observed) | pf6a p.91 (random instances near the threshold) ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc6a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f6.textxt:136`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/errata/#err4f6-textxt-136) | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/v4f6/) | p. 221, replacement for last line of answer 195 | bibliography | Replaces the last line of answer 195 with a citation of Coja-Oghlan and Panagiotou, Advances in Math. 288 (2016), 985-1068. | (observed) |
| [`err4f6.textxt:39`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/errata/#err4f6-textxt-39) | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/v4f6/) | p. 51, the line after {\eq(82)} | bibliography | Adds a citation (M. Hajiaghayi and G. B. Sorkin, arXiv math/0310193, 2003) ahead of Kaporis et al. in the bracketed references after (82) on random 3SAT thresholds. | (observed) |
| [`err4f6.textxt:40`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/errata/#err4f6-textxt-40) | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/v4f6/) | p. 51, line $-9$ | bibliography | Fills in the page numbers (59-68) for a STOC 2015 paper previously cited as 'to appear'. | (observed) |
| [`err4f6.textxt:51`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/errata/#err4f6-textxt-51) | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/v4f6/) | p. 80, line 22 | wording | Extends a sentence about the problem being tackled to cover also the case N = infinity. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [wikidata-oeis-7-2-2-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/research/crosswalk/wikidata-oeis-7-2-2-backtracking/) | `research/crosswalk/wikidata-oeis-7-2-2-backtracking/` | 5 observation, 1 obstruction | 7 |
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/classifications/msc2020/) | [`68Q87`](https://zbmath.org/classification/?q=cc%3A68Q87) Probability in computer science (algorithm analysis, random structures, phase transitions, etc.) | broader external class | (observed) | code and label 'Probability in computer science (algorithm analysis, random structures, phase transitions, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p47, match agreed |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/classifications/msc2020/) | [`60C05`](https://zbmath.org/classification/?q=cc%3A60C05) Combinatorial probability | related | (observed) | code and label 'Combinatorial probability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p47, match agreed |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/classifications/msc2020/) | [`68R07`](https://zbmath.org/classification/?q=cc%3A68R07) Computational aspects of satisfiability | related | (observed) | code and label 'Computational aspects of satisfiability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p47, match agreed |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/classifications/acm-ccs-2012/) | `10003752.10010061` | broader external class | (observed) | concept 'Theory of computation → Randomness, geometry and discrete structures' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p47, match agreed |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/classifications/wikidata/) | [`Q875276`](https://www.wikidata.org/wiki/Q875276) | related | (observed) | Wikidata item 'boolean satisfiability problem' (problem of determining if a Boolean formula could be made true), enwiki sitelink en:Boolean_satisfiability_problem, fetched from Special:EntityData rev 2572851062 2026-12-08T00:39:59Z ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); match strength is a classification judgement: random instances of satisfiability; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item 'boolean satisfiability problem' (problem of determining if a Boolean formula could be made true), enwiki sitelink Boolean satisfiability problem, not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/classifications/wikipedia/) | [`en:Boolean_satisfiability_problem`](https://en.wikipedia.org/wiki/Boolean_satisfiability_problem) | related | (observed) | enwiki sitelink of Wikidata Q875276 ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); same match as the item: random instances of satisfiability; match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page 'Boolean satisfiability problem' is an article, not a redirect, with wikibase_item=Q875276 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
