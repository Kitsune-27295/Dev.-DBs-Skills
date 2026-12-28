# The feedback loop, before any theory

For failures that are hard to trigger, intermittent, or tempting to explain from reading the code.

## One command that can go red

Before forming a theory, have one command, already run once, that:

- asserts the reported symptom itself, not "it did not crash" (otherwise you fix a nearby, different failure);
- gives the same verdict on each run;
- runs in seconds and needs no person.

Candidates: a failing test at any level that reaches the fault, an HTTP or CLI call with a fixed input, a headless browser script, a replay of a captured request or event, a small harness around one call, a differential run of old against new, a bisection script. If only a person can trigger it, script their steps and record what they observe; leave sign-in to them and never capture a credential.

Reading code to build a theory before this command exists is the mistake to catch. If no loop can be built, say what you tried and ask for access, a redacted capture or permission for temporary instrumentation.

## Minimise

Remove inputs, callers, configuration, data and steps one at a time, rerunning after each cut. Stop when removing anything left turns the run green. This shrinks the list of suspects and gives the regression test.

## Intermittent failures

Raise the reproduction rate before debugging: repeat the trigger many times, run copies in parallel, add load, inject delays to widen the suspected window, pin clock and random seed. Record the rate (for example 30 of 100); a fix is judged against that rate, so one green run proves nothing.

## Ranked hypotheses

Write several candidates, ranked, before testing the first, so the first plausible idea does not anchor you. Each states a prediction: "if X is the cause, changing Y removes the failure". One with no prediction is a guess. Show the list to the user, who may know what changed; continue without waiting.

## Temporary instrumentation

- Each probe tests one prediction. A debugger or REPL comes before logs.
- Tag every temporary log with one unique prefix (such as `[DEBUG-7c1e]`) and search for it before finishing; untagged logs get shipped. Filter the captured run output by that prefix.
- Redact secrets in everything you show, including captured traffic, which carries authorization headers. Keep credentials in environment variables and quote only the lines that carry the signal.
- For a slowdown, measure a baseline (timer, profiler, query plan) and bisect; added logs rarely explain it.

## No place to put the regression test

A correct test point exercises the fault the way the real call chain triggers it. If the only one available is too shallow (one caller, when the bug needs several), a test there gives false confidence. Report the missing seam as a finding about the design, and name the substitute check.

If you broke code or a fixture on purpose to make a test fail, diff it against a clean copy to confirm the change landed before trusting the red.
