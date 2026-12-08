# Reversible memory: UNDO stack with stamping

> A general way to undo arbitrary state changes in backtracking when all mutable state lives in one array MEM: every assignment MEM[a] <- v first pushes (a, old MEM[a]) on an UNDO stack; returning to a remembered stack height u0 pops and restores. Stamping pushes each address at most once per round, m

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/concepts/reversible-memory-stack/

Concept `reversible-memory-stack`, type technique.

# Reversible memory: UNDO stack with stamping

A general way to undo arbitrary state changes in backtracking when all mutable state lives in one array MEM: every assignment MEM[a] <- v first pushes (a, old MEM[a]) on an UNDO stack; returning to a remembered stack height u0 pops and restores. Stamping pushes each address at most once per round, making repeated assignments cheap.

- **Record**: `reversible-memory-stack` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/reversible-memory-stack.toml))
- **Type**: technique
- **Aliases**: reversible-memory technique, store/unstore, trail, stamping

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **assumption** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf5b/7.2.2/), p. 15 (draft pagination); observed): All changes of state are confined to a single MEM array; the UNDO stack size may need an overflow check when the number of assignments has no a priori bound.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc5b-ps-gz) pp.15-16

### How it works

- **method** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf5b/) [§7.2.2, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf5b/7.2.2/exercises/), p. 30 (draft pagination); observed): Stamp overflow: if bumping the stamp sigma wraps to zero, reset every STAMP entry to 0 and set sigma \<- 1 (resetting to -1 with sigma = 0 can fail later).
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc5b-ps-gz) exercise 43 p.30; answer p.42
- **invariant** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf5b/7.2.2/), p. 16 (draft pagination); observed): After unstore(u0), MEM is exactly as it was when the stack height was u0 (pairs are restored in reverse order of their pushing).
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc5b-ps-gz) p.16

### Results

- **formula** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf5b/7.2.2/), p. 16 (draft pagination); observed): store(a, v): UNDO\[u\] \<- (a, MEM\[a\]); MEM\[a\] \<- v; u \<- u + 1. unstore(u0): while u \> u0, u \<- u - 1, (a, v) \<- UNDO\[u\], MEM\[a\] \<- v. With 16-bit addresses and values a pair packs into one word as (a \<\< 16) + MEM\[a\].
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc5b-ps-gz) pp.15-16
- **formula** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf5b/7.2.2/), p. 16 (draft pagination); observed): Stamped store(a, v): if STAMP\[a\] != sigma, set STAMP\[a\] \<- sigma and push (a, MEM\[a\]); then MEM\[a\] \<- v. STAMP is initially 0 and sigma initially 1; at each fallback point (where u is remembered as some future u0) 'bump' sigma \<- sigma + 1. Integer overflow of sigma needs care (exercise 43).
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc5b-ps-gz) p.16

### Cost and measurements

- **cost** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf5b/7.2.2/), p. 16 (draft pagination); observed): Plain store plus unstore: 5 mems per assignment-and-undo. Stamped: 7 mems for the first assignment to an address in a round, 2 for each later one; stamping wins when repeated assignments to the same address outnumber one-time ones.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc5b-ps-gz) p.16

### Limitations

- **limitation** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf5b/7.2.2/), p. 15 (draft pagination); observed): Alternative rejected: copying the whole state at every node (more than 5000 cells for commafree m = 4) costs thousands of mems per node.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc5b-ps-gz) p.15

### History

- **history** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf5b/7.2.2/), p. 15 (draft pagination); observed): A simplification of R. W. Floyd's 'Nondeterministic algorithms' (JACM 14, 1967, 636-644), which needed a compiler generating forward and backward versions of every step; stamping is programming folklore.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc5b-ps-gz) pp.15-16

## Where it is treated

| How | Section |
|---|---|
| defined | pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf5b/7.2.2/) |
| defined | v4f5 [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/v4f5/7.2.2/) |
| defined | v4b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/v4b/7.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/concepts/backtracking/) | (observed) | pf5b:7.2.2 pp.15-16 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc5b-ps-gz)) |
| → attributed-to | `person:robert-w-floyd` (no concept record yet) | (observed) | pf5b:7.2.2 p.15 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc5b-ps-gz)) |
| ← implemented by | [Algorithm 7.2.2C (Four-letter commafree codes)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/concepts/algorithm-7-2-2c/) | (observed) | pf5b:7.2.2 p.18 steps C3, C5 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc5b-ps-gz)) |
| ← required by | [Constraint satisfaction problem (CSP)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/concepts/constraint-satisfaction-problem/) | (provisional) | judgement: the trail of pf7a p.57 is Floyd's reversible memory of Eq. 7.2.2-(24); second reading 2026-12-08, [`research/crosswalk/pf7a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-facets-second-reader), p.57: kept provisional: p.57 presents Floyd's reversible memory (the trail) as 'one of the most common approaches' to updating and restoring current domains in a solver, not as needed to understand the problem; the relation belongs to CSP solving by backtracking, not to the problem |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-2-2-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/research/crosswalk/wikidata-oeis-7-2-2-backtracking/) | `research/crosswalk/wikidata-oeis-7-2-2-backtracking/` | 5 observation, 1 obstruction | 7 |
| [concepts-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/research/inventory/concepts-backtracking/) | `research/inventory/concepts-backtracking/` | 2 observation, 1 operation, 1 obstruction, 1 conjecture | – |
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/classifications/msc2020/) | [`68P05`](https://zbmath.org/classification/?q=cc%3A68P05) Data structures | broader external class | (observed) | MSC2020 'Data structures'; code and label verified in [`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv) (msc2020); match strength is our judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/classifications/wikidata/) | [`Q798554`](https://www.wikidata.org/wiki/Q798554) | related | (observed) | item Q798554, backtracking: class of algorithm (enwiki 'Backtracking', rev 2530029124), in the saved Special:EntityData answer ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); basis read on pf5b ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc5b-ps-gz), sha256 0e8695be…) p.16: store/unstore on an UNDO stack, refined by stamping, is the reversible-memory technique for downdating state when backtracking (pp.15-16); a tool of the method, not a kind of it; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5b-pf9c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5b-pf9c-facets-second-reader)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/classifications/wikipedia/) | [`en:Backtracking`](https://en.wikipedia.org/wiki/Backtracking) | related | (observed) | article title is the enwiki sitelink of Q798554 in the saved Special:EntityData answer ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); basis read on pf5b ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc5b-ps-gz), sha256 0e8695be…) p.16: as for the Wikidata facet; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5b-pf9c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5b-pf9c-facets-second-reader)) |
