# Reversible memory: UNDO stack with stamping

> A general way to undo arbitrary state changes in backtracking when all mutable state lives in one array MEM: every assignment MEM[a] <- v first pushes (a, old MEM[a]) on an UNDO stack; returning to a remembered stack height u0 pops and restores. Stamping pushes each address at most once per round, m

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/concepts/reversible-memory-stack/

Concept `reversible-memory-stack`, type technique.

# Reversible memory: UNDO stack with stamping

A general way to undo arbitrary state changes in backtracking when all mutable state lives in one array MEM: every assignment MEM[a] <- v first pushes (a, old MEM[a]) on an UNDO stack; returning to a remembered stack height u0 pops and restores. Stamping pushes each address at most once per round, making repeated assignments cheap.

- **Record**: `reversible-memory-stack` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/reversible-memory-stack.toml))
- **Type**: technique
- **Aliases**: reversible-memory technique, store/unstore, trail, stamping

## Where it is treated

| How | Section |
|---|---|
| defined | pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/works/pf5b/7.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/concepts/backtracking/) | (observed) | pf5b:7.2.2 pp.15-16 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/sources/#src-fasc5b-ps-gz)) |
| → attributed-to | `person:robert-w-floyd` (no concept record yet) | (observed) | pf5b:7.2.2 p.15 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/sources/#src-fasc5b-ps-gz)) |
| ← implemented by | [Algorithm 7.2.2C (Four-letter commafree codes)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/concepts/algorithm-7-2-2c/) | (observed) | pf5b:7.2.2 p.18 steps C3, C5 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/sources/#src-fasc5b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/classifications/msc2020/) | [`68P05`](https://zbmath.org/classification/?q=cc%3A68P05) | broader external class | (observed) | MSC2020 'Data structures'; code and label verified in [`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv) (msc2020); match strength is our judgement |
