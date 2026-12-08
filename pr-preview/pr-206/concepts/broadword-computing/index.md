# Broadword computing

> Ramshaw's term for computing with n-bit words when n is a parameter, as distinct from width-independent 2-adic methods; the setting of the section's constant- and log-log-step algorithms and its lower bounds.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/broadword-computing/

Concept `broadword-computing`, type technique.

# Broadword computing

Ramshaw's term for computing with n-bit words when n is a parameter, as distinct from width-independent 2-adic methods; the setting of the section's constant- and log-log-step algorithms and its lower bounds.

- **Record**: `broadword-computing` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/broadword-computing.toml))
- **Type**: technique
- **Aliases**: broadword, wide-word computing

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf1a/7.1.3/), p. 21 (draft pagination); observed): The art of working with n-bit words when the width n is a parameter that is not tiny (pf1a p.21; term 'broadword' suggested by Lyle Ramshaw; motivation from Berlekamp's remark that only O(log N) of N flip-flops change at a time). Contrast: 2-adic methods are width-independent (x & -x), broadword ones exploit the width, e.g. O(d) steps for sideways addition or bit permutation of 2^d bits.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc1a-ps-gz) p.21

### How it works

- **method** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf1a/7.1.3/), p. 2 (draft pagination); observed): Some results are asymptotic curiosities (Fredman-Willard lambda in O(1) steps with multiplications, eq. (95); Paterson-Knuth 01^r detection, eq. (98)); others practical at n = 64. Formal models: n-bit broadword chains and the basic RAM, with matching lower bounds (Lemma B; Theorems R, P, R', P'). An mn-bit broadword chain can do m simultaneous evaluations of any function computable by an n-bit chain (exercise 114).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc1a-ps-gz) p.2, p.22, p.23

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf1a/7.1.3/) |
| defined | v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f1/7.1.3/) |
| defined | v4a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → generalises | [SWAR: SIMD within a register](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/swar/) | (provisional) | judgement: SWAR is the byte-field case of broadword thinking (pp.19-21); second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader), p.20, p.21: kept provisional: p.21 introduces 'broadword' for n-bit computation on wide words and p.20 names SWAR; neither page states one as a generalisation of the other |
| ← implemented by | [Algorithm 7.1.3B (Binary logarithm, Brodal)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/algorithm-7-1-3b/) | (observed) | pf1a p.22 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc1a-ps-gz)) |
| ← implemented by | [Fredman-Willard constant-step binary logarithm](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/fredman-willard-msb/) | (observed) | pf1a p.22 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc1a-ps-gz)) |
| ← implemented by | [Detecting all occurrences of 0 1^r (Paterson-Knuth)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/pattern-01r-detection/) | (observed) | pf1a p.22-23 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all4a-pre.ps.gz:104`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/errata/#all4a-pre-ps-gz-104) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4a/) | p. 134, line 20 | wording | The opening of Section 7.1.3 calls the technique a mature trick. | (observed) |
| [`all4a-pre.ps.gz:107`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/errata/#all4a-pre-ps-gz-107) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4a/) | p. 153, replacement for lines 7{11 | new-text | Lines 7-11 of page 153 are replaced by a new 6-step broadword formula (93) comparing bytes even when c exceeds 128, credited to Norbert Juffa in 2013. | (observed) |
| [`all4a-pre.ps.gz:115`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/errata/#all4a-pre-ps-gz-115) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4a/) | p. 194, line 3 of exercise 127 | typo | Misspelling boardword corrected to broadword in exercise 127. | (observed) |
| [`err4f1.textxt:89`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/errata/#err4f1-textxt-89) | [v4f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f1/) | p. 186, new answer {(which will actually be on page 244)} | answer | Adds the answer to new exercise 218 (it is printed on page 244 for now): a table-driven algorithm computing a*x^y mod 2^d and a note on the inverse of an odd number mod 2^d. | (observed) |
| [`err4f1.textxt:31`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/errata/#err4f1-textxt-31) | [v4f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f1/) | p. 70, new exercise | new-exercise | Adds exercise 218 (credit H. P. Selasky, 2009): compute a*x^y mod 2^d for odd x with O(d) bitwise operations and additions and a single multiplication by y. Page 70 is shared with the opening of 7.1.4; the exercise belongs to 7.1.3 because its answer is 7.1.3's. | (provisional) |
| [`err4f1.textxt:14`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/errata/#err4f1-textxt-14) | [v4f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f1/) | p. 22, just above {\eq(97)} | wording | Narrows the stated use of the technique before (97) from storage allocation in general to finding r contiguous free blocks. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/msc2020/) | [`68W01`](https://zbmath.org/classification/?q=cc%3A68W01) General topics in the theory of algorithms | broader external class | (observed) | code and label 'General topics in the theory of algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.21: 'Broadword computing': Ramshaw's term for n-bit computation on wide words, and the methods that are 2-adic; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'General topics in the theory of algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/msc2020/) | [`68Q25`](https://zbmath.org/classification/?q=cc%3A68Q25) Analysis of algorithms and problem complexity | related | (observed) | code and label 'Analysis of algorithms and problem complexity' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.21: 'Broadword computing': Ramshaw's term for n-bit computation on wide words, and the methods that are 2-adic; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'Analysis of algorithms and problem complexity' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
