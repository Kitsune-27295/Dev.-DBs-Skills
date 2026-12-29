---
name: rebuild
description: "Use when the user wants to rebuild, clone or recreate an existing website, app, game or console tool from its behavior or screenshots, run or debug an agent build-and-compare loop, judge how alike a rebuild is or why the loop stopped, or vet a tool that drives a coding agent to do it. Covers rights and clean-room versus deep study, evidence capture, parity checks, claims and unknowns, stop rules, spend and safe install. Not for studying how a binary works without rebuilding (`analysis`), or porting your own source code."
---

# Rebuild

One idea: the loop stops on measurements against captured evidence, never on the builder saying it is done.

> **Kind:** procedure, model-invoked. **Role:** coordinator and verifier; a builder agent writes code, you set the evidence, the checks and the verdict.

## 1. Settle rights and mode

State the target, who owns it and what the user may do with it. Never copy logos, photos, brand names or long text without confirmed ownership or permission; use neutral placeholders. Never bypass DRM, logins, paywalls or anti-cheat. Terms of use and law differ by place (check current law; this is not legal advice).

Choose the mode with the user, per run:

| Mode | Allowed evidence |
|---|---|
| **Clean room** (default) | what an outside user sees: screenshots, visible text, layout, run outputs, pictures and answers from the user |
| **Deep** | also code, page sources, traffic records, decompilation; only for software the user owns or may examine |

A run keeps its mode; evidence, transcripts and sessions from a deep run never enter a clean-room one. A mode is a rule about what tools do, not a sandbox: an agent that can run commands can still read the original. Say which containment you really have.

Done when: rights, mode and the ban on copied assets are written in the brief.

## 2. Capture the evidence first

Capture before any code, into a folder the builder may only read. Read [references/evidence-and-checks.md](references/evidence-and-checks.md) for what to capture per target and how to score it. Mark areas that change between two captures and ignore them. Ask early for what only the user can supply (logged-in pages, reference pictures).

Done when: each thing the checks will compare has a captured original.

## 3. Write the brief and the gates

The brief holds: the literal request; the named language or framework (it wins over any default and is never switched to dodge a failure); the one folder the builder may write; open questions recorded with the probe that would settle them, not guessed; no dev servers or watchers; a short closing report of what differs or is unknown. A machine-checkable contract (for example a flag that saves a screenshot and exits) goes in the brief, or the check fails for the wrong reason.

Done when: a fresh builder could start from the brief alone.

## 4. Run bounded rounds

One builder turn, then the checks, then a refine prompt with the exact numbers of the first failing check. Set and state before starting:

- refinement limit (2 for a first pass is a sensible start; more only while the score still moves);
- target score and the claims that must hold;
- stop after 2 turns with no file content change, or repeated rounds where it does not build;
- spend limit for any metered API; unknown cost counts as no budget left, and raising it is the user's decision.

Running a builder executes generated code and install scripts: get the user's consent, keep approvals on, never add a skip-permissions flag. Paid asset generation needs its own yes.

Done when: the run ends on a stated condition and the last round's checks are saved.

## 5. Judge the result yourself

Read all checks of the last round, not only the score: claims first, then unknowns, then similarity. Something not compared never passes. "Built and served" is usable, not finished. Open the screenshot pairs. For a result that matters, give a fresh-context reviewer only the evidence and the build. Read [references/evidence-and-checks.md](references/evidence-and-checks.md) for stall signals.

Done when: the report gives scores with their scope (pages, widths, inputs), failed claims, unknowns and what a static or partial rebuild does not carry over (login, payment, booking, forms).

## Vetting a rebuild tool

Read [references/tool-vetting.md](references/tool-vetting.md) before installing or registering any program that drives a coding agent, or when an agent app lost tools after a setup command.

## Gotchas

- A high score with unknowns means "alike where we looked".
- A picture similarity that no threshold uses is information, not a pass.
- A behavior sheet that merely parses proves nothing about behavior.
- Retrying a stalled run resets nothing: change the instruction or fix the environment.
- The checks' inputs (evidence, records) must not be writable by the builder.

## Quick Decision Checklist

- [ ] Rights and mode agreed; no copied brand assets
- [ ] Evidence captured and read-only
- [ ] Limits, stop rules and spend set and stated
- [ ] Verdict from all checks of the last round
- [ ] Unknowns and missing features reported

## Evidence

Read before changing the description or auditing a rule: [references/sources.md](references/sources.md).
