# person-identifiers (ontology-design)

Run 20261208T114446Z-aa76a5. Base: origin/master at the claim (see delta).

## Question

75 `attributed-to` / `named-after` relations in inventory/concepts/ target 66 `person:<slug>` ids
that no schema text defines, no registry resolves and the validator accepts only because any
`prefix:rest` string passes `RE_EXTERNAL`. Three `counts` relations target `oeis:A...` ids the same
way. Slug conventions are mixed (initials `a-a-markov`, full names `alan-turing`, middle initials
present or absent, one ad hoc disambiguator `vaclav-havel-mathematician`). Should these become a
documented, validated namespace with a person registry, and what id rule keeps existing ids valid?

## Frozen before reading (stop test, accuracy rule, budget)

- Range: every `person:` and `oeis:` target in inventory/ at the base commit (measured by
  tools/census.py; units, errata and exercise-semantics carry none).
- Registry: one row per person id, nothing invented. `label` is the name as the person is
  conventionally written (Wikidata's English label when an item is matched, otherwise the name as
  the cited source prints it). `wikidata` is a QID only when the item's label, description and
  birth/death years, fetched today from the Wikidata API, agree with the role and date the
  concept record's evidence cites (field and era; the cited year inside the person's lifetime);
  then `standing = observed`. Two plausible items, or an item whose statements do not settle the
  identity: `provisional` with the competing items named. No item found: `wikidata = unknown`.
- Ids: existing ids are never renamed (identifiers are stable; README "Identifiers"). A duplicate
  (two ids, one person) would be resolved by keeping both ids and pointing the later one at the
  earlier with `same_as`; expected none.
- Schema change adopted only if every existing record stays valid with no migration, the rule is
  written in inventory/README.md, and validate.py enforces it with tests.
- Budget: one session; 66 identity lookups. A lookup that does not settle in two queries goes
  `unknown`/`provisional`, not researched further.

## Attempt 1 (8 December 2026): census, identity lookups, schema

- Census (tools/census.py -> data/census.tsv): 78 prefixed targets, all in concept relations:
  75 `person:` (66 distinct ids; 73 `attributed-to`, 2 `named-after`) and 3 `oeis:` (`counts`).
  Units, errata and exercise semantics carry none. Every `attributed-to`/`named-after` targets a
  person and no other relation does, so a typing rule invalidates nothing. No duplicate person
  was found (each person has one id), but the conventions differ: 37 ids begin with a spelled given
  name, 26 with an initial, 2 are single names (pingala, kedara), and one carries an ad hoc
  disambiguator (vaclav-havel-mathematician); counted from the id strings.
- Lookups: the Wikidata action API (wbsearchentities) answered 429 from the first request, and the
  SPARQL endpoint was "aggressively rate-limiting to 1 req / min" during an outage, so the lookup
  became two batched SPARQL queries (tools/sparql.py): exact English label or alias, humans only,
  with description and birth/death years. Round 1 (data/queries.tsv -> data/candidates.tsv) used
  the name the record's evidence implies; round 2 (data/queries-2.tsv -> data/candidates-2.tsv)
  tried one alternative spelling for the 15 that round 1 left unsettled. Budget kept: two queries
  per person.
- Judgement (data/decisions.tsv, the frozen rule applied): 51 observed, 5 provisional (c-m-fortuin,
  c-mcdiarmid, f-eggenberger: the only item has no field or no dates; pingala: an undescribed item;
  r-connelly: a second undescribed same-name item), 10 unknown (charles-pierre-tremaux,
  dmitriy-n-zhuk (two undescribed candidates), h-hitotumatu, k-noshita, kedara, m-nishino,
  pang-c-chen, r-p-savage, thomas-j-schaefer, vaclav-havel-mathematician). No QID is shared by two
  ids, so the registry confirms there is no duplicate person.
- Exact-label matching misses items whose label differs (Trémaux, Hitotumatu, Schaefer, Havel
  probably have items under other spellings); the action API's fuzzy search would likely settle
  several. They stay `unknown`, which the rule permits, and are a cheap next lookup.
- Schema (inventory/README.md): identifier rows for `person:` and `oeis:`; "People" section with
  the registry form, id rule (existing ids never respelled; look up before minting; collision gets
  a distinguishing word), QID standing rule, export note; relation rows say only
  `attributed-to`/`named-after` take a person and `counts` may take `oeis:`. Concept example gains
  a real attribution (dancing links to Hitotumatu, pf5c p.59).
- Validator: rules `person` (registry rows; relation typing) and `person-ref` (unregistered
  person); `concept-ref` now rejects any other `scheme:value` (before, every prefixed string
  passed). 7 new fixtures; test_validate.py OK; validate.py 0 problems, no baseline rows; no
  record migrated.

Stop test: met. Every existing record valid without migration; rule in inventory/README.md;
enforced by validate.py with tests.
