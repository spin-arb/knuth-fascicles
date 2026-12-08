# Fredman-Willard constant-step binary logarithm

> A 29-step broadword computation of floor(lg x) for any width n = g^2, constant in n but impractical because five steps are multiplications.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/concepts/fredman-willard-msb/

Concept `fredman-willard-msb`, type algorithm.

# Fredman-Willard constant-step binary logarithm

A 29-step broadword computation of floor(lg x) for any width n = g^2, constant in n but impractical because five steps are multiplications.

- **Record**: `fredman-willard-msb` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/fredman-willard-msb.toml))
- **Type**: algorithm
- **Aliases**: fusion-tree MSB, eq. 7.1.3-(95)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### How it works

- **method** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf1a/) [§7.1.3, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf1a/7.1.3/exercises/), p. 88 (draft pagination); observed): What the 29 steps of (95) hold (answer 106): t1 flags the nonzero g-bit fields of x; y holds the g field flags packed into one g-bit number, copied into every field; t2 compares that number with the field constants of b (2^(g-1), ..., 2, 1), so its flags give lambda of the flag word; m isolates the leading nonzero field; z holds g copies of that field; t3 tests z the same way; the last multiplication by l sums the shifted flag words g-bit-wise, i.e. a sideways addition giving g\*lambda(field index) + lambda(field).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc1a-ps-gz) p.88 answer 106; formula (95) p.22; executed in [`research/inventory/broadword-operative-readback/data/readback-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/broadword-operative-readback/data/readback-run.txt)

### Results

- **theorem** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf1a/7.1.3/), p. 22 (draft pagination); observed): Statement (pf1a p.22, eq. (95)): O(1) broadword steps compute lambda x for any nonzero n-bit x, however large n, when n = g^2 with g a power of 2 (M. L. Fredman and D. E. Willard). The 29-step scheme treats the word as g fields of g bits: a field-wise nonzero test in the style of (91) (with l = (2^n - 1)/(2^g - 1) and h = 2^(g-1) l), multiplications by constants to gather the field flags into one field and to broadcast, a second field test to locate the leading nonzero field, extraction of that field, and a final combination of the two partial logarithms (exercise 106).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc1a-ps-gz) p.22

### Cost and measurements

- **data** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf1a/7.1.3/), p. 22 (draft pagination); provisional): Executed literally as printed: correct for every nonzero x when g = 4 (n = 16, all 65535 values) and on edge plus random words for g = 8 (n = 64) and g = 16 (n = 256). Answer 106's left-shift-free variant (t2 + t2 in place of t2 \<\< 1, final line replaced by a multiplication of t3 XOR (t3 \>\> g), masked with m) returned 2^(lambda x) on the same inputs.
  Evidence: derived by fascicle-inventory--broadword-operative-readback; checked in [`research/inventory/broadword-operative-readback/data/readback-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/broadword-operative-readback/data/readback-run.txt); second reading 2026-12-08 (reproduce-and-verify--pf1a-broadword-second-reader, independent code from the printed text; fasc1a.ps.gz fetched afresh, sha256 9c86bfde... checked): agrees: (95) as printed (p.22 render) correct for all 65535 x at g = 4 and edge plus random words at g = 8, 16; answer 106's variant (p.88 render) gives w & m = 2^(lambda x) on the same ranges ([`research/verify/pf1a-broadword-second-reader/tools/check_a.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf1a-broadword-second-reader/tools/check_a.py), [`research/verify/pf1a-broadword-second-reader/data/check_a-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf1a-broadword-second-reader/data/check_a-output.txt))

### Limitations

- **limitation** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf1a/7.1.3/), p. 22 (draft pagination); observed): Caveat stated in the text: impractical, since five of the 29 steps are multiplications, and multiplication by a constant needs Omega(log n) bitwise steps (Corollary M).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc1a-ps-gz) p.22

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf1a/7.1.3/) |
| defined | v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/v4f1/7.1.3/) |
| defined | v4a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/v4a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Binary logarithm lambda x = floor(lg x)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/concepts/binary-logarithm-function/) | (observed) | pf1a p.22 eq. (95) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc1a-ps-gz)) |
| → implements | [Broadword computing](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/concepts/broadword-computing/) | (observed) | pf1a p.22 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-1-boolean](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/research/crosswalk/wikidata-oeis-7-1-boolean/) | `research/crosswalk/wikidata-oeis-7-1-boolean/` | 4 observation | 10 |
| [wikidata-oeis-7-1-boolean-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/) | `research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/` | 6 observation, 1 obstruction | 4 |
| [broadword-operative-readback](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/research/inventory/broadword-operative-readback/) | `research/inventory/broadword-operative-readback/` | 3 observation, 2 operation, 1 obstruction | 1 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |
| [pf1a-broadword-second-reader](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/research/verify/pf1a-broadword-second-reader/) | `research/verify/pf1a-broadword-second-reader/` | 4 observation | 3 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/classifications/msc2020/) | [`68Q25`](https://zbmath.org/classification/?q=cc%3A68Q25) Analysis of algorithms and problem complexity | related | (observed) | code and label 'Analysis of algorithms and problem complexity' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.22: Fredman and Willard's constant-step broadword computation of floor(lg x), with its step count analysed; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'Analysis of algorithms and problem complexity' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/classifications/msc2020/) | [`68W01`](https://zbmath.org/classification/?q=cc%3A68W01) General topics in the theory of algorithms | broader external class | (observed) | code and label 'General topics in the theory of algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.22: Fredman and Willard's constant-step broadword computation of floor(lg x), with its step count analysed; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'General topics in the theory of algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/classifications/wikidata/) | [`Q5510283`](https://www.wikidata.org/wiki/Q5510283) | related | (observed) | Wikidata item 'fusion tree' (type of tree data structure that implements an associative array on w-bit integers), enwiki sitelink en:Fusion_tree, fetched from Special:EntityData rev 2562948526 2026-12-08T05:24:30Z ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); match strength is a classification judgement: the record's alias names the fusion-tree MSB computation; the item is the data structure; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): item Q5510283 label 'fusion tree' re-read in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf1a p.22 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/classifications/wikipedia/) | [`en:Fusion_tree`](https://en.wikipedia.org/wiki/Fusion_tree) | related | (observed) | enwiki sitelink of Wikidata Q5510283 ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); same match as the item: the record's alias names the fusion-tree MSB computation; the item is the data structure; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): title en:Fusion_tree re-read as the enwiki sitelink of the paired item in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf1a p.22 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
