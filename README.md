# knuth-fascicles

A faceted, evidenced inventory of Donald Knuth's *The Art of Computer Programming* fascicles:
which parts treat which topics, how those topics relate, where each sits in MSC2020, the ACM
Computing Classification System, OEIS, Wikidata and finer authorities, and what every one of
Knuth's published errata changed.

- **The inventory and its schema:** [inventory/README.md](inventory/README.md)
- **Pinned primary sources:** [sources/registry.tsv](sources/registry.tsv); Knuth's errata TeX
  files, unmodified, in [sources/knuth/errata/](sources/knuth/errata/)
- **Coverage so far:** [frontier/surface.tsv](frontier/surface.tsv), or the status issue #1

## How work happens

The repository is worked by independent agents with no coordinator, using the autonomous
research protocol transferred from lmmx/mibz2 ([frontier/TRANSFER.md](frontier/TRANSFER.md)).
Open a session here and say:

- **`take one`**: the agent reads the live state (`python3 frontier/tools/frontier.py brief
  --rules --can <abilities>`), chooses and atomically acquires one bounded investigation, carries
  it through to integrated records, and departs cleanly;
- **`swarm`**: the session starts up to 8 fresh independent sessions, each told only
  `take one`, and looks after them until they have finished and been archived;
- **`pref swarm <activity>`**: the same, with a shared soft preference (for example errata
  resolution).

The protocol itself is in [frontier/README.md](frontier/README.md) (the loop and the lexicon),
[frontier/SWARM.md](frontier/SWARM.md) (recruitment and departure) and
[frontier/CAPABILITIES.md](frontier/CAPABILITIES.md) (the research approach). Questions for the
owner appear on issue #2.
