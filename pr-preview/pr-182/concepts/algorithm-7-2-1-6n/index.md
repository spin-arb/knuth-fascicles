# Algorithm 7.2.1.6N (Near-perfect nested parentheses)

> A near-perfect Gray code for nested parentheses: each step changes one index z_j of a left parenthesis by 1 or 2, i.e. swaps () <-> )( or ()) <-> ))( locally, controlled by goal bits g_j.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/concepts/algorithm-7-2-1-6n/

Concept `algorithm-7-2-1-6n`, type algorithm.

# Algorithm 7.2.1.6N (Near-perfect nested parentheses)

A near-perfect Gray code for nested parentheses: each step changes one index z_j of a left parenthesis by 1 or 2, i.e. swaps () <-> )( or ()) <-> ))( locally, controlled by goal bits g_j.

- **Record**: `algorithm-7-2-1-6n` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-1-6n.toml))
- **Type**: algorithm
- **Aliases**: Algorithm N (7.2.1.6)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf4a/7.2.1.6/), p. 6 (draft pagination); observed): Visits all n-combinations z1...zn of {1..2n} satisfying z_{k-1} \< z_k \< 2k, changing exactly one z_j by 1 or 2 per step.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc4a-ps-gz) p.6; R: n <= 8

### How it works

- **method** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf4a/7.2.1.6/), p. 6 (draft pagination); observed): Extend an (n-1)-solution by letting z_n run through its legal values in endo-order or reverse (down from 2n-2 then up to 2n-1, skipping values \<= z_{n-1}), as in 7.2.1.3-(45); the auxiliary goals g_j record the turning value, and toggling g_j's low bit reverses direction.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc4a-ps-gz) p.6
- **method** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf4a/7.2.1.6/), p. 6 (draft pagination); observed): Operative form (z_0 = 0 assumed as in (8)): start z_j = 2j-1, g_j = 2j-2. After each visit: j \<- n; while z_j = g_j do (g_j \<- g_j XOR 1, j \<- j-1). If g_j - z_j is even, z_j \<- z_j + 2. Otherwise t \<- z_j - 2; stop if t \< 0; if t \<= z_{j-1} then t \<- t + 2\[t \< z_{j-1}\] + 1; z_j \<- t.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc4a-ps-gz) p.6; steps N1-N5; readback R2

### Examples

- **example** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf4a/7.2.1.6/), p. 6 (draft pagination); observed): n = 4 order: 1357, 1356, 1346, 1345, 1347, 1247, 1245, 1246, 1236, 1234, 1235, 1237, 1257, 1256.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc4a-ps-gz) p.6

### Limitations

- **limitation** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf4a/7.2.1.6/), p. 6 (draft pagination); observed): Perfect schemes (every step changes some z_j by exactly 1) exist for even n \>= 4 (Ruskey-Proskurowski 1990) but are complex; none exists for odd n \>= 5 (exercise 48). For linked trees even perfect z-changes are not good enough, since swaps need not be simple link moves.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc4a-ps-gz) p.6; exercise 48 p.37

### History

- **history** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf4a/7.2.1.6/), p. 6 (draft pagination); observed): Related to D. Roelants van Baronaigien, J. Algorithms 35 (2000), and Xiang, Ushijima and Tang, Inf. Proc. Letters 76 (2000).
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc4a-ps-gz) p.6

## Where it is treated

| How | Section |
|---|---|
| defined | pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf4a/7.2.1.6/) |
| defined | `v4f4:7.2.1.6:alg-N` (no unit record yet) |
| defined | `v4a:7.2.1.6:alg-N` (no unit record yet) |
| defines (unit record) | v4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/v4a/7.2.1.6/) |
| defines (unit record) | v4f4 [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/v4f4/7.2.1.6/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Strings of nested parentheses and their encodings](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/concepts/nested-parentheses/) | (observed) | pf4a p.6 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc4a-ps-gz)) |
| → implements | [Near-perfect (and homogeneous, perfect) schemes for combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/concepts/near-perfect-combination-scheme/) | (observed) | pf4a p.6 (sense of Section 7.2.1.3) ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc4a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f4.textxt:47`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/errata/#err4f4-textxt-47) | [v4f4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/v4f4/) | p. 80, line 1 of answer 25 | cross-ref | Answer 25 says Algorithms N and L, not N and R (draft page 49). | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf4a-facets-confirm: second reading of the pf4a (7.2.1.6) facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/research/crosswalk/pf4a-facets-confirm/) | `research/crosswalk/pf4a-facets-confirm/` | 3 observation, 1 obstruction | 1 |
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [pf4a-trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/research/inventory/pf4a-trees/) | `research/inventory/pf4a-trees/` | 9 observation, 4 next, 2 gap | 6 |
| [printed-v4f4-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/research/inventory/printed-v4f4-concept-locators/) | `research/inventory/printed-v4f4-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) Combinatorics in computer science | broader external class | (observed) | code and label 'Combinatorics in computer science' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: code and label re-read in the pinned file (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/classifications/msc2020/) | [`94B25`](https://zbmath.org/classification/?q=cc%3A94B25) Combinatorial codes | related | (observed) | code and label 'Combinatorial codes' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: code and label re-read in the pinned file (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked) and the match judged agree-with-note ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/classifications/acm-ccs-2012/) | `10002950.10003624.10003625.10003628` | broader external class | (observed) | concept 'Mathematics of computing → Discrete mathematics → Combinatorics → Combinatorial algorithms' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: concept id and prefLabel path re-read in the pinned file (ACM CCS 2012 SKOS sha256 49f791172553…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/classifications/wikidata/) | [`Q332772`](https://www.wikidata.org/wiki/Q332772) | broader external class | (observed) | Wikidata item for the English Wikipedia article 'Gray code' (Wikidata Query Service, [`research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json)); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item 'Gray code' (ordering of binary strings such that subsequent strings differ only in one bit), enwiki sitelink Gray code, not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree with a note: item described as binary strings; the record's Gray code for parentheses is a combinatorial Gray code, which the article's generalisations cover, so broadMatch holds ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/classifications/wikipedia/) | `en:Gray code` | broader external class | (observed) | article title confirmed as a sitelink of Q332772 in [`research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page 'Gray code' is an article, not a redirect, with wikibase_item=Q332772 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json)); match judged agree with a note: the article covers combinatorial generalisations beyond binary strings; broadMatch holds ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
