# Lemma 7.1.3B (few output patterns when input windows are zero)

> If certain shifted windows of the input are zero, at most B_r bit patterns appear in a given window of a broadword chain's output; the principal lower-bound tool.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/concepts/lemma-7-1-3b/

Concept `lemma-7-1-3b`, type theorem.

# Lemma 7.1.3B (few output patterns when input windows are zero)

If certain shifted windows of the input are zero, at most B_r bit patterns appear in a given window of a broadword chain's output; the principal lower-bound tool.

- **Record**: `lemma-7-1-3b` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/lemma-7-1-3b.toml))
- **Type**: theorem
- **Aliases**: Lemma B (7.1.3)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### How it works

- **method** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf1a/7.1.3/), p. 25 (draft pagination); observed): The principal lower-bound tool of the section (Theorems R, P and corollaries; due to Brodnik, Miltersen and Munro 1997).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc1a-ps-gz) p.25

### Results

- **theorem** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf1a/7.1.3/), p. 25 (draft pagination); observed): Statement (pf1a p.25, eq. (103)): in an n-bit broadword chain let V_pqr = {x : x & floor(2^(p+s) - 2^(q+s)) = 0 for all s in S_r} and X_pqr = {x_r & floor(2^p - 2^q) : x0 in V_pqr}, with p \> q (integers, possibly negative). Then |X_pqr| \<= B_r: at most B_r different bit patterns can appear in positions q..p-1 of the output when the input windows shifted by the shift set are held at zero.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc1a-ps-gz) p.25
- **proof** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf1a/7.1.3/), p. 25 (draft pagination); observed): Proof by induction on r: for x_r = x_j + x_k, V_pqr is contained in V_pqj and V_pqk, at most B_j B_k patterns arise with no carry into position q and as many with a carry, total 2 B_j B_k = B_r; other operators in exercise 122.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc1a-ps-gz) p.25

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf1a/7.1.3/) |
| defined | `v4f1:7.1.3:lemma-B` (no unit record yet) |
| defined | `v4a:7.1.3:lemma-B` (no unit record yet) |
| defines (unit record) | v4a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/v4a/7.1.3/) |
| defines (unit record) | v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/v4f1/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [2-adic chains and n-bit broadword chains](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/concepts/broadword-chain/) | (observed) | pf1a p.25 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc1a-ps-gz)) |
| → proves | [Theorem 7.1.3R (ruler function needs Omega(log log n) steps)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/concepts/theorem-7-1-3r/) | (observed) | pf1a p.25 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc1a-ps-gz)) |
| → proves | [Theorem 7.1.3P (bit reversal needs Omega(log n) steps)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/concepts/theorem-7-1-3p/) | (observed) | pf1a p.25-26 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Theorem 7.1.3P (bit reversal needs Omega(log n) steps)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/concepts/theorem-7-1-3p/) | (observed) | pf1a p.25 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Theorem 7.1.3R (ruler function needs Omega(log log n) steps)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/concepts/theorem-7-1-3r/) | (observed) | pf1a p.25 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/classifications/msc2020/) | [`68Q17`](https://zbmath.org/classification/?q=cc%3A68Q17) Computational difficulty of problems (lower bounds, completeness, difficulty of approximation, etc.) | related | (observed) | code and label 'Computational difficulty of problems (lower bounds, completeness, difficulty of approximation, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.25: Lemma B: few output bit patterns when input windows are zero, the principal lower-bound tool; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'Computational difficulty of problems (lower bounds, completeness, difficulty of approximation, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/classifications/acm-ccs-2012/) | `10003752.10003809.10010055.10010058` | related | (observed) | concept 'Theory of computation → Design and analysis of algorithms → Streaming, sublinear and near linear time algorithms → Lower bounds and information complexity' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.25: Lemma B is a counting lower-bound tool; CCS files its only 'Lower bounds and information complexity' class under streaming and sublinear algorithms, so the match is association only; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: concept 'Theory of computation → Design and analysis of algorithms → Streaming, sublinear and near linear time algorithms → Lower bounds and information complexity' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement |
