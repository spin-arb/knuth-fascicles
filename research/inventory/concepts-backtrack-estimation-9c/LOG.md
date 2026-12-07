# concepts-backtrack-estimation-9c: concept layer for Section 7.2.2.9 (pre-fascicle 9c)

Investigation `fascicle-inventory--concepts-backtrack-estimation-9c` (also entering
classification-crosswalk), peer of swarm run 94546b, 2026-12-07.

**Question.** Condense Section 7.2.2.9, *Estimating backtrack costs* (pre-fascicle 9c, zeroth
printing revision -88, 31 Oct 2026; pp.1-12 text, 13-15 exercises, 16-21 answers) into operative
concept records: every named algorithm and theorem, plus the objects the text defines; located
own-words content; evidenced relations; MSC2020 facets checked against the pinned file; fill
defines/uses on `inventory/units/pf9c/7.2.2.9.toml`.

**Frozen rule (before reading).** Every named algorithm/theorem/corollary of pp.1-21 gets a record
or an explicit reason; every content item carries a page in this draft; every number we can
recompute from the text's own definitions is recomputed, and a disagreement is recorded, never
smoothed. Wikidata/OEIS only from local evidence (the routine asks to avoid rate-limited queries).
Budget: about two hours within the swarm's custody window.

## Sources

- `fasc9c.ps.gz` per `sources/registry.tsv` (sha256 db40a834..., 218,958 B): fetched 2026-12-07,
  digest matches. Read via `research/inventory/pf1a-bitwise/tools/repair_glyphs.py` ->
  Ghostscript pdfwrite -> Poppler `pdftotext -raw`; 26 PDF pages, printed page = PDF page - 4
  (checked on pp.1, 2, 7, 12, 13, 16, 21). Nothing derived is committed.
- `fasc8b.ps.gz` per the registry (sha256 acec5830..., match) for the pi graph's definition
  (Section 7.2.2.5 stub page): vertex j < k adjacent iff pi_(j + C(k,2)) = 1, pi_0 pi_1 ... the
  binary digits of pi = 11.0010...
- MSC2020 `MSC_2020.csv` (sha256 f7c88935..., match), fetched to /tmp only, as
  `inventory/vocabularies/msc2020/README.md` prescribes.

## Attempt 1: read, reconstruct, recompute (23:17-23:32Z)

Read every page of pp.1-21. The text layer drops equation numbers (shown as `()`), so equations
are cited by page and role, not number.

`tools/readback.py` rebuilds the examples from the text's definitions alone and recomputes
printed numbers: the pi graph Pi_n; binary and multiway independent-set trees; the exact
Algorithm P variance (exercise 8 formula); Chen subsets by brute force over properties (i)-(iv);
the exact output distribution of Algorithm C (enumerating every merge outcome with exact
fractions); Theorem V's hefts and variance implemented as answer 37's steps V1-V11; Fig. 403's
tree, reconstructed from the subtree-cost identities and dag arcs on pp.9-10.
Result (`data/readback-run.txt`): **29 of 29 agree**, including:

- Fig. 403: the nine Chen subsets; Fig. 406's nine probabilities (1/3, 1/6, 3/50, 1/25, 1/25,
  2/75, 1/12, 1/8, 1/8); hefts (1,2,2,2,3,3,3,4,7,8,8,4,3); exercise 14's run (U = 2/5 gives
  ACDGJM with weights 1,2,2,3,8,2).
- Theorem V equals the exact variance of Algorithm C on Fig. 403 for five random integer cost
  vectors, and on both Pi8 trees.
- Pi8: 26 independent sets, 17 multiway leaves, estimates 9..105, path variances 1440 and 439,
  stratified variances 2 and 0, 80 Chen subsets of the multiway tree (exercise 15).
- Pi64: 33,607 sets; path variances 262,248,355,250,929,018,767 and 40,836,274,204; stratified
  137,328,404 and 24,847,958.
- K_n binary variance 2^(n+1) + 2^n - 2 - (n+1)^2 (n = 3, 5, 10); answer 20's counts sum to the
  p.8 total 35,856,268,459,815,803; answer 19's 3.690196266499e16.

Not recomputed: the queen-graph figures of answer 22 (the vertex order behind its binary and
multiway trees is not stated, so an attempt could not discriminate); the 20-node oriented binary
tree census of Fig. 404; Monte Carlo sample results (random, not reproducible as printed).

## Attempt 2: condense and write (23:32-23:41Z)

Five new records: `algorithm-7-2-2-9p`, `algorithm-7-2-2-9c`, `stratified-tree` (strata, Chen
subsets, dag(S), partial Chen subsets, imitation and partial imitation trees, the XCC
formulation of answer 12), `theorem-7-2-2-9v` (critical pairs, heft, the variance theorem, the
proof route of exercises 34-36, answer 37's evaluation method), `corollary-7-2-2-9v`.
`backtrack-cost-estimation` enriched with the section's sampling statistics (Cantelli bound,
unbiased sample variance and third cumulant, error bars and the Chatterjee-Diaconis score).
Unit record: defines/uses filled; answer 37's untitled steps V1-V11 added as `alg-ans37`.

Claimed but not written, with reason: `path-sampling` and `stratified-sampling` are aliases of
Algorithms P and C (a separate record would duplicate); `importance-sampling` is not treated in
this section; `algorithm-7-2-2-9p`'s variance formula has no record of its own (it is content of P).

Facets: MSC2020 codes 65C05, 68W20, 68T20, 68W40, 68Q87, 05C05, every one present in the pinned
file and already in `codes.tsv`; all `provisional` (classification judgement) per the vocabulary
README. Candidate codes found in the pinned file but not used, since `codes.tsv` is outside this
investigation: 62D05 (sampling theory) for Algorithm C, 60G42 (discrete martingales) for its proof.
No Wikidata or OEIS facets (rate-limited services avoided; no local evidence).

## Next

- A second reader for the five records (cheapest discriminator: rerun `tools/readback.py` and
  re-read pp.6-12 against the method/theorem items).
- Classification: consider 62D05/60G42 with a `codes.tsv` regeneration; Wikidata for Chen's
  method if an entity exists.
- When Section 7.2.2.9 is printed in a fascicle, align these locators to it.
