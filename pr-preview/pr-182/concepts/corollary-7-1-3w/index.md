# Corollary 7.1.3W (shift-free broadword chains)

> An n-bit function has a shift-free broadword chain exactly when it respects congruence modulo every 2^p, p < n.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/concepts/corollary-7-1-3w/

Concept `corollary-7-1-3w`, type theorem.

# Corollary 7.1.3W (shift-free broadword chains)

An n-bit function has a shift-free broadword chain exactly when it respects congruence modulo every 2^p, p < n.

- **Record**: `corollary-7-1-3w` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/corollary-7-1-3w.toml))
- **Type**: theorem
- **Aliases**: Corollary W (7.1.3)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf1a/7.1.3/), p. 24 (draft pagination); observed): Statement (pf1a p.24): an n-bit function f can be computed by an n-bit broadword chain without shifts iff x = y (mod 2^p) implies f(x) = f(y) (mod 2^p) for 0 \<= p \< n, i.e. iff every output bit depends only on input bits at the same or lower positions.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc1a-ps-gz) p.24
- **proof** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf1a/7.1.3/), p. 24 (draft pagination); observed): Proof: without shifts every S_i = {0}, so Lemma A gives necessity; conversely the functions f_{py}(x) = 2^p \[x mod 2^(p+1) = y\] (0 \<= p \< n, 0 \<= y \< 2^(p+1)) have shift-free chains (eq. (102), exercise 119), and every admissible f is a sum of them (p.24-25). Warren (1977) generalised to functions of m variables.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc1a-ps-gz) p.24-25

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf1a/7.1.3/) |
| defined | `v4f1:7.1.3:cor-W` (no unit record yet) |
| defined | `v4a:7.1.3:cor-W` (no unit record yet) |
| defines (unit record) | v4a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/v4a/7.1.3/) |
| defines (unit record) | v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/v4f1/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Lemma 7.1.3A (bit dependence through shifts)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/concepts/lemma-7-1-3a/) | (observed) | pf1a p.24 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc1a-ps-gz)) |
| ← proved by | [Lemma 7.1.3A (bit dependence through shifts)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/concepts/lemma-7-1-3a/) | (observed) | pf1a p.24 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/classifications/msc2020/) | [`68Q17`](https://zbmath.org/classification/?q=cc%3A68Q17) Computational difficulty of problems (lower bounds, completeness, difficulty of approximation, etc.) | related | (observed) | code and label 'Computational difficulty of problems (lower bounds, completeness, difficulty of approximation, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.24: Corollary W: which n-bit functions have shift-free broadword chains, a characterization of computability by bitwise and additive steps; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'Computational difficulty of problems (lower bounds, completeness, difficulty of approximation, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/classifications/msc2020/) | [`06E30`](https://zbmath.org/classification/?q=cc%3A06E30) Boolean functions | related | (observed) | code and label 'Boolean functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.24: Corollary W: which n-bit functions have shift-free broadword chains, a characterization of computability by bitwise and additive steps; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'Boolean functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
