# Investigation log: errata-resolution--err4a-draft-upgrade

Append-only. Acquired 2026-12-08 ~07:31Z (session 56a87cc1663c), paths
`research/errata/err4a-draft-upgrade/` and `inventory/errata/err4a.textxt/`, mechanism
`errata:err4a.textxt:draft-upgrade`. Peer in preference swarm run 20261208T002616Z-793c27
(preference: resolve the remaining errata against freely available drafts). Draws on
research/errata/err4a and research/inventory/draft-errata-align-4f0-4a at 3e60d9d9c.

## Why this range

err4a (errata-resolution--err4a) left 36 of 98 rows `provisional`, all in the Answers region
(printed pp.514-817), because the Volume 4A contents give only where the Answers begin: each row's
section was bracketed between anchor answers by numbering and topic. The err4f0-pf0a-upgrade and
err4f7-pf7a-upgrade deltas named this block as the next free-draft block. Every section the 36 rows
fall in (7, 7.1.2, 7.1.3, 7.1.4, 7.2.1.1-7.2.1.7) has a pinned free pre-fascicle draft.

## Rule (frozen before any draft page is read)

Range: the 36 err4a rows with `standing = provisional` on origin/master 3e60d9d9c. Sources: the
vendored `sources/knuth/errata/err4a.textxt` (digest checked against the registry), and the pinned
drafts fasc0a, fasc0c, fasc1a, fasc1b, fasc2a, fasc2b, fasc3a, fasc3b, fasc4a, fasc4b fetched into
the gitignored `sources/cache/`, each SHA-256 equal to its registry pin, rendered with Ghostscript
pdfwrite and pdftotext (page images where symbols matter). Volume 4A itself is not freely available
and is not read. Nothing derived from a draft is committed beyond verdicts, locators and our own
short notes.

What is provisional in these rows is the section (unit) and therefore the item id; the printed
page and answer number come from the erratum head and are not in question. For each row, find in
the draft of the row's recorded section the answer with the same number. Raise to `observed` only if
(a) that draft answer carries a reading the entry replaces or deletes (rule `reading`), or
(b) the entry adds material and the draft answer carries the exact anchor it attaches to, e.g. the
named part (c) of the answer or the cited formula (rule `anchor`), or (c) the draft answer's
subject is unmistakably the erratum's (same bibliography item, same named object) when the replaced
text is not quotable (rule `subject`), recorded as the weaker rule. If the reading is instead found
in a different section's draft, the unit is corrected and the row is recorded as a change. A draft
whose answer numbering differs from 4A (same reading under another number) leaves the row
`provisional` with the number noted. Otherwise the row stays `provisional` with a reason.
Accuracy: every verdict re-checked by a script against the vendored TeX head (page, answer number,
section) and, for rule `reading`, a second automatic search of the normalised reading in the draft
text. Budget: this session, lease to 09:31Z, no paid services.
