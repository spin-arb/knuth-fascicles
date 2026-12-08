# The inventory: a faceted map of TAOCP's fascicles

This directory is the shared product: which parts of *The Art of Computer Programming* treat which
things, how those things relate, where each sits in the established classifications, and what every
one of Knuth's errata changed. It is written as plain, reviewable records (TOML and TSV), so the
first phase of the project is knowledge work, not software. Every format here is designed so that
later software (validation, export to RDF/SKOS/JSON-LD, search, prerequisite graphs) can consume it
without a migration.

The record formats below are the **current schema**. Changing them is ordinary work in the
`ontology-design` programme (`frontier/claims/ontology-design.toml`): propose, use, and integrate,
keeping old records readable or migrating them in the same contribution.

## Why faceted, and why a custom layer

No single classification is fine enough. MSC2020 classifies research *subjects*: dancing links,
Algorithm X, the exact cover problem and Knuth's "dancing cells" all fall under 68R05
(combinatorics in computer science) or 05B40 (packing and covering). ACM CCS 2012 places them under
"Mathematics of computing → Combinatorics" and "Theory of computation → Design and analysis of
algorithms". Wikipedia and Wikidata cover the famous concepts and miss most of Knuth's own (the
"Gray stream", "dancing cells", "Algorithm 7.2.2.1C's color controls", individual exercises that
are research results in their own right). OEIS indexes integer sequences, and TAOCP is one of its
most-cited books, but only for the counting side of the material.

So the inventory has three layers, and an assertion always says which layer it belongs to:

1. **Locators** (`units/`): Knuth's own structure. Work, section, page span per edition and
   printing, named algorithms, programs, theorems, exercises, figures, tables. Exact and
   checkable against the source. These are facts about the text.
2. **Concepts** (`concepts/`): the custom semantic layer. One record per algorithm, data
   structure, problem, mathematical object, theorem, technique, notation, machine or program,
   with typed relations to other concepts and to the locators where it is defined and used.
