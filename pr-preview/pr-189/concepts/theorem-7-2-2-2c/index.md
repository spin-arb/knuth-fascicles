# Theorem 7.2.2.2C (the 2SAT threshold is 1)

> Random 2SAT with floor(cn) clauses is almost surely satisfiable if c < 1 and almost surely unsatisfiable if c > 1.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/concepts/theorem-7-2-2-2c/

Concept `theorem-7-2-2-2c`, type theorem.

# Theorem 7.2.2.2C (the 2SAT threshold is 1)

Random 2SAT with floor(cn) clauses is almost surely satisfiable if c < 1 and almost surely unsatisfiable if c > 1.

- **Record**: `theorem-7-2-2-2c` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/theorem-7-2-2-2c.toml))
- **Type**: theorem
- **Aliases**: Theorem C (7.2.2.2), Chvatal-Reed theorem

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf6a/7.2.2.2/), p. 52 (draft pagination); observed): An s-chain is a sequence of s strictly distinct literals l1...ls (2^s n^(s falling) of them); it stands for the clauses (~l1 OR l2), ..., (~l(s-1) OR ls) (85), i.e. the paths l1 -\> ... -\> ls and ~ls -\> ... -\> ~l1 (86).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc6a-ps-gz) p.52
- **definition** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf6a/7.2.2.2/), p. 53 (draft pagination); observed): An s-snare (C,t,u), 1 \< t \<= s, 1 \<= |u| \< s, adds to the chain's clauses (lt OR l1) and either (~ls OR lu) for u \> 0 or (~ls OR ~l(-u)) for u \< 0 (87), i.e. ~lt -\> l1 and ls -\> l|u| or ls -\> ~l|u|; there are 2^(s+1) (s-1)^2 n^(s falling) s-snares.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc6a-ps-gz) p.53
- **definition** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf6a/7.2.2.2/), p. 53 (draft pagination); observed): A t-snake is the snare (C,t,-t) of a (2t-1)-chain with lt in the middle: its 2t clauses, (85) plus (lt OR l1) and (~ls OR ~lt), close into a strong component containing lt and ~lt, so it makes the formula unsatisfiable (example t = 5 on x1...x9: 10 clauses, 20 arcs).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc6a-ps-gz) p.53

### Results

- **theorem** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf6a/7.2.2.2/), p. 52 (draft pagination); observed): For fixed c, lim_{n -\> infinity} S2(floor(cn), n) = 1 if c \< 1 and = 0 if c \> 1 (eq. (84)).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc6a-ps-gz) p.52
- **theorem** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf6a/7.2.2.2/), p. 54 (draft pagination); observed): Sharper window (Bollobas, Borgs, Chayes, Kim and Wilson, Random Structures & Algorithms 18 (2001), 201-256): S2(floor(n - n^(3/4)), n) = exp(-Theta(n^(-1/4))) and S2(floor(n + n^(3/4)), n) = exp(-Theta(n^(1/4))) (eq. (98)).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc6a-ps-gz) p.54
- **proof** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf6a/7.2.2.2/), p. 53 (draft pagination); observed): c \< 1, first moment: every unsatisfiable 2SAT formula contains all clauses of some snare (exercise 200); with X(C,t,u) = \[all clauses of the snare present\] (88), E X(C,t,u) \<= m^(s+1) / (2n(n-1))^(s+1) (89), and summing, E X \<= sum_{s\>=0} 2^(s+1) s(s-1) n^s (m/(2n(n-1)))^(s+1) = (2/n) (m/(n-1-m))^3 (via eq. 1.2.9-(20)). For m = n - n^(3/4) this is O(n^(-1/4)), so S2(floor(n - n^(3/4)), n) \>= Pr(X = 0) \>= 1 - O(n^(-1/4)) (90).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc6a-ps-gz) p.53
- **proof** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf6a/7.2.2.2/), p. 53 (draft pagination); observed): c \> 1, second moment: X_C = \[each clause of the snake occurs exactly once\] (91) has E X_C = f(2t), where f(r) = m^(r falling) (2n(n-1) - r)^(m-r) / (2n(n-1))^m (92) = (m/(2n(n-1)))^r (1 + O(r^2/m) + O(rm/n^2)) (93). Over all R = 2^(2t-1) n^(2t-1 falling) snakes, E X = R f(2t) and E X_C X_D = f(4t - r) when C and D share r clauses (94); so E X^2/(E X)^2 = sum_{r=0}^{2t} p_r (2n(n-1)/m)^r (1 + O(t^2/n)) (95), p_r being the chance that a random snake shares r clauses with a fixed one.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc6a-ps-gz) p.53
- **proof** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf6a/7.2.2.2/), p. 54 (draft pagination); observed): Snake interactions give (2n)^r p_r = O(t^4/n) + O(t)\[r \>= t\] + O(n)\[r = 2t\] for 1 \<= r \<= 2t (96, exercise 201); with t = floor(n^(1/5)) and m = floor(n + n^(5/6)) the second moment principle yields S2(floor(n + n^(5/6)), n) = O(n^(-1/30)) (97, exercise 202).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc6a-ps-gz) p.54

