# Catalan numbers C_n

> C_n = binom(2n,n)/(n+1), the number of n-node forests, n-node binary trees and nested strings of n parenthesis pairs; 7.2.1.6 recalls its generating function and asymptotics and uses them to analyse every generator in the section.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/catalan-number/

Concept `catalan-number`, type sequence.

# Catalan numbers C_n

C_n = binom(2n,n)/(n+1), the number of n-node forests, n-node binary trees and nested strings of n parenthesis pairs; 7.2.1.6 recalls its generating function and asymptotics and uses them to analyse every generator in the section.

- **Record**: `catalan-number` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/catalan-number.toml))
- **Type**: sequence
- **Aliases**: C_n, Catalan sequence

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### How it works

- **construction** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf4a/7.2.1.6/), p. 16 (draft pagination); observed): Three bijective proofs (exercises 60-62) map 2n-bit strings n+1-to-1, 2n+1-letter strings 2n+1-to-1, and bit strings with n-1 ones n-to-1 onto nested strings, so C_n = binom(2n,n)/(n+1) = binom(2n+1,n)/(2n+1) = binom(2n,n-1)/n (n = 4: 14 = 70/5 = 126/9 = 56/4).
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc4a-ps-gz) p.16

### Results

- **theorem** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf4a/) [§7.2.1.6, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf4a/7.2.1.6/exercises/), p. 36 (draft pagination); observed): Exercise 40: the ballot number C_pq is odd iff p & (q+1) = 0 (no common 1-bits), so C_n is odd iff n+1 is a power of 2.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc4a-ps-gz) p.36; exercise 40 p.36; answer 40
- **formula** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf4a/7.2.1.6/), p. 10 (draft pagination); observed): C_n = binom(2n,n)/(n+1) = binom(2n,n) - binom(2n,n-1); values 1, 1, 2, 5, 14, 42, 132, 429, 1430, 4862, 16796, 58786, 208012, 742900 for n = 0..13 (proved earlier as Eq. 2.3.4.4-(14)).
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc4a-ps-gz) p.10; eq. (15)
- **formula** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf4a/7.2.1.6/), p. 10 (draft pagination); observed): C_n = 4^n/(sqrt(pi) n^{3/2}) (1 - 9/(8n) + 145/(128n^2) - 1155/(1024n^3) + 36939/(32768n^4) + O(n^-5)); hence C_{n-k}/C_n = 4^-k (1 + 3k/(2n) + O(k^2/n^2)) for |k| \<= n/2, and C_{n-1}/C_n = (n+1)/(4n-2) exactly.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc4a-ps-gz) p.10; eqs. (16)-(17); R: remainder times n^5 stays near -1.13 for n = 50, 100, 1000
- **formula** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf4a/7.2.1.6/), p. 10 (draft pagination); observed): C(z) = sum C_n z^n = (1 - sqrt(1-4z))/(2z), and \[z^n\] C(z)^r = r/(n+r) binom(2n+r-1,n) = binom(2n+r-1,n) - binom(2n+r-1,n-1).
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc4a-ps-gz) p.10; eqs. (18)-(19)
- **formula** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf4a/7.2.1.6/), p. 10 (draft pagination); observed): C_{n-1} + C_{n-2} + ... + C_1 = (C_n/3)(1 + 2/n + O(n^-2)); this partial-sum ratio is what makes the inner loops of Algorithms P and B constant on average.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc4a-ps-gz) p.10; eq. (20); R

### History

- **history** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf4a/7.2.1.6/), p. 10 (draft pagination); observed): Named after Eugene Catalan's papers in Journal de math. 3 (1838) and 4 (1839).
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc4a-ps-gz) p.10

## Where it is treated

