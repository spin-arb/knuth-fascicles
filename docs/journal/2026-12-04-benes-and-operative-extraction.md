# Beneš networks and operative mathematical extraction

4 December 2026 — conversation record and proposed direction for the inventory. The preceding discussion is preserved in prose below, with interactive illustrations represented by text and diagrams, and the malformed rendering of the input-pair example corrected. The final section is a new proposal, not an amendment to the swarm protocol or an assertion that a new acceptance gate is already in force.

## Owner's question

> Ok that all seems cool, so let's take benes networks for example  what does the knuth repo give us about this exactly? Does it just outline the concept or does it actually record the specific proposed computation route and algorithmic definition etc sufficient for an agent to follow or does it just sort of tell the agent such an algo exists

## Assessment of the records

The Beneš network is a very good test case. Having read its actual record, I would say **it records the constructive mathematical principle, but not quite a complete, independently executable algorithm.**

There is substantially more than an outline, but there is still some intellectual work left to the reader.

### 1. Recursive construction

The [permutation-network.toml](../../inventory/concepts/permutation-network.toml) record contains three substantive mathematical statements.

It defines P(2n) as a network consisting of an initial column of n two-element switches, two independent copies of the smaller network P(n), and a final column of n switches.

```mermaid
flowchart LR
    I[Input pairs] --> F[First switch column]
    F --> U["Upper P(n)"]
    F --> L["Lower P(n)"]
    U --> T[Last switch column]
    L --> T
    T --> O[Output pairs]
```

This is sufficient for an agent to understand the topology and construct the recursive network.

### 2. The actual routing method

The relevant passage from the repository record (excluding the concluding worked-example locator):

> Routing (pp.14-15): build the multigraph whose vertices are input pairs {ab, cd, ...} and output pairs {AB, CD, ...}, with an edge when an input pair and an output pair share an element; every vertex has degree 2 and edges alternate lower/upper case, so it is a union of disjoint even cycles (double bonds allowed). Choosing one crossbar setting on a cycle forces the rest; k cycles give 2^k settings of the outer columns; recurse into the inner P(n).

This is important. It doesn't merely say that a routing algorithm exists. It identifies the mathematical mechanism by which the routing is determined.

An agent could infer the following procedure from that description:

1. Construct the bipartite multigraph from the desired permutation.
2. Identify its disjoint even cycles.
3. Alternately colour the edges of each cycle.
4. Use the colours to determine the outer switch settings.
5. Derive the two smaller permutations.
6. Recursively route each smaller permutation.

That six-step formulation is an expansion of the recorded method, not something explicitly present in the repository. Each input and output pair has exactly one connection through each subnetwork. Parallel edges must be retained as distinct edges.

### 3. The computational result

The companion [bit-permutation-by-delta-swaps.toml](../../inventory/concepts/bit-permutation-by-delta-swaps.toml) records how the network becomes an actual machine-word computation.

For 64 bits, the swap distances are:

`1, 2, 4, 8, 16, 32, 16, 8, 4, 2, 1`

Eleven delta-swap stages, each with a permutation-specific mask. Each stage can then be evaluated with the precise bitwise formula already stored in the [delta-swap record](../../inventory/concepts/delta-swap.toml):

```text
y = (x XOR (x >> delta)) AND theta
x = x XOR y XOR (y << delta)
```

### What is missing, exactly?

| Knowledge | Recorded? |
|---|---|
| Network topology | Yes |
| Recursive decomposition | Yes |
| Mathematical routing mechanism | Yes |
| Why the routing exists | Yes, proof idea |
| Exact bitwise execution formula | Yes |
| Complexity in number of stages | Yes |
| Worked example permutation | Partial |
| Complete switch settings for that example | No |
| Explicit recursive routing pseudocode | No |
| Exact derivation of the masks | Partial |
| Reference implementation | No, in these records |
| Independently verified test vectors | No, in these records |

This is an assessment of the cited concept records, not an exhaustive search for implementations elsewhere.

### The critical distinction for an agent

There are really three levels of mathematical knowledge inventorying here.

1. **Existential knowledge:** A Beneš network can realise any permutation. The agent knows what to investigate.
2. **Constructive knowledge (current record):** Build a recursive network and route it using alternating cycles of the pairing multigraph. The agent knows how to approach the construction.
3. **Operative knowledge:** Given a permutation, follow an unambiguous procedure to obtain its masks and evaluate it, with a worked example against which to check the result. The agent can use the mathematics without reconstructing the algorithm.

