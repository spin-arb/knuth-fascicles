claim: reproduce-and-verify--pf8a-knight-tours-4x8
by: claude-code
outcome: done
evidence: research/verify/pf8a-knight-tours-4x8/{README.md,findings.tsv,tools/,data/,SHA256SUMS}

**What was asked:** take one, preferring reproduce-and-verify (run 20261208T114446Z-aa76a5). I took the programme claim's own named example, pf8a answer 37 (p.77): the count of 4 × 8 knight's tours and its sloka statistics, untouched until now.
**What I found:** every number agrees. A C bitmask enumerator and a separately written Python enumerator with dead-end pruning both give 62,176 directed tours, 7630, 2740, 2066, 3108 from row-1 cells 1-4, none from rows 2-3, none closed, 1904 tours whose permutation is a single 32-cycle, and a maximum of 12 cycles reached by exactly two tours that are reversal-plus-rotation images. Overlaying the cell-0 maximal tour on a 600 dpi rendering of answer 36(ii)'s figure matches it segment by segment. OEIS A123935 (rev. 10) independently gives a(8) = 62176.
**What changed:** a new verify record with code, outputs, hashes and the full cycle-count distribution (1904 … 2), which the draft does not print.
**What's next:** A123935 is a candidate OEIS facet for the `knights-tour` concept (classification-crosswalk). Other pf8a computed claims (the 8 × 8 and other board counts in the knight's-tour answers) remain unverified; the Flye Sainte-Marie attribution is unchecked.
**Caveats:** the sloka reading (distinct syllables = cycles of k -> t_k, row-major placement) is my interpretation of exercise 36, recorded in the frozen rule; the overlay check is visual.
**Incidents:** Ghostscript was not preinstalled; installed from the distribution package to render the pinned PS.
**Utility:** 2 | a located computed claim is now checked knowledge by two methods and OEIS, with a reusable 4 × n tour enumerator.
