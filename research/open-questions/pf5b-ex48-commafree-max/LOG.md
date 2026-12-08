# pf5b exercises 46 and 48: maximum commafree codes

Investigation `open-questions--pf5b-ex48-commafree-max`, mechanisms `oq:pf5b:ex-48`, `oq:pf5b:ex-46`. Append-only.

## Frozen before searching (2026-12-08, 13:00Z)

**Located question.** Pre-fascicle 5b (`sources/registry.tsv:fasc5b.ps.gz`, sha256 0e8695be…3ffb, dated 11 Sep 2019), section 7.2.2, p.30:
exercise 46 [M30] asks, in our words, whether for every word length n there is a binary commafree code that
contains one word from every aperiodic cycle class; answer 46 (p.43) says no (n = 12 refuted by SAT) and that the
maximum binary code for n = 12 is unknown. Exercise 48 [M42] asks for a maximum commafree code of length 4 on
5 letters; answer 48 (p.44) says the maximum is unknown, and that the ternary n = 6 case is open too (116 classes;
a full code is refuted by SAT).

**Evidence for or against.** (a) A located statement, in a freely available source, of each maximum (with its
standing: claimed by whom, with what method). (b) Independently computed codes of the claimed sizes, verified by a
checker that is separately validated by reproducing answer 47's counts (28, 144, 2304 codes of sizes 3, 18, 57
for m = 2, 3, 4). A found code is proof of the lower bound. (c) Upper bounds only where our own UNSAT run finishes
inside budget; an unfinished run is recorded as such, never as evidence.

**Method.** Own Python checker (direct definition: no codeword occurs at an interior offset of any concatenation
xy of codewords). SAT via python-sat (CaDiCaL 1.9.5 bundled) with a prefix/suffix auxiliary encoding, checked
against the direct pairwise encoding on small cases.

**Budget.** About 3 wall-clock hours on 4 cores; any single solver call 45 minutes at most.

**Sources consulted (free only).** fasc5b.ps.gz (pinned above); Knuth's errata files vendored at
sources/knuth/errata/err4f5.textxt and err4b.textxt; Crossref, Unpaywall and Semantic Scholar metadata for
DOI 10.1007/s10817-023-09662-6 (the article itself is closed access: not read).
