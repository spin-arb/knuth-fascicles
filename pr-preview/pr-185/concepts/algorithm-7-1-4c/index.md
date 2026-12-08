# Algorithm C (Count solutions)

> Counts the solutions of f(x) = 1 from its BDD in sequential form, bottom-up: ck, the number of 1s in node k's bead, is the sum of its children's counts scaled by powers of 2 for skipped variables.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/algorithm-7-1-4c/

Concept `algorithm-7-1-4c`, type algorithm.

# Algorithm C (Count solutions)

Counts the solutions of f(x) = 1 from its BDD in sequential form, bottom-up: ck, the number of 1s in node k's bead, is the sum of its children's counts scaled by powers of 2 for skipped variables.

- **Record**: `algorithm-7-1-4c` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-1-4c.toml))
- **Type**: algorithm
- **Aliases**: BDD model counting, #SAT on a BDD

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf1b/7.1.4/), p. 5 (draft pagination); observed): Input: the BDD of f as instructions I(s-1)..I0. Output: |f|, the number of x with f(x) = 1, and c0..c(s-1), ck the number of 1s in the bead of Ik.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc1b-ps-gz) p.5

### How it works

- **method** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf1b/7.1.4/), p. 6 (draft pagination); observed): Uniform random solution: with the counts, choose LO or HI at each node with probability proportional to the counts below, and set every variable skipped by an arc independently to a random bit; one pass of at most n steps per sample (C100: 100 steps per random kernel).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc1b-ps-gz) p.6
- **method** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf1b/7.1.4/), p. 9 (draft pagination); observed): Extensions: weight generating function by number of 1s (exercise 25; P3xP3 connected spanning subgraphs G(z) = 192z^8 + 164z^9 + 62z^10 + 12z^11 + z^12, eq. (19)); reliability polynomial (exercise 26).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc1b-ps-gz) p.9; recomputed by [`research/inventory/pf1b-bdd/tools/verify_numbers.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1b-bdd/tools/verify_numbers.py) (line 'G(z) coefficients z^8..z^12')
- **invariant** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf1b/7.1.4/), p. 5 (draft pagination); observed): 0 \<= ck \< 2^(n+1-vk) for 2 \<= k \< s, and the bound is best possible (eq. (11)).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc1b-ps-gz) p.5

### Results

- **formula** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf1b/7.1.4/), p. 5 (draft pagination); observed): c0 = 0, c1 = 1; ck = 2^(v_lk - vk - 1) c_lk + 2^(v_hk - vk - 1) c_hk for 2 \<= k \< s; answer 2^(v(s-1) - 1) c(s-1). On (8) it gives c2..c8 = 1,1,2,2,4,4,8 and 8 solutions.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc1b-ps-gz) p.5

### Cost and measurements

- **cost** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf1b/7.1.4/), p. 4 (draft pagination); observed): B(f) additions of n-bit numbers, O(n B(f)); multiprecision may be needed, or run modulo several single-precision primes and combine by the Chinese remainder algorithm (Eq. 4.3.2-(24)); floating point usually suffices (p.5).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc1b-ps-gz) p.4

### Examples

- **example** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf1b/7.1.4/), p. 6 (draft pagination); observed): Decorating the C6 BDDs (13) bottom-up gives 18 independent sets and 5 kernels. The draft calls ck the number of paths from node k to TRUE; Knuth's errata for the printed Fascicle 1 correct this to the number of ways to reach TRUE from node k by choosing values for xl..xn, where l is the node's label (skipped variables count twice).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc1b-ps-gz) p.6; recomputed by [`research/inventory/pf1b-bdd/tools/verify_numbers.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1b-bdd/tools/verify_numbers.py) (line 'independent sets of C6'); sources/knuth/errata/err4f1.textxt line 375 (page 4f1.76)

## Where it is treated

