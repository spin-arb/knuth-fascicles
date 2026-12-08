# open-questions--pf8a-ex225-sb3-lean-rerun

Investigation log (append-only). Claim: `open-questions--pf8a-ex225-sb3-lean-rerun`; mechanisms `lean:sciencejournal:sb3-sha256-1ad340cc`, `verify:second-reader:open-questions--pf8a-ex225-sb-m3`. Draws on `research/open-questions/pf8a-ex225-sb-m3` at fe398aa2b7 (the merged first reading, #144), whose delta named this as the next action.

## Question

Does the sciencejournal.ai Lean 4 proof `SB.sb3_hamiltonian_cycle` (bundle sha256:1ad340cc…6bb8, `proofs/SB3.lean` sha256 dea7674d…e233) kernel-check independently under its stated toolchain, and does its final statement say what pf8a exercise 225 asks?

## Frozen rule and budget (written 2026-12-08 about 04:13Z, before any fetch)

- Kernel check counts only if: every bundle file matches its published digest; the toolchain is the official Lean v4.34.1 release archive with its digest recorded; `lean proofs/SB3.lean` on the unmodified file exits 0 with no `sorry` warning and no error. An axiom listing, if obtained, is taken from a separate copy with a `#print axioms` line appended, never by editing the vendored file.
- Statement audit, independent of the kernel run: the final theorem's hypotheses and conclusion are read against exercise 225 as located in the first reading (p.63 of fasc8a, 8 May 2026 draft): vertex set, both arc kinds, distinctness, coverage and closure. Escape hatches (`sorry`, `axiom`, `native_decide`/`ofReduceBool`, `implemented_by`, `extern`, `unsafe`, `opaque`, commands that run code during elaboration) are counted.
- A permission refusal is recorded once and not worked around (precedent: incident 2026-12-08T023500Z-5aa6d6).
- Budget: 1 hour wall, one core.

## Fetch (about 04:13-04:14Z)

The bundle record `GET https://sciencejournal.ai/api/v1/bundles/sha256:1ad340cc…` lists twelve files by digest; each was fetched from `GET /api/v1/files/<digest>` and re-hashed: 12 of 12 match (`data/bundle-digests.txt`). The site's other guessed paths (`/blobs/`, `/objects/`, `/content/`, `/cas/`) return 404; `/files/` is the working one. `env/lean-toolchain` says `leanprover/lean4:v4.34.1`; `env/Dockerfile` installs it with elan and runs `lean proofs/SB3.lean` from the bundle root, core library only, no network.

## Toolchain (about 04:14-04:16Z)

The official release archive `lean-4.34.1-linux.tar.zst` (580,432,872 bytes, sha256 47bf4bbd…e4e4; `data/toolchain.txt`) downloaded from the GitHub release URL and unpacked with Python's zstandard reader (no zstd binary in the image). `lean --version` reports 4.34.1, commit 5045d005…, Release. So the step the first reading could not take (unpacking) succeeded here: the earlier refusal was not about unpacking as such.

## Kernel run: refused (about 04:16Z)

Running `lean proofs/SB3.lean` (under `/usr/bin/time -v`, from the bundle root) was refused before it ran by this session's automatic permission check, which classed it as undermining oversight. Not retried, by the frozen rule. Recorded as incident 2026-12-08T041700Z-c43e10. Together with 5aa6d6 this narrows the cause: the refused operation is executing a third-party proof file with a downloaded toolchain, not the install or the unpacking. **The proof therefore remains "kernel-checked by its authors and the site's automated checks", not independently re-checked.**

## Static audit of the proof file (observed, read-only)

Counts in `data/static-audit-counts.tsv`. No `import` (Lean's prelude only, as the Dockerfile says). Zero occurrences of `sorry`, `admit`, `axiom`, `native_decide`, `ofReduceBool`, `implemented_by`, `extern`, `unsafe`, `partial`, `opaque`, `#eval`, `#exit`, `run_cmd`, `run_tac`, `run_elab`, `initialize`, `elab`, `syntax`, `IO`. Four `macro`s, all `: tactic` macros (`sbstep`, `sbdone`, `via … using …` under `set_option hygiene false`, `small_case`): they expand to proof terms and cannot add declarations or axioms. Four `set_option`s (linter, hygiene, `exponentiation.threshold 2000`, `maxRecDepth 100000`) adjust elaboration only. Two `termination_by` clauses (lines 1349, 1610) are well-founded recursion proofs, checked by the kernel. So nothing in the file could make the kernel accept a false statement short of a kernel bug; the trust base is Lean's kernel plus whatever standard axioms `omega`/`simp`/`decide` use (`propext`, `Quot.sound`, possibly `Classical.choice`; not listed here because the `#print axioms` run was not possible).

Proof shape (from the file's own outline, checked against the declarations): for m >= 12, every vertex reaches the section {0yz} (`reach_section`, a potential argument on the coordinate sum); the first-return map on the section is given in closed form over 16 regions (even m) or 25 (odd m) by 94 `trace_*`/`p*` lemmas proved by stepping with `omega`; `even_section`/`odd_section` follow the return map phase by phase to cover the section; injectivity of `next` plus periodicity of 000 gives every vertex on its orbit (`reach_all_of_section`). For 2 <= m <= 11 the same conclusion is a kernel computation (`reach_all_small`: a bitmask over the first m^3 iterates equals 2^(m^3) - 1, by plain `decide`, i.e. kernel reduction, not `native_decide`).

## Statement audit (observed)

`sb3_hamiltonian_cycle (m : Nat) (hm : 2 ≤ m)` concludes the conjunction of: (1) for every x, y, z < m, `next m (x,y,z)` is `(y,z,x)` or `(y,z,(x+1) % m)`, i.e. each step is one of SB(m,3)'s two arcs; (2) the iterates 0..m^3-1 of 000 are pairwise distinct; (3) every triple with coordinates < m is among them; (4) the m^3-th iterate is 000. That is exactly a Hamiltonian cycle of SB(m,3) through 000, for every m > 1, which is what exercise 225 asks. `Bump` (line 41) agrees with the restated rule in the first reading's LOG and with its independent `tools/rule.c`, which simulated every m <= 500, so the m <= 11 kernel computations are also corroborated independently by simulation.

## Standing after this reading

- Statement says what 225 asks, with no escape hatch in the file: observed (static read).
- Kernel acceptance: still the authors' report, not reproduced here.
- Exact next action for a session whose permission policy allows running third-party Lean: from a directory containing the twelve files of `data/bundle-digests.txt` (re-hash first), run `/path/to/lean-4.34.1-linux/bin/lean proofs/SB3.lean`, require exit 0 and no warnings mentioning `sorry`; then copy `proofs/SB3.lean` to a scratch file, append `#print axioms SB.sb3_hamiltonian_cycle`, run it and record the axiom list. Whether sessions may run such files is a permission-policy matter for the owner.

## Budget

About 25 minutes wall, one core, within the frozen hour.
