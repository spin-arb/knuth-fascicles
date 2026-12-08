# debruijn-operative-readback

> Investigation research/inventory/debruijn-operative-readback/ of the knuth-fascicles inventory: 5 recorded findings, 1 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/research/inventory/debruijn-operative-readback/

Investigation `research/inventory/debruijn-operative-readback/`.

# debruijn-operative-readback

- **Record**: [`research/inventory/debruijn-operative-readback/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/inventory/debruijn-operative-readback/)
- **Programme**: `fascicle-inventory`
- **Log**: [`research/inventory/debruijn-operative-readback/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/debruijn-operative-readback/LOG.md)
- **Data files**: 0

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Records that cite it

Concepts: [Algorithm 7.2.1.1A (Almost-linear bit-shift generation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/concepts/algorithm-7-2-1-1a/), [Algorithm 7.2.1.1D (Doubly recursive de Bruijn cycle generation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/concepts/algorithm-7-2-1-1d/), [Algorithm 7.2.1.1F (Prime and preprime string generation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/concepts/algorithm-7-2-1-1f/), [Algorithm 7.2.1.1R (Recursive de Bruijn cycle generation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/concepts/algorithm-7-2-1-1r/), [de Bruijn cycle](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/concepts/de-bruijn-cycle/), [Prime string](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/concepts/prime-string/).

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/inventory/debruijn-operative-readback/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/debruijn-operative-readback/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | Before this investigation the five de Bruijn/prime-string records of 7.2.1.1 carried no content: a reader could learn that the constructions exist but could not run any of them (Attempt 0 table). | [`research/inventory/debruijn-operative-readback/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/debruijn-operative-readback/LOG.md) Attempt 0; base 879be2221361 — Assumes: the records as integrated at that base |
| [2](#finding-2) | observation | 41 located content entries now make Algorithm F, prime concatenation, Algorithms R, D, S, A, Duval factorization and (54)/(55) executable from the inventory; an independent execution written from them reproduces every printed worked value checked (31 of 31). | [`research/inventory/debruijn-operative-readback/readback-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/debruijn-operative-readback/readback-output.txt); tools/readback.py — Assumes: pf2a draft text; reproduced values are those printed in pf2a |
| [3](#finding-3) | counterexample | err4f2.textxt:27 independently confirmed: Table 1's draft pair (s,t) = (1,7) for n = 22 is not primitive (Algorithm A's run closes after 262141 of 4194304 vectors); s = 1 alone works. | tools/readback.py check 'n=22'; readback-output.txt — Assumes: Case 2 implemented from step A5 and validated on the Table 1 Case 2 entries n = 8, 12, 13, 14, 16 |
| [4](#finding-4) | observation | Execution exposed bridges the source leaves implicit: initial t, t' in R and D are never read before being set; (55)'s x1 is the oldest digit of the window; (61) is printed column-major. | LOG.md Attempt 1; tools/readback.py |
| [5](#finding-5) | observation | Operative readback of a constructive neighbourhood costs about one session when a free source and printed worked values exist; printed traces doubled as a check on glyphs lost by text extraction. | LOG.md — Assumes: single instance |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/readback.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/debruijn-operative-readback/tools/readback.py)
