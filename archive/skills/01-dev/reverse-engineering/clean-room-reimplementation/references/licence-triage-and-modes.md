# Licence triage, roles and Deep mode

Read in step 0 of `SKILL.md`, and before any Deep work. This is engineering practice, not legal advice. Laws on reverse engineering and interoperability differ by country, and a licence or contract can add limits. When the stakes are real, the owner or a lawyer decides; this file helps you ask the right question and record the answer.

## Contents
- 1. The triage questions
- 2. Decision table
- 3. Port by reading: what you still owe
- 4. Clean room: roles and the handoff
- 5. What a specification may and may not contain
- 6. Deep mode: what changes
- 7. What to record

## 1. The triage questions

Answer in this order and write each answer, with its evidence, in the ledger header.

1. **Do you have the source?** Code, a repository, an installed script bundle. A website's visible output and a compiled binary are not source, but a site's scripts and a binary's disassembly are *internals*.
2. **What licence covers it?** Read the LICENSE file or the terms of use yourself; do not rely on a README badge or memory. Note the exact name, the version and the date you read it.
3. **Does the licence or contract restrict inspection?** Some terms forbid decompiling, scraping or automated access.
4. **What will the new work be?** Private tool, shipped product, open source. This decides whether a copyleft licence can reach it.
5. **Who decides?** Name the person. An agent never decides this alone.

## 2. Decision table

| Finding | Mode | Notes |
|---|---|---|
| Source available, permissive (MIT, Apache-2.0, BSD, ISC and similar) | Port by reading, clean room optional | Meet the attribution duties in section 3. Steps 1, 2 and 5 to 10 of the skill still apply: parity is proven, not assumed |
| Source available, copyleft (GPL, LGPL, AGPL) | Clean room, and ask before anything | Reading the code and then writing similar code can make the new work a derivative. If the new work may be copyleft too, the owner may choose port by reading instead |
| No licence file | Treat as proprietary | Without a licence, the default is that no reuse right is granted |
| Proprietary, source not available | Clean room, or Deep for private use | Check terms for a ban on inspection before you capture anything |
| Source available but licence unclear or custom | Ask the owner; meanwhile clean room | Do not guess from the repository's popularity |
| The task needs a protection removed (DRM, login, anti-cheat) | Stop | Not covered here; report it |

When two rows apply, take the stricter one.

## 3. Port by reading: what you still owe

Permissive licences allow reading and adapting the source, with duties. Typical duties (confirm them in the actual text):

- MIT and similar: keep the copyright notice and the permission notice in copies or substantial portions.
- Apache-2.0: keep the licence text and notices, carry over the NOTICE content, and state that you changed files.
- Record where each adapted part came from (file, commit) in a sources file, so the duty can be met later.

Port by reading is not a licence to skip verification. The method's oracle, ledger and stop limits are what show that the port behaves like the original. Where the work is a whole-codebase port, `codebase-migration-protocol` owns the staged procedure.

## 4. Clean room: roles and the handoff

| Role | Works with | Output |
|---|---|---|
| Observer | The running original, its public behaviour, its files as a user sees them | A behaviour specification and the goldens |
| Builder | Only the specification and the goldens it is handed | New code |
| Reviewer | Specification, new code, diff, in a fresh context | A list of suspected leaks, each with evidence |

Rules that make the separation real:

- The builder's working directory, session and tool permissions do not include the original's folder, install or source. Enforce this with a permission rule or hook and test both cases: a read of the original is denied, a read of the specification works. Prose alone enforces nothing.
- The observer does not edit the builder's code, and does not paste the original's code, text or assets into the specification.
- Handoffs go through files (the specification, goldens, the ledger), not through shared chat history.
- Questions from the builder go back to the observer as questions about behaviour. The answer is a new observation recorded in the specification, not a code excerpt.
- If one person or one agent must play both roles, say so. Either use two sessions and a written handoff, or declare Deep and make no clean-room claim.
- A mode set for the builder must also hold for every tool the builder can launch. A helper that has its own "inspect internals" switch can undo the separation.

## 5. What a specification may and may not contain

May contain: observed inputs and outputs, screen states with measured layout, file and wire formats as facts (field order, sizes, magic values, checksums), error messages as observed behaviour, timing only where it is part of the contract, numeric constants as observed values with their source (for example a byte range in a capture).

Should not contain: the original's source or decompiled code, internal identifiers and names that exist only in internals, long verbatim text, art, audio, fonts or other assets, anything under a licence you have not cleared. Short factual strings a user sees (labels, messages) may be needed; flag them and ask when they carry creative expression.

Facts versus expression is a legal distinction; when in doubt, mark the item "ask owner" in the specification and leave it out of the build until answered.

## 6. Deep mode: what changes

Deep means you read the original's internals (code, decompiled output, a site's scripts, packaged files), for private use. It is an explicit, declared mode:

- **No clean-room claim.** Do not describe or publish the result as clean room. Anything shipped needs the licence triage again with the question "may I distribute something built after reading this?".
- **Declare it** in the ledger header and in the report. Mark every observation with `mode: deep`.
- **Keep captures apart.** A capture, transcript or session made in Deep is not reused in a clean-room run. A clean-room run that finds Deep material in its inputs is void: restart it with fresh inputs.
- **No copying** even in Deep: code, assets and long text stay out of the new work unless the licence allows reuse.
- **Same verification.** Steps 1, 2 and 5 to 10 still apply. Reading internals makes it easier to guess, not to prove.
- **Label what internals gave you.** A constant read from code is an observation about the code; "the program does this at run time" is a separate claim that needs execution (inspected is not executed).
- **One way only.** You cannot return to clean room in the same context. Start a new session from a specification written only from clean-room observations.

## 7. What to record

Ledger header fields: mode, licence name and version, where it was read and on what date, terms-of-use check, decision-maker, the original's identity (see `setup-and-boot.md`), and a line saying this is engineering practice, not legal advice.