| How | Section |
|---|---|
| defined | pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf4a/7.2.1.6/) |
| defined | v4f4 [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/v4f4/7.2.1.6/) |
| defined | v4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/v4a/7.2.1.6/) |
| occurs | pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf4b/7.2.1.7/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → specialises | [Ballot numbers C_pq (Catalan triangle)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/ballot-number/) | (observed) | pf4a p.11: C_n = C_nn on the diagonal of (22) ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc4a-ps-gz)) |
| ← analysed by | [Algorithm 7.2.1.6B (Binary trees)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/algorithm-7-2-1-6b/) | (observed) | pf4a answer 44 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc4a-ps-gz)) |
| ← analysed by | [Algorithm 7.2.1.6P (Nested parentheses in lexicographic order)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/algorithm-7-2-1-6p/) | (observed) | pf4a p.10 eq. (20) ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc4a-ps-gz)) |
| ← counted by | [Decorated binary trees (Remy's construction)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/decorated-binary-tree/) | (observed) | pf4a p.16 eq. (32) ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc4a-ps-gz)) |
| ← exemplified by | [Genji-ko diagrams (set partitions of five)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/genji-ko/) | (observed) | pf4b:7.2.1.7 p.23: the 42 noncrossing diagrams ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc4b-ps-gz)) |
| ← counted by | [Strings of nested parentheses and their encodings](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/nested-parentheses/) | (observed) | pf4a p.10 eq. (15): Algorithms P, B, N, L each output C_n objects ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc4a-ps-gz)) |
| ← counted by | [Oriented forests and trees (unordered rooted)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/oriented-forest/) | (observed) | pf4a p.21: ordered forests counted by C_n map onto oriented forests ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc4a-ps-gz)) |
| ← required by | [Uniformly random binary trees and forests: shape](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/random-binary-tree/) | (observed) | pf4a pp.12-15 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc4a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all1-pre.ps.gz:117`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/errata/#all1-pre-ps-gz-117) | [v1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/v1/) | p. 407, lines 12--17 | history | The paragraph on the many occurrences of Catalan numbers now cites Stanley's book Catalan Numbers (2015, 214 interpretations) with Igor Pak's historical appendix. | (observed) |
| [`all1-prepre.ps.gz:344`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/errata/#all1-prepre-ps-gz-344) | [v1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/v1/) | p. 407, lines 2--4 | history | The history of the counting problem is reattributed: L. Euler stated the results in a letter to C. Goldbach of 4 September 1751, with a citation of the von Segner and Euler papers in Novi Commentarii Petropolitanae 7 (1758-1759). | (observed) |
| [`all4a-pre.ps.gz:438`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/errata/#all4a-pre-ps-gz-438) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/v4a/) | p. 790, new paragraph appended to answer 36 | history | Answer 36 adds that the Fuss-Catalan numbers were first studied by N. Fuss (1791). | (observed) |
| [`err1-2e.ps.gz:246`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/errata/#err1-2e-ps-gz-246) | v1e2 | p. 406, line 6 | history | An-T'u Ming's encounter with Catalan numbers before 1750 is noted. | (provisional) |
| [`err4f4.textxt:11`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/errata/#err4f4-textxt-11) | [v4f4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/v4f4/) | p. 12, line 8 | bibliography | Corrects the end page of Catalan's 1838 Journal de math. article (draft page 9 gives 508-515). | (observed) |
| [`err4f7.textxt:337`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/errata/#err4f7-textxt-337) | [v4f7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/v4f7/) | p. 287, 288, and 289, more for that new section | answer | Adds a supplementary answer for exercise 306 (pages 287-289): generating-function analysis based on Catalan numbers. | (provisional) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf4a-facets-confirm: second reading of the pf4a (7.2.1.6) facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/research/crosswalk/pf4a-facets-confirm/) | `research/crosswalk/pf4a-facets-confirm/` | 3 observation, 1 obstruction | 1 |
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [pf4a-trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/research/inventory/pf4a-trees/) | `research/inventory/pf4a-trees/` | 9 observation, 4 next, 2 gap | 6 |
| [printed-v4f4-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/research/inventory/printed-v4f4-concept-locators/) | `research/inventory/printed-v4f4-concept-locators/` | 3  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/classifications/msc2020/) | [`05A15`](https://zbmath.org/classification/?q=cc%3A05A15) Exact enumeration problems, generating functions | broader external class | (observed) | code and label 'Exact enumeration problems, generating functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: code and label re-read in the pinned file (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/classifications/msc2020/) | [`11B83`](https://zbmath.org/classification/?q=cc%3A11B83) Special sequences and polynomials | broader external class | (observed) | code and label 'Special sequences and polynomials' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: code and label re-read in the pinned file (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/classifications/msc2020/) | [`05A16`](https://zbmath.org/classification/?q=cc%3A05A16) Asymptotic enumeration | related | (observed) | code and label 'Asymptotic enumeration' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: code and label re-read in the pinned file (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/classifications/acm-ccs-2012/) | `10002950.10003624.10003625.10003632` | broader external class | (observed) | concept 'Mathematics of computing → Discrete mathematics → Combinatorics → Enumeration' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: concept id and prefLabel path re-read in the pinned file (ACM CCS 2012 SKOS sha256 49f791172553…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/classifications/oeis/) | [`A000108`](https://oeis.org/A000108) | exact match | (observed) | entry name 'Catalan numbers: C(n) = binomial(2n,n)/(n+1) = (2n)!/(n!(n+1)!).' read at oeis.org (JSON, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: entry and name re-read in the pinned file (oeis.org entry JSON, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/classifications/wikidata/) | [`Q270513`](https://www.wikidata.org/wiki/Q270513) | exact match | (observed) | Wikidata item for the English Wikipedia article 'Catalan number' (Wikidata Query Service, [`research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json)); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item 'Catalan number' (recursive integer sequence), enwiki sitelink Catalan number, not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/classifications/wikipedia/) | `en:Catalan number` | exact match | (observed) | article title confirmed as a sitelink of Q270513 in [`research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page 'Catalan number' is an article, not a redirect, with wikibase_item=Q270513 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
