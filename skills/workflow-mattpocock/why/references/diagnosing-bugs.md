# Diagnosing hard bugs and performance regressions

Ideas from `mattpocock/skills` `diagnosing-bugs` (MIT License, Copyright (c) 2026 Matt Pocock), restated in this pack's own words. Read it when something is broken, throwing, failing or slow and the cause is not obvious. Run the phases in order; skip one only with a stated reason. While exploring, read the glossary and ADRs of the touched area if they exist.

## Contents
- Redact first
- Phase 1: build a feedback loop
- Phase 2: reproduce and minimise
- Phase 3: hypothesise
- Phase 4: instrument
- Phase 5: fix with a regression test
- Phase 6: clean up
- Human-in-the-loop script

## Redact first

Replace secrets with `<REDACTED>` in every command, output and artifact you show. Build loops on environment variables so credentials stay out of the transcript. Quote only the signal lines of captured artifacts (they carry auth headers). If redacted output is not enough, say so and ask.

## Phase 1: build a feedback loop

A fast pass/fail signal that goes red on this exact bug is what finds the cause; bisection, hypotheses and instrumentation only consume it. Spend most of the effort here. Options, roughly in order of preference:

1. A failing test at whatever seam reaches the bug.
2. An HTTP script against a running dev server.
3. A CLI run on a fixture, diffed against a known-good snapshot.
4. A headless-browser script asserting DOM, console or network.
5. A captured trace (request, payload, event log) replayed through the code path in isolation.
6. A throwaway harness: a minimal slice of the system with stubbed dependencies.
7. A property or fuzz loop for "sometimes wrong" output.
8. A bisection harness so `git bisect run` works over commits, datasets or versions.
9. A differential loop: the same input through old and new versions or two configs, outputs diffed.
10. Last resort, a human-in-the-loop script (below).

Tighten it: faster (cache setup, skip unrelated init), sharper (assert the specific symptom, not "did not crash"), more deterministic (pin time, seed randomness, isolate the filesystem, freeze the network). For a non-deterministic bug, raise the reproduction rate (loop the trigger, parallelise, add stress, widen timing windows) until it is debuggable.

If no loop is possible, stop, list what you tried and ask for an environment that reproduces it, a redacted captured artifact, or permission for temporary production instrumentation. Do not hypothesise without a loop.

Done when you can name one command, already run and shown with redacted output, that is red-capable (drives the real path and asserts the user's exact symptom), deterministic (or at a pinned high rate), fast (seconds) and runnable unattended. Reading code to build a theory before this exists is the failure this method prevents.

## Phase 2: reproduce and minimise

Watch the loop go red and confirm it shows the user's failure, not a neighbouring one; that it repeats; and that the exact symptom is captured. Then cut inputs, callers, config, data and steps one at a time, re-running after each. Done when removing any remaining element turns the loop green. The minimal case becomes the regression test.

## Phase 3: hypothesise

Write three to five ranked, falsifiable hypotheses before testing any: "if X is the cause, changing Y makes the bug vanish". A hypothesis with no prediction is discarded. Show the ranking to the user (they may know a recent deploy or a ruled-out cause), without blocking if they are away.

## Phase 4: instrument

Each probe tests one prediction and changes one variable. Prefer a debugger or REPL, then targeted logs at the boundaries that separate hypotheses; never "log everything and grep". Tag every debug line with a unique prefix such as `[DEBUG-a4f2]` so cleanup is one search. For performance regressions, take a baseline measurement first (timing harness, profiler, query plan), then bisect (`benchmark-checklist`).

## Phase 5: fix with a regression test

Write the regression test before the fix, at a seam where the test exercises the real bug pattern as it occurs at the call site. A seam that is too shallow gives false confidence; if no correct seam exists, record that as an architecture finding. Then: turn the minimal case into a failing test, watch it fail (if you forced red by mutating code, prove the mutation landed), fix, watch it pass, and re-run the Phase 1 loop on the original scenario (`tdd`).

## Phase 6: clean up

- The original scenario no longer reproduces.
- The regression test passes, or the missing seam is documented.
- Every `[DEBUG-...]` line is gone (search the prefix).
- Throwaway harnesses are deleted or moved to a clearly marked place.
- The confirmed hypothesis is stated in the commit or PR message.

## Human-in-the-loop script

When a person must click, the agent writes and runs a small `set -euo pipefail` script with two helpers: one shows an instruction and waits for Enter, the other reads an observed answer into a variable; at the end it prints `KEY=VALUE` lines for the agent to parse. Capture observations only; signing in stays a manual step and credentials are never captured.