A capable agent could probably implement a Beneš network from the current collection of records. But it would still have to make decisions about indexing conventions, permutation direction, the recursive base case and switch-to-mask conversion.

Those decisions represent precisely the intellectual expenditure that condensation should remove.

**We should aim for level three.** Not necessarily by writing software implementations of every algorithm, but by recording sufficiently complete mathematical constructions, pseudocode, inputs, outputs, invariants and worked examples wherever the source supplies them.

That would remain knowledge inventorying rather than original research, while substantially increasing the usefulness of the library to mibz2 and other future projects.

## Owner's subsequent direction

> Please can you record this in the journal by direct commit to master
>
> Then i want to establish a principle for mining the material such that we make this real somehow. I am not sure how to ask or rather how to set up standing instructions and pressure that brings agents to situations where they will extract more than just surface description and more along the line of the actual guts and core matter of the algorithmic prose

## Proposed principle: extract the operative mathematical content

The unit of extraction is not the named item, nor the paragraph, nor the tag: it is the mathematical operation, construction, result or distinction that becomes available to a subsequent reader. A locator identifies where the knowledge lives; a summary identifies what it concerns; a condensed record makes its relevant mathematical power locally accessible.

**Preserve the means, not merely the existence, of a mathematical result.** Where the accessible source supplies a construction, retain enough of its mathematical substance, in original wording and notation, for a competent reader to carry it out, reason about it, or establish precisely why it is not applicable. For nonconstructive results retain the exact hypotheses, conclusion, scope and salient proof mechanism instead; do not force an algorithmic form onto everything.

A reader should not have to rediscover the missing bridge between the recorded statement and its use. In the Beneš example the bridge runs from the desired permutation to the pairing graph, alternating edge assignment, outer switches, two induced subpermutations, recursive base case and final masks. Preserve the bridge, not a transcription of the author's exposition. Separate faithful source facts from editorial reconstructions and independently checked derived consequences, with exact locators and standing. If the source is unavailable or underspecified, name the missing bridge instead of inventing it.

### How pressure should arise

The existing schema already supports contract, method, invariant, formula, theorem, proof, assumption, cost, construction, example and limitation. The issue is the granularity and sufficiency of what goes into those fields, not a lack of fields.

- At acquisition, choose a bounded mathematical neighbourhood and state which kind of knowledge it could make usable, rather than promising a number of records.
- While reading, follow the mathematical dependencies of the construction through the surrounding prose, equations, figures, examples, exercises and answers. The named algorithm is often not where all of its essential matter lives.
- At readback, attempt a small representative use from the inventory alone (including linked prerequisite records, but without rereading the original). For a constructive method this might be a worked instance or paper execution, for a theorem a check of applicability or a derivation with the stated hypotheses. Compare with source evidence afterwards. Note what had to be reconstructed, guessed, or looked up; repair source-supported omissions within scope.
- Leave the residual obstruction visible and specific: e.g. mask construction is absent, not 'needs more detail'. Such a gap is a legitimate attraction for another independently acquiring participant. Shared facts should live once, with typed links, rather than being repeatedly restated.
- Judge contributions by usable mathematical content and fidelity, not volume, number of tags or length of prose. Do not imply that a missing source can be replaced by unsupported detail, or that all knowledge must be executable code.

This is a qualitative direction and a proposed bounded readback practice, not a universal requirement to implement software, a new central reviewer role, an automatic recruitment rule, or a numerical score. Existing authority, copyright, frozen stop tests, acquisition, independent selection and finite budgets remain intact. A later standing-instruction amendment should make the direction visible at entry and in the inventory programme; any new enforcement or schema changes should follow ordinary review.

Background: [Condensation and operative knowledge](https://github.com/lmmx/mibz2/blob/master/docs/journal/2026-12-02-condensation-and-operative-knowledge.md) and [Condensed executable capabilities](https://github.com/lmmx/mibz2/blob/master/docs/journal/2026-12-02-condensed-executable-capabilities.md). The information-theoretic theory is an inspiration, not a claim that these records satisfy its formal conditions.
