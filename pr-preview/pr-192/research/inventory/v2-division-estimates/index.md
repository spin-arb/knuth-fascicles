# Volume 2 quotient estimates

> Investigation research/inventory/v2-division-estimates/ of the knuth-fascicles inventory: 3 recorded findings, 0 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/research/inventory/v2-division-estimates/

Investigation `research/inventory/v2-division-estimates/`.

# Volume 2 quotient estimates

- **Record**: [`research/inventory/v2-division-estimates/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/inventory/v2-division-estimates/)
- **Programme**: `fascicle-inventory`
- **Log**: [`research/inventory/v2-division-estimates/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-division-estimates/LOG.md)
- **Data files**: 0

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Records that cite it

Concepts: [Leading-digit quotient estimate](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/leading-digit-quotient-estimate/), [Multiple-precision division: one quotient digit](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/multiple-precision-division/), [Theorem B (normalized trial-quotient error)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/theorem-4-3-1b/), [Two-leading-digit quotient estimate](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/two-leading-digit-quotient-estimate/).

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/inventory/v2-division-estimates/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-division-estimates/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | The May 2026 replacement for Volume 2 Theorem B permits trial-quotient error three in odd radices and changes D3 for h=b+2. | [err2.textxt](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-err2-textxt), 2.271–272 (26.05.14); [`inventory/concepts/theorem-4-3-1b.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/theorem-4-3-1b.toml) — Assumes: one quotient digit; normalized divisor |
| [2](#finding-2) | counterexample | The literal v_1 equality restriction fails for b=3,n=3,u=45,v=16: q=2,h=5,v_1=2; the leading digit v_2=1 satisfies the intended condition. | [`research/inventory/v2-division-estimates/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-division-estimates/check.py); check-result.json; LOG.md — Assumes: leading-digit repair is provisional, not a published erratum |
| [3](#finding-3) | operation | Both normalized quotient estimates and a directly derived correction loop pass 627601 exact divisions; proofs establish general bounds beyond the finite grid. | [`research/inventory/v2-division-estimates/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-division-estimates/check.py); check-result.json; LOG.md — Assumes: all n=2 cases in radices 2..11; all n=3 cases in radices 2..7; no whole-algorithm complexity claim |