### History

- **history** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf6a/7.2.2.2/), p. 52 (draft pagination); observed): Discovered in 1991 by V. Chvatal and B. Reed (FOCS 33 (1992), 620-627), whose proof uses 'snares and snakes'; obtained independently by A. Goerdt (J. Comp. Syst. Sci. 53 (1996), 469-486) and W. Fernandez de la Vega (Theor. Comp. Sci. 265 (2001), 131-146).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc6a-ps-gz) p.52

## Where it is treated

| How | Section |
|---|---|
| defined | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf6a/7.2.2.2/) |
| defined | `v4f6:7.2.2.2:thm-C` (no unit record yet) |
| defined | `v4b:7.2.2.2:thm-C` (no unit record yet) |
| defines (unit record) | v4b [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/v4b/7.2.2.2/) |
| defines (unit record) | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/v4f6/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → analyses | [2SAT](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/concepts/two-sat/) | (observed) | pf6a p.52 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc6a-ps-gz)) |
| → analyses | [Satisfiability threshold (phase transition of random k-SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/concepts/sat-threshold/) | (observed) | pf6a p.51-52 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc6a-ps-gz)) |
| → requires | [Implication digraph of 2SAT clauses](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/concepts/implication-digraph/) | (observed) | pf6a p.52 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc6a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [wikidata-oeis-7-2-2-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/research/crosswalk/wikidata-oeis-7-2-2-backtracking/) | `research/crosswalk/wikidata-oeis-7-2-2-backtracking/` | 5 observation, 1 obstruction | 7 |
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/classifications/msc2020/) | [`68Q87`](https://zbmath.org/classification/?q=cc%3A68Q87) Probability in computer science (algorithm analysis, random structures, phase transitions, etc.) | broader external class | (observed) | code and label 'Probability in computer science (algorithm analysis, random structures, phase transitions, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p52, match agreed |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/classifications/msc2020/) | [`60C05`](https://zbmath.org/classification/?q=cc%3A60C05) Combinatorial probability | related | (observed) | code and label 'Combinatorial probability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p52, match agreed |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/classifications/msc2020/) | [`05C80`](https://zbmath.org/classification/?q=cc%3A05C80) Random graphs (graph-theoretic aspects) | related | (observed) | code and label 'Random graphs (graph-theoretic aspects)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p52, match agreed |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/classifications/wikidata/) | [`Q4596967`](https://www.wikidata.org/wiki/Q4596967) | related | (observed) | Wikidata item '2-satisfiability' (theoretical computer science problem), enwiki sitelink en:2-satisfiability, fetched from Special:EntityData rev 2565954515 2026-12-08T00:39:59Z ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); match strength is a classification judgement: the threshold of random 2SAT; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item '2-satisfiability' (theoretical computer science problem), enwiki sitelink 2-satisfiability, not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/classifications/wikipedia/) | [`en:2-satisfiability`](https://en.wikipedia.org/wiki/2-satisfiability) | related | (observed) | enwiki sitelink of Wikidata Q4596967 ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); same match as the item: the threshold of random 2SAT; match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page '2-satisfiability' is an article, not a redirect, with wikibase_item=Q4596967 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
