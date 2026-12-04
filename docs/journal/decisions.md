# Owner decisions, verbatim

Each entry records an owner decision that authorises, narrows or changes policy (RULES A4, E2):
the words quoted verbatim, when they were observed, and what they change. Newest last.

## 2026-12-04: transfer the mibz2 swarm protocol; the inventory destination

Observed in an owner session with Louis, 4 December 2026. Quoted: "We must mine Knuth's fascicles
into a form that will make it maximally useful." "Transfer the swarm protocol in use for the mibz2
repo. I do not want to have to point to the mibz2 repo to use the swarm protocol it describes."
"The goal here is to populate a full inventory of the fascicles and to resolve all the errata which
he has painstakingly produced." "I would want this in a mathematical index like an ontology ... I
also want to use mathematical indexes like MSC 2020." "maybe OEIS would be a relevant one too".
"we will start without doing any software, it will be entirely knowledge work at first ... but we
will retain the capacity".

Applied: frontier/TRANSFER.md, frontier/CAPABILITIES.md, inventory/README.md, the programme claims.

## 2026-12-04: freely available sources; plain decision wording

Observed in the same session. Quoted: "tell the agents to use freely available source copies and
idk what \"spending envelope\" means, do not write needs decision in jargon".

Applied: agents work from freely and legitimately available copies (frontier/CAPABILITIES.md,
"Use freely available source copies"); no owner-held copy is requested. Every `needs_louis`
text is written as a plain question with the consequence of each answer and a recommendation
(frontier/README.md, "Asking Louis").

## 2026-12-04: swarm size 8

Observed in the same session. Quoted: "yes 8 is fine, we might increase but it depends on the
harness. dont ask silly questions like that".

Applied: `swarm_size = 8` and `claude_swarm_size = 8` in frontier/swarm.toml; no owner question is
open. Flux and pulse stay off until Louis explicitly runs them.
