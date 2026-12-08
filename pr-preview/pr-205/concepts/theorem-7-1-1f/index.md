# Theorem F (median labels are retracts by comparator-inverter networks)

> For every set X of t-bit median labels there is a network of comparators and inverters on t lines that maps every t-bit input into X and fixes each element of X; it is built by enforcing the order relations between columns in a fixed topological sequence.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/theorem-7-1-1f/

Concept `theorem-7-1-1f`, type theorem.

# Theorem F (median labels are retracts by comparator-inverter networks)

For every set X of t-bit median labels there is a network of comparators and inverters on t lines that maps every t-bit input into X and fixes each element of X; it is built by enforcing the order relations between columns in a fixed topological sequence.

- **Record**: `theorem-7-1-1f` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/theorem-7-1-1f.toml))
- **Type**: theorem
- **Aliases**: CI-net, comparator-inverter network, Feder's retraction

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf0b/7.1.1/), p. 26 (draft pagination); observed): A comparator sends (x, y) to (x AND y, x OR y) on its upper and lower lines; an inverter complements one line. Every module changes exactly one output bit when one input bit changes, so a CI-net computes a homomorphism of the t-cube; the example network (69) maps 0010 to 0111 and acts on all 16 inputs as listed in (70).
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc0b-ps-gz) p.26-27

### How it works

- **construction** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf0b/7.1.1/), p. 27 (draft pagination); observed): For columns i \< j at least three of 00, 01, 10, 11 occur; a missing 00, 01, 10 or 11 gives the relation NOT j -\> i, j -\> i, i -\> j or i -\> NOT j (with contrapositives). The relations on the 2t literals are acyclic, so sort them topologically into u1..u2t with u(2t+1-j) = NOT uj (72); then for d = 2t-2 down to 1 and k = 1..t - ceil(d/2), if uk \<= u(k+d) relates columns i \< j, append to lines i, j a comparator, wrapped in inverters on each line whose literal is complemented (73). Exercise 89 shows each cluster keeps earlier relations and enforces a new one; by Theorem S the output lies in X.
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc0b-ps-gz) p.27-28

### Results

- **theorem** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf0b/7.1.1/), p. 27 (draft pagination); observed): Every set X of t-bit median labels is realised by a CI-net computing f with f(x) in X for all x and f(x) = x for x in X (Feder, Memoirs AMS 555 (1995), Lemma 3.37; Wiedemann, thesis 1986).
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc0b-ps-gz) p.27
- **theorem** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf0b/7.1.1/), p. 28 (draft pagination); observed): A retraction of G onto X is a homomorphism onto X fixing X (Hell 1974); Theorem F makes every set of t-dimensional median labels a retract of the t-cube.
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc0b-ps-gz) p.28

### Examples

- **example** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf0b/7.1.1/), p. 27 (draft pagination); observed): Table 2's labels give the relations (71) (none between columns 3 and 5) and the sort (72); the first clusters enforce 1 -\> 7, 1 -\> NOT 4, 1 -\> NOT 2 and 4 -\> 7, giving network (74).
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc0b-ps-gz) p.27-28
- **example** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf0b/7.1.1/), p. 28 (draft pagination); provisional): Readback: from Table 2's 12 labels the construction yields 36 literal relations (pairs as in (71)), accepts (72) as an antisymmetric topological sort, emits 18 comparator clusters beginning as printed, and the network maps all 128 inputs onto exactly the 12 labels, fixing each; (69) reproduces all 16 values of (70).
  Evidence: [`research/inventory/pf0b-boolean-basics/data/readback-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0b-boolean-basics/data/readback-output.txt) (tools/readback.py); second reading 2026-12-08: 36 relations equal (71), (72) checked, and all 18 constructed clusters equal (74) as read on p.28; 128 inputs onto the 12 labels, each fixed; (70) from (69) ([`research/verify/pf0b-readbacks-second-reader/data/theorem-f-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf0b-readbacks-second-reader/data/theorem-f-output.txt))

## Where it is treated

| How | Section |
|---|---|
| defined | pf0b [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf0b/7.1.1/) |
| defined | v4f0 [§7.1.1 Boolean basics (with the opening of Section 7.1)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f0/7.1.1/) |
| defined | `v4a:7.1.1:thm-F` (no unit record yet) |
| defines (unit record) | v4a [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4a/7.1.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Median graphs](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/median-graph/) | (observed) | pf0b p.27 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc0b-ps-gz)) |
| → requires | [Theorem S (Schaefer: 2CNF functions are median-closed)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/theorem-7-1-1s/) | (observed) | pf0b p.28 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc0b-ps-gz)) |
| ← specialised by | [Corollary F (comparators suffice for AND/OR-closed labels)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/corollary-7-1-1f/) | (observed) | pf0b p.28 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc0b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all4a-pre.ps.gz:72`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#all4a-pre-ps-gz-72) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4a/) | p. 73, line 3 of Theorem F | math | Theorem F names the bit vector: for all bit vectors x = x_1...x_t. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [pf0b-boolean-basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/inventory/pf0b-boolean-basics/) | `research/inventory/pf0b-boolean-basics/` | 6 observation, 4 next, 2 operation | 12 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [pf0b-readbacks-second-reader](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/verify/pf0b-readbacks-second-reader/) | `research/verify/pf0b-readbacks-second-reader/` | 4 observation | 5 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/msc2020/) | [`68Q06`](https://zbmath.org/classification/?q=cc%3A68Q06) Networks and circuits as models of computation; circuit complexity | related | (observed) | code and label 'Networks and circuits as models of computation; circuit complexity' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched again 2026-12-06 with the same digest); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): code and label 'Networks and circuits as models of computation; circuit complexity' re-read in the pinned MSC_2020.csv (sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/msc2020/) | [`05C60`](https://zbmath.org/classification/?q=cc%3A05C60) Isomorphism problems in graph theory (reconstruction conjecture, etc.) and homomorphisms (subgraph embedding, etc.) | related | (observed) | code and label 'Isomorphism problems in graph theory (reconstruction conjecture, etc.) and homomorphisms (subgraph embedding, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched again 2026-12-06 with the same digest); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): code and label 'Isomorphism problems in graph theory (reconstruction conjecture, etc.) and homomorphisms (subgraph embedding, etc.)' re-read in the pinned MSC_2020.csv (sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree with a note: retractions are graph homomorphisms, which the class covers; association only ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/msc2020/) | [`94C11`](https://zbmath.org/classification/?q=cc%3A94C11) Switching theory, applications of Boolean algebras to circuits and networks | related | (observed) | code and label 'Switching theory, applications of Boolean algebras to circuits and networks' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched again 2026-12-06 with the same digest); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): code and label 'Switching theory, applications of Boolean algebras to circuits and networks' re-read in the pinned MSC_2020.csv (sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