| How | Section |
|---|---|
| defined | pf1b [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf1b/7.1.4/) |
| defined | `v4f1:7.1.4:alg-C` (no unit record yet) |
| defined | `v4a:7.1.4:alg-C` (no unit record yet) |
| defines (unit record) | v4a [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4a/7.1.4/) |
| defines (unit record) | v4f1 [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4f1/7.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Binary decision diagram (BDD)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/binary-decision-diagram/) | (observed) | pf1b p.5 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc1b-ps-gz)) |
| → specialises | [Bottom-up BDD evaluation over a distributive algebra (fully elaborated truth table)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/bdd-semiring-evaluation/) | (observed) | pf1b p.11 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc1b-ps-gz)) |
| ← generalised by | [Bottom-up BDD evaluation over a distributive algebra (fully elaborated truth table)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/bdd-semiring-evaluation/) | (observed) | pf1b p.11 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc1b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f1.textxt:90`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/errata/#err4f1-textxt-90) | [v4f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4f1/) | p. 188, line 1 of answer 11 | math | Replaces 'all paths' by the number of settings of the remaining variables that lead to the sink. | (observed) |
| [`err4f1.textxt:33`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/errata/#err4f1-textxt-33) | [v4f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4f1/) | p. 76, line 10 after {\eq(12)} | math | Redefines the count c_k used by the solution-counting algorithm: not a number of paths but the number of ways to assign the remaining variables leading from node k to the true sink. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [wikidata-oeis-7-1-boolean](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/research/crosswalk/wikidata-oeis-7-1-boolean/) | `research/crosswalk/wikidata-oeis-7-1-boolean/` | 4 observation | 10 |
| [wikidata-oeis-7-1-boolean-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/) | `research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/` | 6 observation, 1 obstruction | 4 |
| [pf1b-bdd](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/research/inventory/pf1b-bdd/) | `research/inventory/pf1b-bdd/` | 9 observation, 4 next, 1 obstruction | 5 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/msc2020/) | [`05A15`](https://zbmath.org/classification/?q=cc%3A05A15) Exact enumeration problems, generating functions | related | (observed) | code and label 'Exact enumeration problems, generating functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07 ([`research/crosswalk/pf1b-msc-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1b-msc-second-reader)): code and label re-read in MSC_2020.csv (sha256 f7c889354c20…); class scope, parent headings and cross-references checked against the record's located content; placement agreed |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) Combinatorics in computer science | related | (observed) | code and label 'Combinatorics in computer science' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07 ([`research/crosswalk/pf1b-msc-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1b-msc-second-reader)): code and label re-read in MSC_2020.csv (sha256 f7c889354c20…); class scope, parent headings and cross-references checked against the record's located content; placement agreed |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/acm-ccs-2012/) | `10002950.10003624.10003625.10003632` | related | (observed) | concept 'Mathematics of computing → Discrete mathematics → Combinatorics → Enumeration' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): concept and path 'Mathematics of computing → Discrete mathematics → Combinatorics → Enumeration' re-read in the pinned acm_ccs2012-1626988337597.xml (sha256 49f791172553…, digest checked); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/wikidata/) | [`Q7490283`](https://www.wikidata.org/wiki/Q7490283) | related | (observed) | Wikidata item 'Sharp-SAT' (Problem in computer science), enwiki sitelink en:♯SAT, fetched from Special:EntityData rev 2517644585 2026-12-08T05:24:30Z ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); match strength is a classification judgement: counts the solutions of f(x) = 1 from a BDD, the #SAT problem for a BDD-represented function; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): item Q7490283 label 'Sharp-SAT' re-read in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf1b p.5 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/wikipedia/) | [`en:♯SAT`](https://en.wikipedia.org/wiki/♯SAT) | related | (observed) | enwiki sitelink of Wikidata Q7490283 ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); same match as the item: counts the solutions of f(x) = 1 from a BDD, the #SAT problem for a BDD-represented function; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): title en:♯SAT re-read as the enwiki sitelink of the paired item in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf1b p.5 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
