# Ballot numbers C_pq (Catalan triangle)

> C_pq counts parenthesis strings with p '(' and q ')' that complete to nested strings, i.e. lattice paths from (p,q) to (0,0) staying in p <= q; it organises Algorithm P's recursion, unranking, random generation and the Christmas tree pattern's row counts.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/concepts/ballot-number/

Concept `ballot-number`, type sequence.

# Ballot numbers C_pq (Catalan triangle)

C_pq counts parenthesis strings with p '(' and q ')' that complete to nested strings, i.e. lattice paths from (p,q) to (0,0) staying in p <= q; it organises Algorithm P's recursion, unranking, random generation and the Christmas tree pattern's row counts.

- **Record**: `ballot-number` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/ballot-number.toml))
- **Type**: sequence
- **Aliases**: Catalan triangle, C_pq

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf4a/7.2.1.6/), p. 11 (draft pagination); observed): Ballot interpretation (de Moivre, 1711): sequences of p+q ballots whose running tally never favours the candidate with p votes over the one with q votes; equivalently C_pq is the number of paths from node pq to node 00 in the infinite digraph (28), '(' a step left and ')' a step up.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc4a-ps-gz) p.11; eq. (28) p.12

### Results

- **formula** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf4a/7.2.1.6/), p. 11 (draft pagination); observed): C_pq = C_p(q-1) + C_(p-1)q for 0 \<= p \<= q != 0, C_00 = 1, and C_pq = 0 if p \< 0 or p \> q; closed form C_pq = (q-p+1)/(q+1) binom(p+q,p) = binom(p+q,p) - binom(p+q,p-1) = \[z^p\] C(z)^{q-p+1}.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc4a-ps-gz) p.11; eqs. (21), (23), (24)
- **formula** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf4a/7.2.1.6/), p. 11 (draft pagination); observed): Recursion-tree identity: node pq of Algorithm P's recursion tree has C_pq leaves and occurs C_(n-q)(n-1-p) times on level n-1-p, so sum_q C_(n-q)(n-1-p) C_pq = C_n for 0 \<= p \< n.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc4a-ps-gz) p.11; eqs. (25)-(27)
- **formula** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf4a/) [§7.2.1.6, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf4a/7.2.1.6/exercises/), p. 36 (draft pagination); observed): Generalized Catalan polynomials (exercise 46): C_pq(x) = C_p(q-1)(x) + x^{q-p} C_(p-1)q(x); at x = -1 they measure the imbalance of a bipartite transposition graph, which forbids a perfect Gray code for nested strings when n \>= 5 is odd (exercise 48, Ruskey-Proskurowski).
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc4a-ps-gz) p.36; exercises 46, 48 p.36-37; answer 48

### Cost and measurements

- **data** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf4a/7.2.1.6/), p. 11 (draft pagination); observed): Rows of the triangle (22): 1; 1 1; 1 2 2; 1 3 5 5; 1 4 9 14 14; 1 5 14 28 42 42; 1 6 20 48 90 132 132; each entry is the sum of its neighbours above and to the left and the diagonal is C_n.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc4a-ps-gz) p.11; eq. (22)

## Where it is treated

