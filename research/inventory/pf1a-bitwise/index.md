# pf1a-bitwise

> Investigation research/inventory/pf1a-bitwise/ of the knuth-fascicles inventory: 10 recorded findings, 9 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/research/inventory/pf1a-bitwise/

Investigation `research/inventory/pf1a-bitwise/`.

# pf1a-bitwise

- **Record**: [`research/inventory/pf1a-bitwise/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/inventory/pf1a-bitwise/)
- **Programme**: `fascicle-inventory`
- **Log**: [`research/inventory/pf1a-bitwise/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/LOG.md)
- **Data files**: 1

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Records that cite it

Concepts: [2-adic integers (as the domain of bitwise arithmetic)](https://spin-arb.github.io/knuth-fascicles/concepts/two-adic-integers/), [3x3 cellular automaton on a bitmap](https://spin-arb.github.io/knuth-fascicles/concepts/cellular-automaton-3x3/), [Algorithm 7.1.3V (Nearest common ancestors, Schieber-Vishkin)](https://spin-arb.github.io/knuth-fascicles/concepts/algorithm-7-1-3v/), [Basic RAM (abstract reduced-instruction-set computer)](https://spin-arb.github.io/knuth-fascicles/concepts/basic-ram/), [Big-endian and little-endian conventions](https://spin-arb.github.io/knuth-fascicles/concepts/endianness/), [Binary logarithm lambda x = floor(lg x)](https://spin-arb.github.io/knuth-fascicles/concepts/binary-logarithm-function/), [Bit reversal x^R](https://spin-arb.github.io/knuth-fascicles/concepts/bit-reversal/), [Bitwise Boolean operations on integers](https://spin-arb.github.io/knuth-fascicles/concepts/bitwise-boolean-operations/), [Cyclic redundancy check (CRC-16) by MXOR](https://spin-arb.github.io/knuth-fascicles/concepts/cyclic-redundancy-check/), [Filling contours from horizontal edge vectors](https://spin-arb.github.io/knuth-fascicles/concepts/edge-parity-filling/), [Guo-Hall thinning automaton](https://spin-arb.github.io/knuth-fascicles/concepts/guo-hall-thinning/), [Minimal excludant mex](https://spin-arb.github.io/knuth-fascicles/concepts/minimal-excludant/), [Moody-Hollis bitwise maximal-clique algorithm](https://spin-arb.github.io/knuth-fascicles/concepts/moody-hollis-maximal-cliques/), [Nearest common ancestor problem](https://spin-arb.github.io/knuth-fascicles/concepts/nearest-common-ancestor-problem/), [NegaFibonacci number system](https://spin-arb.github.io/knuth-fascicles/concepts/negafibonacci-number-system/), [Nim (game)](https://spin-arb.github.io/knuth-fascicles/concepts/nim/), [Nim multiplication (Conway's field)](https://spin-arb.github.io/knuth-fascicles/concepts/nim-multiplication/), [Nim sum (bitwise exclusive or)](https://spin-arb.github.io/knuth-fascicles/concepts/nim-sum/), [Packing and unpacking of fields ('fractional precision')](https://spin-arb.github.io/knuth-fascicles/concepts/packing-and-unpacking/), [Pentagrid (right-angled pentagon tiling of the hyperbolic plane)](https://spin-arb.github.io/knuth-fascicles/concepts/pentagrid/), [Perfect shuffle and the zipper function x zip y](https://spin-arb.github.io/knuth-fascicles/concepts/perfect-shuffle/), [Range minimum query problem](https://spin-arb.github.io/knuth-fascicles/concepts/range-minimum-query/), [Reachability problem in a digraph](https://spin-arb.github.io/knuth-fascicles/concepts/reachability-problem/), [Rightmost-bit operations (x & (x-1), x & -x and relatives)](https://spin-arb.github.io/knuth-fascicles/concepts/rightmost-bit-operations/), [Ruler function rho x](https://spin-arb.github.io/knuth-fascicles/concepts/ruler-function/), [Sideways addition nu x (population count)](https://spin-arb.github.io/knuth-fascicles/concepts/sideways-addition/), [Squine (quadratic Bezier spline)](https://spin-arb.github.io/knuth-fascicles/concepts/squine/), [Surroundedness tree of a bitmap's components](https://spin-arb.github.io/knuth-fascicles/concepts/surroundedness-tree/), [SWAR: SIMD within a register](https://spin-arb.github.io/knuth-fascicles/concepts/swar/), [Łukasiewicz three-valued logic (bitwise encoding)](https://spin-arb.github.io/knuth-fascicles/concepts/lukasiewicz-three-valued-logic/).

Sections: pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/works/pf1a/7.1.3/).

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/inventory/pf1a-bitwise/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | Pre-fascicle 1a (revision 6, 22 Dec 2008) prints Section 7.1.3 as pp.1-51 of main text with 22 run-in subsections, exercises 1-217 on pp.52-70 and answers on pp.71-108; printed page = PDF page - 5. | [`inventory/units/pf1a/7.1.3.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/pf1a/7.1.3.toml); [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) — Assumes: pages are the draft's own, not Volume 4A's |
| [2](#finding-2) | observation | Seven algorithms are stated only in answers, untitled, by step letter: K (answer 110), M with subroutine Q (132), S (149, preprocessing for Algorithm V), C (168, toroidal 3x3 automaton), I (179, surroundedness tree), N (195, rank over GF(2)). | [`inventory/units/pf1a/7.1.3.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/pf1a/7.1.3.toml) algorithms with region = answers — Assumes: labels are Knuth's step letters; no title printed |
| [3](#finding-3) | observation | Exercises 61 [46] and 129 [M46] have no printed answer (gaps between answers 60/62 on p.82 and 128/130 on p.91); 13 exercises are rated 40 or more. | [`inventory/units/pf1a/7.1.3.exercises.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/pf1a/7.1.3.exercises.tsv) |
| [4](#finding-4) | observation | The dvips glyph-name defect that drops lowercase c (first seen in pf6a/pf7a) also affects pf1a; repaired by renaming the encoding vector in a derived local copy (tools/repair_glyphs.py). | LOG.md attempt 1 — Assumes: likely affects the other 2008 pre-fascicles (0a-0c, 1b) too: untested |
| [5](#finding-5) | obstruction | The text layer loses bars, minus signs and shift arrows in displayed formulas; records cite equations by number and state formulas only where checked against a rendered page image or forced by the surrounding argument. Unchecked: internals of (93), (95), (98), B4, (153), (183). | LOG.md attempts 2-3 — Assumes: a second reader with page images can upgrade these |
| [6](#finding-6) | observation | Wikidata search API and Special:ItemByTitle answered HTTP 429 to this client on 2026-12-04, but one Wikidata Query Service (SPARQL) request resolving exact English Wikipedia titles answered 200; 38 of 42 titles exist; 40 Wikidata and 40 Wikipedia facets recorded for 30 concepts. | data/wikidata-enwiki-titles-2026-12-04.json; LOG.md attempt 4 — Assumes: the SPARQL endpoint may be a usable route when search is rate-limited |
| [7](#finding-7) | next | Crosswalk follow-up: Wikidata items for the 35 pf1a concepts without one, by searching labels (not exact titles) when the search API answers; candidates without English articles (Gosper's hack, Beneš network, the pentagrid as navigation scheme) may have items without articles. | data/wikidata-enwiki-titles-2026-12-04.json — Assumes: never record a QID that was not returned by Wikidata |
| [8](#finding-8) | next | Second reading: check the formulas listed as unchecked against page images, raise relation standings where a page states them, and compare with the printed v4f1 (2009) via err4f1 locators as research/inventory/v1f1-mmix-draft did for v1f1. | sources/knuth/errata/err4f1.textxt (vendored) — Assumes: errata are keyed to the printed fascicle |
| [9](#finding-9) | next | Section 7.1.4 (binary decision diagrams) is in the companion pre-fascicle 1b (pinned, not inventoried); the existing concept binary-decision-diagram could then gain a defined_in locator. | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) — Assumes: same glyph repair probably needed |
| [10](#finding-10) | observation | The shared MSC2020 extract inventory/vocabularies/msc2020/codes.tsv had fallen behind the records (17 listed, 74 used) after three concept layers were integrated; regenerated by tools/msc_codes.py, which any later layer can rerun. | [`inventory/vocabularies/msc2020/codes.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/vocabularies/msc2020/codes.tsv); tools/msc_codes.py |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/accuracy_check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/tools/accuracy_check.py)
- [`tools/build_unit.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/tools/build_unit.py)
- [`tools/concept_data.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/tools/concept_data.py)
- [`tools/msc_codes.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/tools/msc_codes.py)
- [`tools/repair_glyphs.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/tools/repair_glyphs.py)
- [`tools/split_content.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/tools/split_content.py)
- [`tools/summaries.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/tools/summaries.py)
- [`tools/wikidata_facets.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/tools/wikidata_facets.py)
- [`tools/write_concepts.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/tools/write_concepts.py)