3. **Facets** (inside concept records, and `vocabularies/`): mappings to external
   vocabularies (MSC2020, ACM CCS 2012, OEIS, Wikidata, Wikipedia, nLab, MathWorld, zbMATH,
   NIST DADS, Knuth's own programs page). These are *mappings with evidence and a match
   strength*, never bare tags.

The errata (`errata/`) form a fourth, cross-cutting record set: every dated change Knuth has
published, located in the units and linked to the concepts it affects.

## Identifiers

Identifiers are lowercase, stable and never reused. A renamed concept keeps its id and gains an
alias; a merged concept leaves its record with `merged_into`.

| thing | id form | examples |
|---|---|---|
| work | `v1`, `v1f1`, `v2`, `v3`, `v4a`, `v4b`, `v4f0` … `v4f7`, `pf8a`, `pf9b` | `v4f5` = Volume 4 Fascicle 5 (2019) |
| unit (section) | `<work>:<section>` | `v4f5:7.2.2.1`, `v4b:7.2.2.1`, `v1f1:1.3.1´` (MMIX's primed sections) |
| item in a unit | `<unit>:alg-<L>`, `:prog-<L>`, `:thm-<L>`, `:lemma-<L>`, `:cor-<L>`, `:ex-<n>`, `:ans-<n>`, `:fig-<n>`, `:table-<n>`, `:eq-<n>`; also Knuth's lettered `:def-<L>`, `:law-<L>`, `:sub-<L>` (subroutine), `:corout-<L>` (coroutine) | `v4b:7.2.2.1:alg-X` (Algorithm X), `v4b:7.2.2.1:ex-12` |
| page | `<work>:p<page>[:l<line>]` (roman numerals as printed) | `v4f7:p23:l-11` (11th line from the bottom) |
| concept | kebab-case noun phrase | `dancing-links`, `exact-cover-problem`, `algorithm-7-2-2-1x` |
| erratum | `<errata-source>:<n>` (ordinal in file order) plus its printed key | `err4f7.textxt:57` = `4f7.23 line -11 (26.01.31)` |
| person | `person:<kebab-case name>`, a row in `vocabularies/people/people.tsv` (see People) | `person:robert-e-tarjan`, `person:pingala` |
| OEIS sequence | `oeis:A<6 digits>`, as a `counts` target when no sequence concept is recorded | `oeis:A000170` |

Knuth's own names are primary keys wherever he gives them: "Algorithm 7.2.2.1X" is
`algorithm-7-2-2-1x` with label "Algorithm X (exact cover via dancing links)". A fascicle section
and the corresponding hardcover section are **different units** joined by an `incorporated_into`
relation (Fascicles 0–4 became Volume 4A in 2011, 5–6 became 4B in 2022, 7 is the start of 4C),
because pages, exercise numbers and wording changed between them, and errata are keyed to one or
the other. A pre-fascicle draft is a third unit, one stage earlier (see Lineage, below).

## Unit records: `units/<work>/<section>.toml`

```toml
id = "v4f5:7.2.2.1"
work = "v4f5"
section = "7.2.2.1"
title = "Dancing links"
parent = "v4f5:7.2.2"
pages = "64-158"                 # as printed in this work; "unknown" until established
editions = ["v4f5 2019 1st printing"]
incorporated_into = "v4b:7.2.2.1"
algorithms = [                    # Knuth's named items, in order
  { id = "v4f5:7.2.2.1:alg-X", label = "Exact cover via dancing links", page = "unknown" },
]
programs = []                     # MMIX programs ({ id = ... }), and CWEB programs on Knuth's site
                                  # ({ program = "DLX1", url_path = ... }, no in-text letter)
theorems = []
exercises = { count = "unknown", ranges = [] }
defines = ["dancing-links", "algorithm-7-2-2-1x"]   # concepts introduced or defined here
uses = ["doubly-linked-list", "backtracking"]       # concepts relied on, not defined
cross_refs = ["v4f5:7.2.2"]       # Knuth's own "see Section ..." references: a locator, or as
                                  # printed ("section 7.2.1.6", "exercise 4.1-31") when the
                                  # target edition is not determined
standing = "observed"             # observed | provisional | conjecture | unknown (see below)
evidence = ["sources/registry.tsv:err4f5.textxt", "pf-text-or-owned-copy:locator"]
notes = """Own words, a few sentences at most."""
```

A unit's `defines` and `uses` are the inverse of the concept records' `defined_in` and
`occurs_in`: a concept whose `defined_in` names the unit (or an item in it) is in its `defines`,
one whose `occurs_in` but not `defined_in` names it is in its `uses`, and every entry naming a
concept record is backed that way. The validator's `inverse` rule enforces this; after adding or
moving a locator, `python3 -I research/inventory/unit-concept-backfill/tools/backfill.py --write`
derives the other side (decided 8 December 2026; research/inventory/unit-concept-backfill/).

### Lineage: draft, printed fascicle, hardcover

The same section can have up to three unit records, one per stage: a pre-fascicle draft (`pf*`),
a printed fascicle (`v4f*`, `v1f1`) and a hardcover volume (`v1`, `v2`, `v3`, `v4a`, `v4b`).

- `incorporated_into` names the section's **immediate next published stage**: a draft names the
  printed fascicle unit that published it (`pf5c:7.2.2.1` → `v4f5:7.2.2.1`), a printed fascicle
  unit names the hardcover unit (`v4f5:7.2.2.1` → `v4b:7.2.2.1`). A draft names a hardcover unit
  directly only when no printed fascicle carried the section. A work record names a work.
- Its value is a unit locator, or one of three words that are not interchangeable:
  `"none"` on every unit of a hardcover volume, the last stage the inventory models;
  `"pending"` when Knuth has announced the later stage but not published it, with the pinned
  source in a trailing comment (taocp.html's outline of the remaining subvolumes, its "MMIX will
  also take the place of MIX in all subsequent editions"); `"unknown"` when not established (for
  example a fascicle's preface or index, which no hardcover section reprints as such).
- `draft_predecessor` (on a printed fascicle unit: its draft) and `fascicle_predecessor` (on a
  hardcover unit: its printed fascicle unit) are optional inverses of `incorporated_into`;
  where present, the unit they name must name this unit back.
- `aligned_from` (optional) names the pre-fascicle unit whose pagination this record's page and
  item locators were derived from. It is method provenance, not lineage, and may skip a stage
  (`v4a:7.1.1` is aligned from `pf0b:7.1.1` through `v4f0:7.1.1`).

The validator's `lineage` rule enforces the value set, the hardcover `"none"`, the inverses and
`aligned_from`. Decided 8 December 2026 (research/ontology/unit-lineage/): 225 records migrated
in the same change: `""` (v1-v3) and `"unknown"` (v4a, v4b) became `"none"` (185 records); 15 drafts that
skipped their printed fascicle or said `"unknown"` although the printed unit names them
(pf0b-pf4b, pf7a's two excerpts) now name the printed unit; v4f2:7.2 and v4f2:7.2.1 name their
v4a units; 23 records of v4f7, v1f1 and pf8a-pf14a (their work records included) became `"pending"`. Migrated locator and `"pending"` lines say what they were (locators keep
their earlier basis); research/ontology/unit-lineage/data/migration.tsv lists every old and new
line. `""` is retired.

### Located exercises: `units/<work>/<section>.exercises.tsv`

One row per exercise as located in the work: `item`, `n`, `page`, `answer_page`, `standing`,
`evidence` are always present; tables built from a readable draft also carry `rating` (as printed,
e.g. `HM46`), `level` (its number), `recommended` (Knuth's ▸ mark), and, for drafts with a
preface, the three columns below. Published-fascicle tables aligned to a draft add `draft_item`,
`fascicle_item`, `fascicle_page` and basis columns instead. Three columns are derived, and mean
only what follows (decided 8 December 2026 from the records' own disagreements;
research/ontology/exercise-preface-lists/):

- `research_level`: a function of the printed rating and nothing else, following Knuth's scale
  (40-45 a term project, 46 and above a research problem): `true` for 46 or more, `project` for
  40-45, `false` below 40, `unknown` when the rating is unknown, and `placeholder` for a dummy
  exercise (such as 999) that the draft prints only to hold a place. It does not say a problem is
  still open.
- `knuth_lists`: the lists in the draft's **preface** that name this exercise, as `;`-separated
  tokens `name[(scope)][:people]`, empty when no list names it. Names: `research-problem` (in the
  list of exercises Knuth classes as research problems), `research-topic` (suggests further
  research topics), `unsolved-unrated` (stated to be unsolved although rated below 46),
  `unsolved-in-answer` (the answer mentions or poses further unsolved questions),
  `historical-question-in-answer` (the answer poses historical questions Knuth could not resolve),
  `attribution-wanted` (Knuth asks who deserves credit for the ideas), `credited-unpublished`
  (credited to someone's unpublished work) and `unpublished-cited-in-answer` (the answer cites
  someone's unpublished work). `scope` is the printed part letters (`b,c,d`), `answer` when the
  preface names the answer or a remark in it rather than the exercise, or another printed
  qualifier in kebab-case (`solution-2`); `people` is surnames as printed, `+`-joined. Many
  prefaces end a list with an ellipsis, so absence from a list is not evidence of anything.
- `open_markers`: words such as "unknown", "conjecture", "unsolved" or "open" found in the
  exercise or its answer, with where they were found. They are **leads for a reader, not
  assertions** that a question is open: in pf8a four of the five markers on exercises rated below
  40 refer to something else (open knight's tours, minima the answer's census determines, Tait's
  refuted conjecture, a conjecture of Knuth's that the answer itself refutes). An open-question
  status is a reading judgement and belongs in the exercise-semantics `task` (`open`) and
  `result`.

Unit records' `exercises.research_level` lists give each entry's rating in brackets
(`"52 [40]"`); some include ratings of 40-45, so read the bracket, not membership. They stay
valid unchanged.

### Exercise semantics: `units/<work>/<section>.exercise-semantics.tsv` (optional)

The located table `<section>.exercises.tsv` says where each exercise and answer is; this optional
sidecar says what each one is *about*. One row per located exercise (same `item`), so the located
rows stay untouched and the semantic layer carries its own standing. A section without the
sidecar is not yet semantically inventoried; nothing else changes. Header:

```
item	task	problem	result	links	attribution	errata	at	standing	evidence
```

- `task`: what the exercise asks, comma-separated from `prove`, `derive` (a formula, generating
  function or identity), `compute` (a specific value), `estimate` (asymptotics), `design` (an
  algorithm), `analyse` (an algorithm's cost), `construct` (a bijection or object),
  `characterise`, `decide` (true or false), `open` (a research problem);
- `problem` / `result`: the question and what the answer establishes, in our own words with
  formulas and values stated as facts (the same rule as `content`: never a transcription).
  `result = unknown` where no answer is printed; a result the source states incorrectly is given
  correctly with the erratum or check that establishes it;
- `links`: `rel:target` pairs separated by `; `. Relations: `concerns` (the object or problem the
  exercise is about), `uses` (a concept, result or item the answer relies on), `establishes` (a
  result the exercise proves or completes), `extends` (it generalises the target), `refers` (a
  plain cross-reference). A target is a concept id; `term:<kebab-case>` for a named notion with no
  concept record yet (so the sidecars also rank which concepts are missing); an item locator of the
  same unit (`pf3b:7.2.1.4:ex-3`, `:eq-20`, `:fig-32`); or `printed:<reference as printed>`. A
  leading `~` marks the link as a reading judgement (`provisional`); unmarked links are read in
  the cited pages;
- `attribution`: people and years the exercise or answer credits, or `none`;
- `errata`: ids of erratum rows (`err4f3.textxt:161`) whose heads name this exercise or its answer
  in the corresponding printed fascicle, or `none`; for a pre-fascicle this correspondence rests on
  the draft-to-print page alignment and is provisional unless the row's `result` says it was
  checked;
- `at`: `<work>:p<page>` of the exercise, then `; answer <work>:p<page>` when one is printed;
- `standing` / `evidence`: as for every record.

## Concept records: `concepts/<id>.toml`

```toml
id = "dancing-links"
label = "Dancing links"
aliases = ["DLX", "Knuth's dancing links technique"]
type = "technique"           # algorithm | data-structure | problem | mathematical-object |
                             # theorem | technique | notation | sequence | machine | program |
                             # puzzle | historical-note
summary = """One or two sentences in our own words."""
defined_in = ["v4f5:7.2.2.1"]
occurs_in = ["v4b:7.2.2.1", "v4f7:7.2.2.3"]
relations = [
  { rel = "implements", to = "reversible-deletion", standing = "observed", evidence = "v4b:7.2.2.1" },
  { rel = "applied-to", to = "exact-cover-problem", standing = "observed", evidence = "v4b:7.2.2.1" },
  { rel = "attributed-to", to = "person:h-hitotumatu", standing = "observed", evidence = "pf5c:7.2.2.1 p.59" },
]
facets = [
  { scheme = "msc2020", code = "68R05", match = "broadMatch", standing = "provisional", evidence = "classification judgement" },
  { scheme = "msc2020", code = "68P05", match = "relatedMatch", standing = "provisional", evidence = "classification judgement" },
  { scheme = "acm-ccs-2012", code = "<CCS concept id>", match = "broadMatch", standing = "unknown", evidence = "look up in the pinned CCS SKOS file" },
  { scheme = "wikidata", code = "<QID>", match = "exactMatch", standing = "unknown", evidence = "look up; Wikidata also carries MSC (P3285), OEIS (P829) and ACM CCS (P2179) crosswalk properties, to verify" },
  { scheme = "wikipedia", code = "en:Dancing_Links", match = "exactMatch", standing = "provisional", evidence = "" },
]
merged_into = ""
```

(68R05 is MSC2020's "Combinatorics in computer science" and 68P05 its "Data structures"; the
example's other codes are placeholders. Verify every code against its pinned authority before
recording it as `observed`.)

### Content: the concept's mathematics, condensed (optional)

A `summary` says what a concept is; it cannot carry what a reader needs to *use* it. An optional
`content` array holds the concept's located mathematical content as separately evidenced
statements, so that the record is locally intelligible and operative: the exact contract of an
algorithm, its invariants and assumptions, the formula a theorem gives and the conditions under
which it holds, the measured costs and counts Knuth reports, the constructions and limitations,
each with its own page. Records without `content` stay valid.

```toml
content = [
  { kind = "theorem", text = "E[S] = C(), where S = c() + D1(c(X1) + D2(c(X1X2) + ...)) along one uniformly random root-to-leaf path and Dk are the branching degrees met.", at = "pf5b:p20", standing = "observed", evidence = "sources/registry.tsv:fasc5b.ps.gz p.20 (Theorem E)" },
]
```

| `kind` | holds |
|---|---|
| `definition` | what the concept is, with its notation |
| `contract` | an algorithm's input, output and guarantee (what it visits or computes) |
| `method` | how it works, as an outline in our own words (never a transcription of the steps) |
| `invariant` | a condition that holds at a named point of an algorithm |
| `formula` | an identity, recurrence or encoding |
| `theorem` | a proved statement, with its hypotheses |
| `proof` | the idea of a proof, in a sentence or two |
| `assumption` | a condition the method or result depends on |
| `cost` | running time, memory or mems reported or derived in the source |
| `data` | a computed value, count or table reported in the source |
| `construction` | a way of building an object or encoding a problem |
| `example` | a worked instance used in the text |
| `limitation` | where the method or estimate fails or misleads |
| `history` | who, when and where, from the historical notes |

`text` is our own wording plus mathematical notation (plain text, `x1...xl` for subscripts);
formulas and numbers are facts and may be stated exactly, but prose, steps and exercises are never
transcribed. `at` is a page locator in the unit's work (`<work>:p<page>`); `standing` and
`evidence` follow the rules below. Items that belong to another concept (a theorem used by an
algorithm) go in that concept's record and are linked by a relation, not repeated.

### Relations: the custom vocabulary

Relations are directed, typed and individually evidenced. Keep the vocabulary small; extend it in
the `ontology-design` programme when a real distinction is being lost.

| relation | from → to | meaning |
|---|---|---|
| `defines` / `uses` | unit → concept | introduced or defined here / relied on here |
| `requires` | concept → concept | understanding A needs B (prerequisite) |
| `generalises` / `specialises` | concept → concept | A is a strict generalisation of B |
| `variant-of` | algorithm → algorithm | same problem, materially changed method (Algorithm C is a variant of X) |
| `implements` | algorithm/program → technique or data structure | uses the technique as its mechanism |
| `solves` | algorithm → problem | computes the problem's answer |
| `applied-to` | technique → problem | the technique is used on the problem |
| `reduces-to` | problem → problem | an encoding of A as B is given (SAT encodings in 7.2.2.2) |
| `proves` | theorem → statement concept | the theorem establishes the statement |
| `analyses` | unit/theorem → algorithm | running time, memory or behaviour analysis |
| `counts` | concept → sequence concept or `oeis:` id | the sequence enumerates instances of the concept |
| `exemplifies` | puzzle/example → concept | an instance used to teach the concept |
| `attributed-to` / `named-after` | concept → `person:` id | history and naming, from Knuth's historical notes; only these two relations take a person |
| `incorporated-into` | unit → unit | a section's next published stage: draft to printed fascicle, fascicle to hardcover (Lineage) |
| `corrects` | erratum → unit item | the erratum changes that item (see errata) |

External mappings use the **SKOS mapping properties** (`exactMatch`, `closeMatch`, `broadMatch`,
`narrowMatch`, `relatedMatch`) as their `match`, so the inventory never claims that an MSC code *is*
a concept: "dancing links `broadMatch` MSC 68R05" says the MSC class is broader. This is what lets
hundreds of distinct concepts share one MSC code without information loss, and it exports directly
to SKOS.

### Standing: what kind of assertion this is

Every record and every relation or facet carries `standing`, the frontier's distinction applied to
knowledge:

- `observed`: read in a pinned primary source (Knuth's text or errata, the authority's own file
  for an external code), with the locator in `evidence`;
- `provisional`: a classification judgement or secondary source not yet checked by a second
  reader;
- `conjecture`: plausible, unverified (for example a guessed page from a neighbouring erratum);
- `unknown`: explicitly not established. Unknown is never "none".

A second participant may raise `provisional` to `observed` only by checking the primary source,
and records who did so in its delta, not in the record.

**A placement readers reject is withdrawn, not kept with a weaker standing.** There is no
`withdrawn` or `rejected` standing: an export consumer reading `provisional` would still take the
placement as a candidate. When two readers, in separate readings, each judge a facet's code outside
the concept's subject (no SKOS match holds, `relatedMatch` included, against the authority's own
label and scope note and the record's located content), the participant settling it removes the
facet from `facets`. Before removing it, the investigation that withdraws it copies the facet line
verbatim, with the reason, into its own append-only record (a `withdrawals.tsv`), and its delta
names each withdrawal, so the history lives with the other evidence rather than in the export.
One reader's objection is not enough: the facet stays `provisional` with the objection in its
evidence. An objection that a later reader answers on the merits (for example a containment
objection against a `relatedMatch`, which asserts only association) is recorded and the facet
kept. A correction to another code or match is an ordinary edit with the replacement read in the
pinned authority. Re-adding a withdrawn placement needs a new reading that answers the recorded
objection and cites the withdrawal. First applied by `research/crosswalk/contested-placements/`
(8 December 2026).

### People: `vocabularies/people/people.tsv`

People are not concepts: they have no locators, content or facets, only an identity that the
historical notes credit. A relation names one as `person:<id>`, and every such id has exactly one
row in the person registry:

```
id	label	wikidata	standing	evidence
person:robert-e-tarjan	Robert Tarjan	Q92638	observed	Wikidata Q92638 read 2026-12-08: computer scientist b.1948
```

- `id`: `person:` plus a kebab-case ASCII form of the name as the citing source prints it, with
  initials where the source gives only initials (`person:j-l-doob`, `person:alan-turing`). Ids are
  stable like every other id: an existing id is never respelled to match a later convention.
  Before minting one, look for the person in the registry (by name and QID); a new person whose
  form collides with an existing id gets a distinguishing word read from the sources (an existing
  example is `person:vaclav-havel-mathematician`).
- `label`: the name as conventionally written, with diacritics: Wikidata's English label or alias
  when an item is matched, otherwise the name as the citing source prints it.
- `wikidata` and `standing`: the person's Wikidata item and the standing of that identification.
  `observed` when the item's label, description and birth/death years, read from Wikidata, agree
  with the field and date the citing record gives; `provisional` when one item fits but its
  statements do not settle it; `unknown` (with `wikidata = unknown`) when no item is found or two
  remain, naming the candidates in `evidence`. A QID identifies one row only, so a duplicate
  person shows up as a repeated QID.
- `evidence`: what was read, when, and where the lookup is recorded.

The registry exports as `foaf:Person` (or `schema:Person`) resources with `owl:sameAs` to the
Wikidata entity for observed rows. The validator's `person` and `person-ref` rules enforce the
form, that every `person:` target has a row, and that only `attributed-to` and `named-after` take
one. Introduced by `research/ontology/person-identifiers/` (8 December 2026) for the 66 person ids
already in concept records; no record changed.

## Errata records: `errata/<errata-source>/<page-range>.tsv`

Knuth's errata TeX files (`sources/knuth/errata/*.textxt`, vendored unmodified, as their headers
permit) mark four kinds of change:

| macro | Knuth's meaning | our `kind` |
|---|---|---|
| `\bugonpage` | correction of an error (a paid bug) | `bug` |
| `\amendpage` | new material for future editions | `amendment` |
| `\improvepage` | lesser amelioration (absent from the printed list) | `improvement` |
| `\planforpage` | the author's "half-baked intentions" | `plan` |

Each entry starts `\<macro> <work>.<page> <location> (<yy.mm.dd>)`, for example
`\bugonpage 4f7.23 line $-11$ (26.01.31)`. The date is when Knuth was first told (the effective
date of the reward cheque); two-digit years before about 60 are 20xx. The first entry of each file
is a worked example on page 0.666 (dated 76.07.04): it is not an erratum.

One TSV row per entry, header:

```
id	printed_key	kind	date	work	page	location	unit	item	nature	concepts	incorporated	standing	summary
```

- `id`: `<file>:<ordinal>`; `printed_key`: the entry's own head line, verbatim;
- `unit` / `item`: the located section and item (`v4f7:7.2.2.3:ex-41`), or `unknown`;
- `nature`: what changed, from a small vocabulary refined in `errata-resolution`:
  `typo`, `math`, `algorithm`, `program`, `exercise`, `answer`, `new-exercise`, `history`,
  `bibliography`, `index`, `cross-ref`, `notation`, `wording`, `figure`, `table`, `new-text`;
- `concepts`: concept ids it affects (comma-separated);
- `incorporated`: where the change landed if known (`v4b 1st printing`, `later printing`,
  `pending`, `unknown`); fascicle errata 0–4 were folded into Volume 4A and 5–6 into 4B;
- `summary`: what the change does, in our own words, one sentence. Short fragments of Knuth's
  wording are fine where the change cannot otherwise be identified; never transcribe the entry.

**Resolved** means: located (unit and item, or a stated reason it cannot be), classified (kind and
nature), linked (concepts, or explicitly none) and summarised, with `standing = observed` for the
location. A second reader's check upgrades a page range's rows; the delta says which rows.

## Copyright and sources

`sources/registry.tsv` pins every primary source by URL, size, SHA-256, server `Last-Modified` and
retrieval date. Knuth's errata TeX files state that they "may be freely copied provided that no
modifications are made", so they are vendored unmodified in `sources/knuth/errata/` and must never
be edited. The fascicles and volumes themselves are copyrighted books: records hold locators,
names, our own short summaries and brief quotations where needed for identification, never
transcriptions of text, exercises or answers. Pre-fascicle PostScript and the PostScript errata
lists are pinned, not vendored: fetch them into the gitignored `sources/cache/` and check the
digest. A source whose live digest no longer matches its pin is newer material (Knuth updates the
live errata files), not an error: pin the new version as a new row, keep the old one, and re-check
records that relied on it.

## Mechanical validation

`python3 software/validate/validate.py` checks every record here against this schema (parsing,
required fields, closed vocabularies, id/path agreement, locator forms, and references to unit and
concept records) and fails on any problem not listed in `software/validate/baseline.tsv`, the
known debt in integrated records. Run it before integrating records; CI runs it on every PR (the `inventory` check).
When this schema changes, change the validator and its tests with it.

## Layout

```
inventory/
  README.md            this schema
  units/<work>/        one TOML per section (and work-level records <work>/_work.toml)
  concepts/            one TOML per concept
  errata/<source>/     TSV rows per page range of one errata source
  vocabularies/        pinned extracts and notes for MSC2020, ACM CCS 2012, OEIS, ...;
                       people/people.tsv, the person registry
sources/
  registry.tsv         pinned primary sources
  knuth/errata/        Knuth's errata TeX files, unmodified
  cache/               fetched, digest-checked, gitignored
research/<programme>/<investigation>/   each investigation's own working record and findings.tsv
```

`inventory/units/`, `inventory/concepts/`, `inventory/errata/` and `inventory/vocabularies/` are the
programmes' canonical shared paths: an investigation reserves a specific file or subdirectory there
by declaring it with `--path` (`frontier/CAPABILITIES.md`), so two participants never write the same
record at once.
