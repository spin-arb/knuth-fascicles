# Strings of nested parentheses and their encodings

> A string a1...a2n with n left and n right parentheses in which the kth '(' precedes the kth ')'; 7.2.1.6 uses it as the master encoding of forests and binary trees and gives five equivalent integer encodings (d, z, p, c and matchings) that all run through C_n values.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/nested-parentheses/

Concept `nested-parentheses`, type mathematical-object.

# Strings of nested parentheses and their encodings

A string a1...a2n with n left and n right parentheses in which the kth '(' precedes the kth ')'; 7.2.1.6 uses it as the master encoding of forests and binary trees and gives five equivalent integer encodings (d, z, p, c and matchings) that all run through C_n values.

- **Record**: `nested-parentheses` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/nested-parentheses.toml))
- **Type**: mathematical-object
- **Aliases**: properly nested parentheses, Dyck words, balanced parentheses, Catalan objects

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf4a/7.2.1.6/), p. 2 (draft pagination); observed): a1...a2n is properly nested iff it has n of each parenthesis and the kth '(' precedes the kth ')' for 1 \<= k \<= n; with ')' \< '(' the lexicographic listing is Algorithm P's order.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc4a-ps-gz) p.2
- **definition** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf4a/) [§7.2.1.6, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf4a/7.2.1.6/exercises/), p. 38 (draft pagination); observed): Exercise 60 extends to balanced strings (equal counts, not necessarily nested): each factors uniquely into atoms (a') and co-atoms (reversed atoms); the defect is half the total co-atom length and equals the number of k for which the kth ')' precedes the kth '('.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc4a-ps-gz) p.38; exercise 60 p.38

### How it works

- **construction** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf4a/7.2.1.6/), p. 1 (draft pagination); observed): Forest view: a worm crawling round the forest's periphery writes '(' on passing a node's left edge and ')' on its right edge, so the nodes are the matched pairs, preorder sorts pairs by their '(' and postorder by their ')'.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc4a-ps-gz) p.1; eqs. (1)-(3)

### Results

- **formula** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf4a/7.2.1.6/), p. 3 (draft pagination); observed): Run-length code: the string is ( )^{d1} ( )^{d2} ... ( )^{dn}, each kth '(' followed by d_k right parentheses, with d1+...+dk \>= k for 1 \<= k \< n and d1+...+dn = n; index code z1...zn (positions of the '('s) is an n-combination of {1..2n} with z_{k-1} \< zk \< 2k (z0 = 0), and dk = z_{k+1} - zk - 1.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc4a-ps-gz) p.3; eqs. (6)-(9)
- **formula** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf4a/7.2.1.6/), p. 4 (draft pagination); observed): Permutation code p1...pn: the kth ')' matches the pk-th '(' (the kth node in postorder is the pk-th in preorder); its inversion table c1...cn has c1 = 0, 0 \<= c_{k+1} \<= ck + 1, and ck = 2k - 1 - zk is the depth (level) of the kth node in preorder.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc4a-ps-gz) p.4; eqs. (10)-(11); exercise 3 p.31

### Examples

- **example** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf4a/7.2.1.6/), p. 2 (draft pagination); observed): Table 1 lists all 14 strings for n = 4 with their forests, binary trees, d, z, p, c codes and noncrossing handshake matchings of 2n people round a table.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc4a-ps-gz) p.2; Table 1

## Where it is treated

