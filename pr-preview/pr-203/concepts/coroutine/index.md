# Coroutine

> Program components that call each other symmetrically, each resuming where it last stopped; subroutines are the special case that always restart at their beginning. On MMIX, two global registers and GO give linkage costing 3 upsilon each way, and n coroutines can replace an n-pass algorithm.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/coroutine/

Concept `coroutine`, type technique.

# Coroutine

Program components that call each other symmetrically, each resuming where it last stopped; subroutines are the special case that always restart at their beginning. On MMIX, two global registers and GO give linkage costing 3 upsilon each way, and n coroutines can replace an n-pass algorithm.

- **Record**: `coroutine` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/coroutine.toml))
- **Type**: technique
- **Aliases**: coroutine linkage, one-pass versus multipass algorithm, pipe, filter

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/) [§1.4.1´](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.4.1-prime/), p. 66 (draft pagination); observed): Coroutines A and B are activated by 'GO a,b,0' in A and 'GO b,a,0' in B, with a and b global registers; whichever is activated continues from the point after its last transfer.
  Evidence: [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1-ps-gz) pp.66-67

### How it works

- **method** ([v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/) [§1.4.2´](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.4.2-prime/), p. 70 (draft pagination); observed): Correspondence with multipass algorithms: an n-pass process with intermediate files can often be run as n coroutines in one pass (a Unix pipe of filters), and conversely; the multipass form is easier to design and divide among people and needs only one pass in memory at a time, the one-pass form avoids packing, writing, reading and unpacking intermediate data (Fig. 22).
  Evidence: [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1-ps-gz) pp.70-72

### Examples

- **example** ([v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/) [§1.4.2´](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.4.2-prime/), p. 67 (draft pagination); observed): A code translator: input characters (whitespace \<= #20 ignored) where a digit n means n+1 copies of the next character, terminated by a period, output in groups of three. 'a2b5e3426fg0zyw3210pq89r.' becomes 'abb bee eee e44 446 66f gzy w22 220 0pq 999 999 999 r.', and '1.' gives '.'. Coroutine In produces characters (calling subroutine NextChar), Out groups them; the program has 72 lines.
  Evidence: [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1-ps-gz) pp.67-70; example recomputed ([`research/inventory/v1f1-concepts/data/checks-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v1f1-concepts/data/checks-run.txt))

### Limitations

- **limitation** ([v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/) [§1.4.2´](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.4.2-prime/), p. 70 (draft pagination); observed): PUSHJ/POP suit subroutines but not coroutines: the register stack can become hopelessly entangled if two coroutines both use it (exercise 6); the example uses it only when In calls NextChar.
  Evidence: [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1-ps-gz) p.70, p.73

## Where it is treated

| How | Section |
|---|---|
| defined | v1f1 [§1.4.2´ Coroutines](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.4.2-prime/) |
| occurs | v1f1 [§1.4.3´ Interpretive Routines](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.4.3-prime/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → generalises | [Subroutine (and subroutine linkage)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/subroutine/) | (observed) | v1f1:1.4.2´ p.66 ([fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1-ps-gz)) |
| ← approached by | [Interpretive routine (interpreter)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/interpretive-routine/) | (provisional) | v1f1:1.4.3´ pp.73-74 relates type (b) interpreters to multipass processes, whose one-pass form is coroutines (v1f1:1.4.2´ p.70); our reading ([fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1-ps-gz)) |
| ← specialised by | [Subroutine (and subroutine linkage)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/subroutine/) | (observed) | v1f1:1.4.2´ p.66: subroutines are special cases of coroutines ([fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all1-prepre.ps.gz:199`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all1-prepre-ps-gz-199) | [v1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1/) | p. 195, in (3) | notation | The spaces between three-character groups in (3) should be wider. | (observed) |
| [`all1-prepre.ps.gz:200`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all1-prepre-ps-gz-200) | [v1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1/) | p. 196, line -6 | wording | three-digit groups is corrected to three-character groups. | (observed) |
| [`all1-prepre.ps.gz:258`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all1-prepre-ps-gz-258) | [v1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1/) | p. 293, line -14 | typo | Coroutine E is capitalized as a name. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-pf3b-pf0a-v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/) | `research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/` | 4 observation | 12 |
| [v1f1-concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/v1f1-concepts/) | `research/inventory/v1f1-concepts/` | 5 observation, 2 lead | 6 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`68N19`](https://zbmath.org/classification/?q=cc%3A68N19) Other programming paradigms (object-oriented, sequential, concurrent, automatic, etc.) | broader external class | (provisional) | MSC2020 'Other programming paradigms (object-oriented, sequential, concurrent, automatic, etc.)'; MSC2020 file (sha256 f7c88935...; [`inventory/vocabularies/msc2020/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/vocabularies/msc2020/README.md)) checked 2026-12-08; placement is our judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`68N15`](https://zbmath.org/classification/?q=cc%3A68N15) Theory of programming languages | related | (provisional) | MSC2020 'Theory of programming languages'; MSC2020 file (sha256 f7c88935...; [`inventory/vocabularies/msc2020/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/vocabularies/msc2020/README.md)) checked 2026-12-08; placement is our judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikidata/) | [`Q1339231`](https://www.wikidata.org/wiki/Q1339231) | exact match | (provisional) | Wikidata item 'coroutine' (computer software component), enwiki sitelink en:Coroutine, fetched from Special:EntityData rev 2577082536 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: same concept |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikipedia/) | [`en:Coroutine`](https://en.wikipedia.org/wiki/Coroutine) | exact match | (provisional) | enwiki sitelink of Wikidata Q1339231 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: same concept |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikidata/) | [`Q2165493`](https://www.wikidata.org/wiki/Q2165493) | related | (provisional) | Wikidata item 'software pipeline' (chain of processing software elements), enwiki sitelink en:Pipeline_(software), fetched from Special:EntityData rev 2545537668 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: the record treats pipes and filters as coroutine applications |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikipedia/) | [`en:Pipeline_(software)`](https://en.wikipedia.org/wiki/Pipeline_(software)) | related | (provisional) | enwiki sitelink of Wikidata Q2165493 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: the record treats pipes and filters as coroutine applications |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
