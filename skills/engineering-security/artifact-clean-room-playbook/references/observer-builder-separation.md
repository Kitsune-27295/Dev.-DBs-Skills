# Observer and Builder Separation

Read before delegating or rebuilding. Sources: [sources.md](sources.md) · Last verified 2026-11-30

Clean-room means the person (or agent) who writes the new code has never touched the original. The separation is what lets you say, later and honestly, that the rebuild came from a description and not from a copy.

## 1. Roles

| Role | May touch | Must not touch | Produces |
|---|---|---|---|
| Observer | The artifact, its outputs, analysis tools, the ledger | Rebuild code (beyond reading the builder's questions) | Ledger, spec, scrubbed captures |
| Builder | The spec, the scrubbed ledger, public documentation, allowed dependencies | The artifact, its install folder, its screenshots or captures not in the handoff, decompiler output, names copied from internals | Code, assets of its own, change requests |
| Verifier | The reference measures from the handoff, the rebuild, the parity matrix | Neither the artifact's insides nor the builder's reasoning | Parity matrix, pass, fail and unknown results |

When one human does everything, the roles still exist in time: finish and scrub the spec, close the observer session, start a fresh builder session with only the handoff folder, and keep the artifact out of reach (another user account, another machine, or at least an unmounted drive).

## 2. The handoff package

A folder with exactly: the spec, the ledger (scrubbed, with Gap rows kept), the licence and asset table, the parity matrix skeleton, and a one-page note of the interfaces the rebuild must expose. Nothing else. No path to the artifact, no hash lookup that would let the builder fetch it, no screenshot unless the spec cites it as a measured reference and it is included on purpose.

## 3. Questions travel one way, as change requests

The builder never asks "how does the original do X?". It writes a change request: the behaviour it could not build from the spec and what it assumed meanwhile. The observer answers by measuring or observing again and then **editing the spec**, so the answer exists for the next builder, with provenance. Log each request and answer in the spec's change table. A verbal answer is a leak path.

## 4. Enforcing it

- Give the builder a tool allow-list that excludes the artifact's folder and the analysis tools; deny its file tools outside the project and the handoff.
- Give the observer no write access to the rebuild repository.
- Delegation (`multi-agent-coordination`, `model-effort-routing`) hands each role its own brief and only the files it may read; the brief states the out-of-bounds list from the spec.
- These controls lower risk; they are not a legal shield and not a wall. A cooperative convention with logs is the honest description, so keep the logs.

## 5. Contamination checks

Before accepting the rebuild: search it for strings, identifiers, error texts and constants that appear in the artifact but not in the spec (the observer runs the search, the verifier reads only the match count); read the builder's transcript for references to the artifact; compare file and function structure only through behaviour tests, not by looking at both. A hit is investigated, not explained away. If contamination is plausible, rebuild that part from a fresh builder.

## 6. When separation is not required

Your own artifact, or one whose licence permits derivative work, does not need a clean room for legal reasons. Keep the spec and provenance anyway: they are what lets you verify parity and change the code later, and the skill's checks then cost little.

## 7. Failure modes

- The observer "helps" by pasting a decompiled function into a chat the builder can read.
- The builder looks at a screenshot of the original and tunes pixels by eye; the verifier then sees a pass for the wrong reason.
- Spec rows citing no evidence, so the builder fills them from memory of the original.
- The same agent keeps both roles in one context window and calls it separation.