| How | Section |
|---|---|
| defined | pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf4a/7.2.1.6/) |
| defined | v4f4 [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/v4f4/7.2.1.6/) |
| defined | v4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/v4a/7.2.1.6/) |
| occurs | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf6a/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → counts | [Strings of nested parentheses and their encodings](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/concepts/nested-parentheses/) | (observed) | pf4a p.11: C_pq = \|A_pq\|, the strings of (5) ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc4a-ps-gz)) |
| ← required by | [Algorithm 7.2.1.6U (Unrank a string of nested parentheses)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/concepts/algorithm-7-2-1-6u/) | (observed) | pf4a p.12 digraph (28) ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc4a-ps-gz)) |
| ← specialised by | [Catalan numbers C_n](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/concepts/catalan-number/) | (observed) | pf4a p.11: C_n = C_nn on the diagonal of (22) ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc4a-ps-gz)) |
| ← counted by | [Christmas tree pattern](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/concepts/christmas-tree-pattern/) | (observed) | pf4a p.19: row-length counts are C_k(n-k) ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc4a-ps-gz)) |
| ← required by | [Theorem 7.2.2.2U (random walk on satisfiable 3SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/concepts/theorem-7-2-2-2u/) | (observed) | pf6a p.78 (eq. (128)) ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc6a-ps-gz)) |
| ← required by | [Worm walk (depth sequence) of a forest](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/concepts/worm-walk/) | (observed) | pf4a p.13-14: probabilities from C_pq ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc4a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err1-2e.ps.gz:400`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/errata/#err1-2e-ps-gz-400) | v1e2 | p. 531, line -2 | history | The answer credits De Moivre (1708-1711) with resolving the ballot problem, with his formula. | (provisional) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf4a-facets-confirm: second reading of the pf4a (7.2.1.6) facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/research/crosswalk/pf4a-facets-confirm/) | `research/crosswalk/pf4a-facets-confirm/` | 3 observation, 1 obstruction | 1 |
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [pf4a-trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/research/inventory/pf4a-trees/) | `research/inventory/pf4a-trees/` | 9 observation, 4 next, 2 gap | 6 |
| [printed-v4f4-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/research/inventory/printed-v4f4-concept-locators/) | `research/inventory/printed-v4f4-concept-locators/` | 3  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/classifications/msc2020/) | [`05A15`](https://zbmath.org/classification/?q=cc%3A05A15) Exact enumeration problems, generating functions | broader external class | (observed) | code and label 'Exact enumeration problems, generating functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: code and label re-read in the pinned file (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/classifications/msc2020/) | [`05A10`](https://zbmath.org/classification/?q=cc%3A05A10) Factorials, binomial coefficients, combinatorial functions | related | (observed) | code and label 'Factorials, binomial coefficients, combinatorial functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: code and label re-read in the pinned file (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/classifications/acm-ccs-2012/) | `10002950.10003624.10003625.10003632` | broader external class | (observed) | concept 'Mathematics of computing → Discrete mathematics → Combinatorics → Enumeration' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: concept id and prefLabel path re-read in the pinned file (ACM CCS 2012 SKOS sha256 49f791172553…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/classifications/oeis/) | [`A009766`](https://oeis.org/A009766) | exact match | (observed) | entry name 'Catalan's triangle T(n,k) (read by rows): each term is the sum of the entries above and to the left, i.e., T(n,k) = Sum_' read at oeis.org (JSON, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: entry and name re-read in the pinned file (oeis.org entry JSON, fetched afresh, digest checked) and the match judged agree-with-note ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/classifications/wikidata/) | [`Q5051208`](https://www.wikidata.org/wiki/Q5051208) | exact match | (observed) | Wikidata item for the English Wikipedia article 'Catalan's triangle' (Wikidata Query Service, [`research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json)); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item 'Catalan's triangle' (None), enwiki sitelink Catalan's triangle, not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree with a note: the same numbers indexed differently (C_pq against the triangle's C(n,k)); exactMatch as a sequence family ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/classifications/wikipedia/) | `en:Catalan's triangle` | exact match | (observed) | article title confirmed as a sitelink of Q5051208 in [`research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page 'Catalan's triangle' is an article, not a redirect, with wikibase_item=Q5051208 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json)); match judged agree with a note: the same numbers indexed differently; exactMatch as a sequence family ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/classifications/wikidata/) | [`Q2253746`](https://www.wikidata.org/wiki/Q2253746) | related | (observed) | Wikidata item for the English Wikipedia article 'Bertrand's ballot theorem' (Wikidata Query Service, [`research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json)); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item 'Bertrand's ballot theorem' (theorem that, in an election where candidate A receives 𝑝 votes and candidate B receives 𝑞 votes (𝑝>𝑞), the probability that A will be strictly ahead of B throughout the count is (𝑝−𝑞)/(𝑝+𝑞)), enwiki sitelink Bertrand's ballot theorem, not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/classifications/wikipedia/) | `en:Bertrand's ballot theorem` | related | (observed) | article title confirmed as a sitelink of Q2253746 in [`research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page 'Bertrand's ballot theorem' is an article, not a redirect, with wikibase_item=Q2253746 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
