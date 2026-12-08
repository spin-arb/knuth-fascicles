# pf8a-ex225-sb3-lean-rerun

> Investigation research/open-questions/pf8a-ex225-sb3-lean-rerun/ of the knuth-fascicles inventory: 6 recorded findings, 0 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/research/open-questions/pf8a-ex225-sb3-lean-rerun/

Investigation `research/open-questions/pf8a-ex225-sb3-lean-rerun/`.

# pf8a-ex225-sb3-lean-rerun

- **Record**: [`research/open-questions/pf8a-ex225-sb3-lean-rerun/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/open-questions/pf8a-ex225-sb3-lean-rerun/)
- **Programme**: `open-questions`
- **Log**: [`research/open-questions/pf8a-ex225-sb3-lean-rerun/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/open-questions/pf8a-ex225-sb3-lean-rerun/LOG.md)
- **Data files**: 3

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/open-questions/pf8a-ex225-sb3-lean-rerun/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/open-questions/pf8a-ex225-sb3-lean-rerun/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | All twelve files of the sciencejournal.ai SB(m,3) bundle sha256:1ad340cc…6bb8 were fetched from /api/v1/files/<digest> and match their published digests, including proofs/SB3.lean (dea7674d…e233) and env/lean-toolchain (leanprover/lean4:v4.34.1) | data/bundle-digests.txt; LOG.md "Fetch" — Assumes: the bundle record served at 04:13Z is the published version 1 (not withdrawn, no replacement listed) |
| [2](#finding-2) | observation | The official Lean v4.34.1 Linux release archive (sha256 47bf4bbd…e4e4) unpacks in this environment and reports version 4.34.1, commit 5045d005… | data/toolchain.txt |
| [3](#finding-3) | obstruction | Running `lean proofs/SB3.lean` was refused by the session's automatic permission check; the proof is not independently kernel-checked. With incident 5aa6d6 this locates the refused operation as executing the third-party proof, not installing or unpacking | LOG.md "Kernel run"; incident 2026-12-08T041700Z-c43e10 — Assumes: another session's permission policy may differ |
| [4](#finding-4) | observation | SB3.lean contains no import, sorry, admit, axiom, native_decide, ofReduceBool, implemented_by, extern, unsafe, partial, opaque, #eval, run_cmd/run_tac/run_elab, initialize, elab, syntax or IO; its four macros are tactic macros and its set_options affect elaboration only | data/static-audit-counts.tsv; LOG.md "Static audit" — Assumes: a textual audit; it cannot rule out a kernel bug and does not list the axioms actually used |
| [5](#finding-5) | observation | The final theorem SB.sb3_hamiltonian_cycle (m >= 2) states: every step of `next` is an SB(m,3) arc, the first m^3 iterates of 000 are pairwise distinct and cover all triples < m, and the m^3-th iterate is 000; this is exactly a Hamiltonian cycle of SB(m,3) for every m > 1, as exercise 225 asks | proofs/SB3.lean lines near the end (theorem sb3_hamiltonian_cycle); LOG.md "Statement audit" — Assumes: exercise 225 as located in research/open-questions/pf8a-ex225-sb-m3/LOG.md (fasc8a p.63) |
| [6](#finding-6) | observation | Cases 2 <= m <= 11 are proved by plain `decide` (kernel reduction) on a bitmask of the orbit, and m >= 12 by closed-form first-return maps over 16 (even) or 25 (odd) section regions; the m <= 11 cases are also independently corroborated by the first reading's simulation (m <= 500) | proofs/SB3.lean reach_all_small, even_section, odd_section; [`research/open-questions/pf8a-ex225-sb-m3/data/rule-m2-500.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/open-questions/pf8a-ex225-sb-m3/data/rule-m2-500.tsv) |