| How | Section |
|---|---|
| defined | pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf4a/7.2.1.6/) |
| defined | v4f4 [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4f4/7.2.1.6/) |
| defined | v4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4a/7.2.1.6/) |
| occurs | pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf4b/7.2.1.7/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → counts | [Catalan numbers C_n](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/catalan-number/) | (observed) | pf4a p.10 eq. (15): Algorithms P, B, N, L each output C_n objects ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc4a-ps-gz)) |
| → requires | [Combination ((s,t)-combination)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/combination/) | (observed) | pf4a p.3 eq. (8): z1...zn is a constrained n-combination of {1..2n} ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc4a-ps-gz)) |
| → requires | [Natural correspondence between forests and binary trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/forest-binary-tree-correspondence/) | (observed) | pf4a pp.1-2 eqs. (2), (4) ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc4a-ps-gz)) |
| ← solved by | [Algorithm 7.2.1.6L (Linked binary trees by rotations)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/algorithm-7-2-1-6l/) | (observed) | pf4a p.8: all n-node forests ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc4a-ps-gz)) |
| ← solved by | [Algorithm 7.2.1.6M (Pruning and grafting, answer 25)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/algorithm-7-2-1-6m/) | (observed) | pf4a p.9: all n-node forests ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc4a-ps-gz)) |
| ← solved by | [Algorithm 7.2.1.6N (Near-perfect nested parentheses)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/algorithm-7-2-1-6n/) | (observed) | pf4a p.6 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc4a-ps-gz)) |
| ← solved by | [Algorithm 7.2.1.6P (Nested parentheses in lexicographic order)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/algorithm-7-2-1-6p/) | (observed) | pf4a p.3 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc4a-ps-gz)) |
| ← solved by | [Algorithm 7.2.1.6U (Unrank a string of nested parentheses)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/algorithm-7-2-1-6u/) | (observed) | pf4a p.12 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc4a-ps-gz)) |
| ← solved by | [Algorithm 7.2.1.6Z (Index codes of nested parentheses, answer 2)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/algorithm-7-2-1-6z/) | (observed) | pf4a answer 2 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc4a-ps-gz)) |
| ← counted by | [Ballot numbers C_pq (Catalan triangle)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/ballot-number/) | (observed) | pf4a p.11: C_pq = \|A_pq\|, the strings of (5) ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc4a-ps-gz)) |
| ← required by | [Christmas tree pattern](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/christmas-tree-pattern/) | (observed) | pf4a p.19 eqs. (37)-(39) ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc4a-ps-gz)) |
| ← required by | [Natural correspondence between forests and binary trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/forest-binary-tree-correspondence/) | (observed) | pf4a pp.0-2: (1) -> (2) -> (4) ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc4a-ps-gz)) |
| ← required by | [Stanley lattice of forests](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/stanley-lattice/) | (observed) | pf4a eq. (10)-(11): depth codes c ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc4a-ps-gz)) |
| ← required by | [Worm walk (depth sequence) of a forest](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/worm-walk/) | (observed) | pf4a p.13 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc4a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f4.textxt:9`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/errata/#err4f4-textxt-9) | [v4f4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4f4/) | p. 5, line 4 | algorithm | Adds a parenthetical note that a_0 serves as a sentinel in step P4 (draft page 2 sets a_0 in step P1). | (observed) |
| [`err4f5.textxt:171`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/errata/#err4f5-textxt-171) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4f5/) | p. 304, replacement for first paragraph of answer 303 | answer | Replaces the first paragraph of answer 303: a bijection from nested parentheses to parallominoes via boundary steps. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf4a-facets-confirm: second reading of the pf4a (7.2.1.6) facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/research/crosswalk/pf4a-facets-confirm/) | `research/crosswalk/pf4a-facets-confirm/` | 3 observation, 1 obstruction | 1 |
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [pf4a-trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/research/inventory/pf4a-trees/) | `research/inventory/pf4a-trees/` | 9 observation, 4 next, 2 gap | 6 |
| [printed-v4f4-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/research/inventory/printed-v4f4-concept-locators/) | `research/inventory/printed-v4f4-concept-locators/` | 3  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/msc2020/) | [`05A15`](https://zbmath.org/classification/?q=cc%3A05A15) Exact enumeration problems, generating functions | related | (observed) | code and label 'Exact enumeration problems, generating functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: code and label re-read in the pinned file (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) Combinatorics in computer science | broader external class | (observed) | code and label 'Combinatorics in computer science' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: code and label re-read in the pinned file (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/acm-ccs-2012/) | `10002950.10003624.10003625.10003632` | related | (observed) | concept 'Mathematics of computing → Discrete mathematics → Combinatorics → Enumeration' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: concept id and prefLabel path re-read in the pinned file (ACM CCS 2012 SKOS sha256 49f791172553…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/oeis/) | [`A000108`](https://oeis.org/A000108) | related | (observed) | entry name 'Catalan numbers: C(n) = binomial(2n,n)/(n+1) = (2n)!/(n!(n+1)!).' read at oeis.org (JSON, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: entry and name re-read in the pinned file (oeis.org entry JSON, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/wikidata/) | [`Q1268618`](https://www.wikidata.org/wiki/Q1268618) | close match | (observed) | Wikidata item for the English Wikipedia article 'Dyck language' (Wikidata Query Service, [`research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json)); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item 'Dyck language' (formal language consisting of balanced strings of brackets), enwiki sitelink Dyck language, not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/wikipedia/) | `en:Dyck language` | close match | (observed) | article title confirmed as a sitelink of Q1268618 in [`research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page 'Dyck language' is an article, not a redirect, with wikibase_item=Q1268618 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
