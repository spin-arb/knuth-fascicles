# Log: pf1b-msc-second-reader

## 2026-12-07, session ca0b7bed920e (master 03c305fad)

1. Hold acquired 23:15Z; rule and budget frozen in README.md before any verdict. Disclosure: the
   first reader's codes and match strengths are, necessarily, what is being read; its build tools
   (`research/inventory/pf1b-bdd/tools/concept_data.py`) were not consulted.
2. Both pinned files fetched again; digests equal to the pins.
3. Mechanical pass (`tools/second_read.py`, output `data/mechanical.tsv`): 82 msc2020 facets on
   the 44 records, all provisional; 82/82 codes in the file, 82/82 quoted labels equal to its
   `text` field. This re-verifies every facet, above the programme's floor of 10.
4. Scope pass: each placement read against the class heading, its 2-digit and 3-character parents
   and the file's description/cross-references, and the record's located content. Draft pages
   re-read where the placement depends on the draft's framing: p.2 (beads as primitive strings,
   68R15), pp.9-10 (reliability polynomial; sweeping generalisation's distributive laws, 16Y60),
   p.22 (monotone-function function, 06A07), p.38 (optimal ordering NP-complete, 68Q17 on the
   master profile chart), p.42 (Algorithm J's swap counts, 68W40), p.51 (family algebra).
   Verdicts (`data/verdicts.tsv`): 80 agree, 2 dispute (family-algebra 05A18, reliability-polynomial
   62N05); no match strength judged wrong.
5. Applied with `--apply`: 80 facets raised to observed, evidence extended with this reading;
   2 left provisional with the dispute in the evidence. Only the facet lines changed (82 lines in
   44 files); every file re-parses. No code changed, so `inventory/vocabularies/msc2020/codes.tsv`
   needs no regeneration.
