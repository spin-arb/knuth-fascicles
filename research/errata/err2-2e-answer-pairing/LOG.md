# errata-resolution--err2-2e-answer-pairing: log

Append-only. Times UTC, 8 December 2026. Swarm run 20261208T075708Z-9dcd00. Draws on
research/errata/err2-2e-resolution (#182, 7f71387ec0), whose handoff this takes.

## 08:15Z frozen rule (before any answer-page entry body or 3rd-edition errata body is read)

**Question.** (a) Place the answer-page rows of `inventory/errata/err2-2e.ps.gz/` (pages 516-658,
`v2e2:answers` unless they already name their section) in the sections whose exercises they answer.
(b) Decide, where a free source settles it, whether an err2-2e change reached the 3rd edition.

**Sources.** `err2-2e.ps.gz` (SHA-256 9796122b...8f11), `2-appc.ps.gz` (09977f54...28b8),
`all2-prepre.ps.gz` (19e5566f...cf23), `all2-pre.ps.gz` (8da7b170...2595), `all2.ps.gz`
(b626268b...54dd), all fetched 8 December 2026 into the gitignored `sources/cache/`, digests equal
to `sources/registry.tsv`; rendered `gs -sDEVICE=pdfwrite`, dumped `pdftotext -layout`.
`v2-contents-scan` and `v2e2-contents-scan` as pinned in the registry and read by earlier records
(research/errata/v1-v3-contents-units, research/errata/archival-edition-changes).

**(a) Anchors.** An anchor is (answer page p, section S) with evidence independent of position:
- A1 pair: an answer-page row naming answer N (new answer, replacement or correction of answer N)
  and a text-page row of err2-2e in section S naming exercise N (new exercise N, a change to
  exercise N), whose changes match in topic or date, judged by reading both entries. Recorded in
  `data/pairs.tsv` with the matching reason.
- A2: an answer-page row that names its section (the two rows already observed so, 3.6-7 and
  4.2.1-1).
T1 validation before use: anchors must be monotone (contents order of S never decreases as p
increases). A violation is recorded and both conflicting anchors are dropped from use.
**Rule S (strict sandwich):** a row on answer page p is placed in S, observed, when anchors of S
exist at pages a <= p <= b with a < b or the row is itself an anchor, and no anchor of another
section lies on any page in [a, b]. (A section's answers are contiguous, so pages between two pages
carrying S's answers carry only S's answers; the page condition excludes a section boundary.)
A row that is itself an A1 or A2 anchor is placed observed in its anchor's section.
**Rule P (provisional):** a row not placed by S, lying on a page whose candidate sections (the
sections from the last anchor's section at or before p to the next anchor's section at or after p,
in contents order) include exactly one section whose subject matches the row's body (a named
algorithm, method or topic of that section), is placed in that section, provisional. Otherwise the
row stays in `v2e2:answers`, observed, unchanged.
Items: `ans-N` when the head or body names the number, else the page item as now. Summaries keep
their wording; a placed row's summary gains nothing (the pairing is in `data/pairs.tsv`).

**(b) Incorporation.** `incorporated` changes from `unknown` only with a located free source:
- I1: the 3rd-edition contents (`v2-contents-scan`): a plan or correction about a section heading,
  section existence or start that the 3rd edition visibly does or does not carry.
- I2: the 3rd-edition Appendix C (`2-appc.ps.gz`): an algorithm or theorem named or renamed by an
  err2-2e row that the 3rd edition's index lists (or, for a renaming, lists under the old or new
  name).
- I3: the 3rd-edition errata lists (`all2-prepre`, `all2-pre`, `all2`): an entry that corrects or
  cites an item an err2-2e row introduced (same section, matching topic), which shows the item
  exists in the 3rd edition.
Value `v2 3rd edition (<basis>: <source and locator>)`, or `not in v2 3rd edition (<basis>)` only
for I1/I2 where the source is a complete list of what it covers. Absence from an errata list is
never evidence. Everything else stays `unknown`.

**Checks, frozen.** (1) an independent checker re-derives every rule-S placement from
`data/anchors.tsv` and the contents order and confirms the changed rows equal `data/changes.tsv`
exactly, with no row outside the answer pages or outside the declared fields (unit, item, standing,
incorporated) changed; (2) a seeded re-read (seed 20261208) of 10 pairs and every I-decision
sample of up to 10 against the rendered sources agrees in at least 9 of 10 each; (3) the validator
and `frontier.py check` pass; (4) err2-2e-resolution's own `tools/check.py` is run and any
disagreement it reports is explained by this rule.

**Budget.** This session (about five hours of the lease). No paid or non-free source.
