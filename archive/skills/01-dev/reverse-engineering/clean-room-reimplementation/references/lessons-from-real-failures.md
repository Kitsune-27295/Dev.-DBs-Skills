# Lessons from real failures

Read when designing the observer/builder separation or the oracle. Each case says what happened, the root cause, the fix, and what to do in your own work. Sources and licences are in `sources.md`. The cases are restated in this skill's own words; dates and numbers are as the sources report them and were not re-measured here.

## Contents
- 1. An "exact" comparison that never checked the data
- 2. Clean room is a rule about the tooling, not a sandbox
- 3. The helper that could leave the mode
- 4. Inspected is not executed
- 5. Equal size is not acceptance
- 6. Tests that pass only where a tool is installed
- 7. A sealed corpus and its limits
- 8. Checklist distilled

## 1. An "exact" comparison that never checked the data

**What happened.** A community reconstruction of a 2000s game compared compiled functions against the original executable and reported them exact. One function used the floating-point threshold `0.0` in its source; the original used `128.0`. The comparison put the original's data address into the instruction's relocation field and then compared instruction bytes. It never looked at the bytes of the constant stored at that address. So source `0.0` looked exact against target `128.0`. A downstream port exposed the behaviour (September 2026).

**Root cause.** The oracle compared the shape of the reference, not the data behind it, and nobody had made it fail on purpose with a wrong constant.

**Fix.** The comparison now checks the declared source symbol, the declared data and the target data for each recorded floating literal. A second change audited 1,548 configured literal references, corrected 12 more stale references across 5 functions that had already been accepted, and made the check automatic for every 32-bit and 64-bit literal relocation. Its tests include deliberately invalid literal declarations and representations. The count is of references, not distinct values.

**Do this.**
- Mutation-test every exact check with a wrong constant (see `oracle-and-comparison.md`, section 3).
- When you fix an oracle, re-audit everything it accepted earlier; the older passes were produced by the broken version.
- Compare data behind references as well as the references.

## 2. Clean room is a rule about the tooling, not a sandbox

**What the source says.** In the rebuild tool studied, clean room means the tool refuses to look inside the original (code, files, page source) and works from what a user sees. The same documentation says this is a rule about what the tool offers and refuses; it does not isolate the computer, and a coding agent that you run still acts as you, with whatever permissions it has.

**Consequences.**
- A promise in the prompt ("do not read the original") is not a control. State what is enforced and by which mechanism.
- Enforce with deny rules or hooks, not allow lists alone: in that tool, a deny rule beats any allow rule, and file-reading tools of the agent were named in the deny list for clean-room chats.
- Some agents cannot be held to the rule: the same documentation says several other agents keep whatever sandbox they have, if any. Check what your agent honours before claiming separation.
- Test both cases: a read of the original is denied, a read of the specification works.

## 3. The helper that could leave the mode

**What happened.** The tool gave an agent a tool server running in the run's mode (clean room), but the environment marker it set for the agent's own command-line helper only said "an agent". The agent could run the helper itself with the deep switch and read the original.

**Root cause.** The chosen mode did not travel with everything the agent could start.

**Fix.** The environment marker now carries the run's mode; the helper decides its mode in one place; an unknown value takes the strict side. Tests cover the flag before and after the tool name, the server subcommand, and an older version's value. The source notes a limit: it holds only for a helper that reads the marker, and an older helper on another machine still accepts the deep switch.

**Do this.** List every program and switch the builder can start. For each, either remove the escape or make the mode travel with it, make unknown values strict, and test the escape attempts. Treat older tools on other machines as outside your guarantee and say so.

## 4. Inspected is not executed

Static reading of code, a binary or a package says what the artifact contains, not that it ran or what it did at run time.

- A walkthrough of an Android authenticator described a time-based one-time-password rule found in the package; the package was **not run**. The check ran the extracted methods in a separate harness against an independent implementation and public test vectors. The claim was kept to what those checks showed.
- In a desktop-app example, the destination of an exported file was read from code; it was not observed by running the export. Computed or ambiguous links stayed marked unresolved.
- In a real-mode DOS example, near calls with segment aliases can produce misleading call-graph edges; the guidance is to anchor on instructions and data rather than the graph.

**Do this.** Label static findings as observation of the artifact or as derived, and run the rebuild and, where allowed and safe, the original to close run-time claims. Running an untrusted original is a separate authorization: inspecting is not permission to execute, intercept or change it.

## 5. Equal size is not acceptance

In a replay-save function reconstruction, an earlier candidate had exactly the target's length of 1,825 bytes and still had 467 complete comparison differences. A matching length, a closer diff or a higher percentage is a diagnostic for the next step. Acceptance is the oracle's verdict on the full contract, kept outside the code the candidate can edit.

## 6. Tests that pass only where a tool is installed

Three times the same bug appeared in one project's tests: a check of "what happens when a program is missing" returned early, or found the program through another search path, on a machine that had it, and failed in CI without it. A passing check that depends on the machine is not evidence.

**Do this.** Test absence by simulating absence (a stand-in path, a restricted search path), run new checks once on a machine without the tool, and report a check whose tool is missing as `unknown`, never as a pass.

## 7. A sealed corpus and its limits

A third-party package (MIT) applied the sealed, zero-tolerance pattern to two small utilities: pin the target by hash, derive a hypothesis from the analysis, seal the corpus and the oracle **before** judging, score with zero tolerance, report seeds, hashes and versions. Its author reports over 34,000 input pairs per seed with zero divergences after a series of discriminating tests reduced differences step by step. Those numbers are the author's historical report, not independent verification; no third party had confirmed them when last checked, and the corpus is synthetic.

**Do this.** Copy the discipline, not the numbers. State who ran the check and what a pass covers. "Insufficient" and "not determined" are valid results.

## 8. Checklist distilled

- [ ] Every exact check failed on a planted wrong value before I trusted its pass.
- [ ] After repairing an oracle I re-audited what it accepted before.
- [ ] The separation is enforced by a rule that I tested in both directions.
- [ ] The mode travels with every tool the builder can start; unknown means strict.
- [ ] Static findings are labelled inspected, not executed.
- [ ] No acceptance rests on size, count or "closer".
- [ ] A missing tool gives `unknown`, not a pass.
