# Investigation log: fascicle-inventory--pf5a-mpr-concepts

Append-only. Session 852dc86f1210, lease acquired 2026-12-08 ~00:45Z, checkpoint branch
`claude/project-thread-r3yzlm`. Peer in preference swarm run 20261208T002616Z-793c27
(preference: locate fascicle sections and concepts not yet recorded).

## Why this range

`inventory/units/pf5a/mpr.toml` (Mathematical Preliminaries Redux, the probability primer that
opens Volume 4B) had `defines = []`, and no concept record anywhere named a probability notion
from it: a search of every concept label, alias and id for martingale, Markov, Chebyshev,
Jensen, moment, Hoeffding, Azuma, Doob, FKG, almost/quite surely, Paley, Kullback, coupling,
minwise, Nullstellensatz and importance sampling found nothing. `backtrack-cost-estimation`
already names `importance-sampling` as a target "not (yet) recorded as concepts" and cites
exercises MPR-48 and MPR-124.

## Frozen before writing (2026-12-08 ~00:45Z)

**Range.** Pre-fascicle 5a, the unnumbered section MPR (main text pp.1-12, exercises 1-131
pp.12-26, answers pp.27-50). Concepts in scope: (a) every notion the main text introduces by
definition or by name as a principle, inequality or construction (probability space, random
variable, k-wise independence, conditional probability and expectation, the Markov,
Bienaymé-Chebyshev, Jensen, first and second moment, Ross conditional-expectation, maximal,
Kolmogorov and Hoeffding-Azuma inequalities, martingales and fair sequences, Pólya's urn,
stopping rules and the optional stopping principle, Ace Now, sub/supermartingales, Doob
martingales, the method of bounded differences, almost surely and quite surely); (b) the
named results that the text defers to an exercise (FKG inequality ex.61 and four functions
theorem ex.59) or that an exercise heading or definition names (nontransitive dice ex.1-4,
union inequality ex.22, Cantelli ex.48 answer, Wald's equation ex.83, coupling ex.107,
minwise independent permutations ex.111, combinatorial nullstellensatz ex.114,
Paley-Zygmund ex.118, relative entropy ex.121, importance sampling ex.124). 37 records,
listed exactly in the claim's paths. Not in scope: facets (classification-crosswalk work),
the printed v4b/v4f5 MPR pages (no free copy), concepts that MPR only uses from earlier volumes
(covariance 3.3.2, expected value 1.2.10).

**Sources allowed.** `sources/registry.tsv:fasc5a.ps.gz` only, re-fetched 2026-12-08 and
sha256-verified (81293c62...aeb44675, unchanged), converted locally with Ghostscript
(ps -> pdf) and Poppler `pdftotext -layout`; the conversion is a reading aid. Folio = PDF page
minus 6 for PDF pages 7-56 (the answers' opening page, PDF 33, is unnumbered and is p.27, as
the unit record already says).

**Completeness and accuracy rule.** Each of the 37 records has `defined_in = ["pf5a:mpr"]`,
a summary in our own words, at least one located `content` item with page, standing and
evidence, and relations only to existing concept records or `person:` targets. Formulas are
stated as facts; no prose, exercise or answer is transcribed. Anything not read is `unknown`
or left out. Before integration: re-read at least 10 assertions on an independent rendering
(page image), agreement recorded below.

**Budget.** This session, at most ~3 hours of work; no paid services; network only for
Knuth's site. Stop on exhaustion with a precise continuation.

## Attempts

### Attempt 1 (2026-12-08 ~00:45-01:40Z): read, write, check

Re-fetched fasc5a.ps.gz; sha256 81293c62503bb15746d8936e069e7fdab0476181457d54f69a28d3d1aeb44675
matches the registry pin. Ghostscript was not installed in this container; installed it
(Ubuntu ghostscript 10.02.1) and converted ps -> pdf -> `pdftotext -layout`. Knuth's index
marginalia ("hints to myself for preparing the index") are printed in the right margin of
every page and survive in the layout text; they served as a per-page term list for locating
named concepts in the exercises. The text layer drops equation numbers (shown as "()") and
garbles some displayed fractions; every formula used in a record whose text-layer form was
ambiguous (importance-sampling sample size n = c^4 2^D(y||x), the nullstellensatz bound) was
re-read on a 250 dpi page render.

Records: `tools/build_concepts.py` holds the 37 records as data (our wording, located per
content item) and writes `inventory/concepts/<id>.toml`; 121 content items, every one at a
`pf5a:p<page>` locator with standing `observed`. `inventory/units/pf5a/mpr.toml` `defines`
now lists the 37 ids. Persons are `person:` targets. No facets were placed (left for
classification-crosswalk). Aliases restricted to names printed in the source (for example
"union bound", "Azuma's inequality", "stopping time" were removed as not printed there).

The validator baseline row for `backtrack-cost-estimation` -> `importance-sampling`
(a dangling relation accepted on 2026-12-04) became stale once `importance-sampling` existed;
removed from software/validate/baseline.tsv as the validator asked.

Accuracy check (independent rendering): 12 content items drawn with seed 20261208 from the
121 and re-read on 100 dpi page images (pp.19, 9, 12, 1, 8, 22, 6, 36, 3, 10, 7, 5): ace-now
p.19, chebyshevs-inequality p.9, quite-surely p.12, random-variable p.1, submartingale p.8,
coupling p.22 (ex.108), martingale p.6, fkg-inequality p.36, conditional-expectation p.3,
doob-martingale p.10, fair-sequence p.7, second-moment-principle p.5. 12 agree, 0 disagree.
Author's check; a second reading is open.
