# Activation eval, listing budget and token-budget caps

Read when a description changes, when a library is large enough that its descriptions may not all be visible to the model, when a skill never fires although its description is right, or when you want a CI gate on what a skill costs in context. Source: a design-skill project's activation eval, behaviour-test notes and token-budget test (impeccable, Apache-2.0, repo pbakaus/impeccable, Copyright 2025 Paul Bakaus; see `sources.md`), restated in original words. Every figure is the vendor's own measurement on one roster and a few models: a **regression gate and a way to compare drafts, not a prediction of production activation rates**. Trigger-eval basics (20 prompts, 60/40 split, 3 runs): `description-writing-and-trigger-evals.md`.

## 1. The activation eval (selection step only)

The skill body is never loaded; only the selection decision is simulated.

| Element | Design |
|---|---|
| Roster | The system prompt lists a dozen skills: the one under test plus about eleven neighbours a typical install has (the roster is a guess at a typical install, not a measurement; results depend on it) |
| Tools | A `Skill` tool beside Read, Edit, Write and Bash |
| Input | One user request per case |
| Activation | An activation counts only if the model **calls `Skill` naming this skill**. Starting the work directly, or loading a neighbour, is a miss |
| Cases | 54: 34 positives (every command family, document-shaped requests, native-platform requests) and 20 negatives (13 clearly unrelated plus 7 near neighbours; pin known user-reported prompts as named cases) |
| Run | 2 models x 2 samples for the gate (about 1 USD), 3 samples to compare variants |
| Gate | Fails on **any false activation**, or recall under a per-model floor (40% for one model, 75% for another: vendor taste defaults), or document-shaped recall under 50% |
| Variants | Run `current`, `previous`, a `draft` read from a file, and the bare name side by side before editing the real description |

**Reading results:** single cells swing between 0/3 and 3/3 across runs, so read category totals (document-shaped, native, other positives, false positives), never individual cases. One model's misses mostly went to a specific neighbour, so a different roster changes them.

**What the vendor found (2026-10-16, 3 samples; n is small).**

| Finding | Detail |
|---|---|
| Name the artefacts | A description that never named the design document or native platforms lost those requests (0/3); naming them lifted document-shaped recall from 3/15 to 12/15 on one model |
| Shorter is not free | A 53-word rewrite fixed the named gaps but lost core asks it no longer enumerated (ambitious effects 3/3 to 0/3 on both models); a 34-word version lost more. The verb enumeration did real work; a long topic list did not |
| First action decides | One model, when its first action was not `Skill`, almost never loaded the skill afterwards (2 of about 135 runs); some request types missed under every wording, so wording alone does not reach them |
| Near neighbours | Negatives that share vocabulary (frontend code with no visual decision; visual work that is not an interface) are the informative ones; clear negatives never fired (0/112 per model) |

## 2. The listing budget (Claude Code, vendor-measured)

Vendor measurement on Claude Code 2.1.281 (2026-11-05); **not confirmed against Claude Code documentation here, verify on your version**.

- The skill listing is capped at about **1% of the model's context window**, in characters: about 6,000 on a 200k window, about 30,000 on a 1M window (at 3 bytes per token). Bundled skills keep their descriptions; other skills are ranked by the user's own usage and each keeps its full description only if it fits in what is left, otherwise it is listed **by name alone**.
- A fresh interactive session already lists bundled skills; with one extra description the listing came to 6,502 characters against 6,000, and the skill appeared as a bare name. Print mode lists fewer bundled skills and stayed under budget.
- Measured by shortening one description in that session: up to **about 220 characters survives; 225 did not**. The vendor ships a separate short description only for that host (188 characters, build fails above 200) and keeps the longer shared one elsewhere, because other hosts have no such budget.
- Cost of the fallback: on the model that decides at the first action, the bare name recalled 0/102 and the 188-character text 51/102 against 58/102 for the long description (vendor, 3 samples; false positives 0/60 each). On another model the bare name recalled 33% and the short text 65% against 86%.

**What it means for a large pack.** The cap applies to the whole listing, not one skill. This library's descriptions run to hundreds of characters each (the library cap is 1,000), so installing many skills at once can push the listing over budget and degrade some to bare names. Consequences: install the subset a project needs; keep the first sentence of each description the strongest, since a host may truncate; measure with the bare-name variant instead of assuming every description is visible; do not shorten a shared description for one host's budget without measuring recall (the vendor's answer was a host-specific copy, see `multi-host-distribution.md`).

## 3. Token-budget caps as a CI test

Bytes stand in for tokens (about 4 bytes per token for prose). The test has four parts:

| Part | Rule |
|---|---|
| Per-file cap | Every LLM-facing markdown file (skill body without frontmatter, references, agent files) has a cap in one JSON file; the check fails when a file exceeds it |
| No cap fails too | A file with no cap fails, so a new reference is a budget decision, not a silent addition. A cap for a deleted file also fails (drop the entry) |
| Per-use cap | Each common use names the files it loads before its first edit and a maximum total; the check sums them. The per-use cap catches creep that per-file caps miss |
| CLI output caps | What a tool prints back to the agent (a context command, a targeted context command, a clean hook pass) has a byte cap, tested by running the tool on a fixture project |

Raise a cap only with the reason in the change. Test the checker itself with a fixture tree: a file over its cap, a file with no cap, a use over its cap. A one-command printout of current sizes against caps keeps authors honest. Translate to this library by line count and token estimate for references, and add an output cap to any script that prints (`scripts-for-agents.md`).

## 4. Behaviour-test hygiene (the same project's notes)

For tests that check how an agent follows a skill's loading and routing contract:

- **The trace is the source of truth, not the model's reply.** Record every tool call; assert on reads that succeeded (a filename mentioned, a denied command or a failed read does not count as loading).
- **An assertion reports the property it checks, not why it failed.** Pull the trace before diagnosing. One failure read as a routing defect was a broken fixture (the workspace named an app that did not exist); another was a real defect in the instruction (a directive that told the agent to ask, then to run a command "if they agree", then not to wait, so the command was the only concrete step left).
- **Read a failure against the clock.** A per-test timeout below the runtime of a correct run selects for the forbidden behaviour: thorough runs are killed, hasty ones are graded. Duration at or just past the cap is a timeout, not a verdict.
- **Fixtures must be answerable**, and harness defects (unresolved placeholders, missing generated files, unanswered prompts) are fixed before a score is read; a first sweep of 68/81 was not 13 regressions.
- **Cross-version carryover is unmeasured, not inherited:** a model-family bump flipped a pass to three failures on identical text. Record the model per cell; keep dropped models' columns as the record of what a weaker model does.
- **Flaky cells:** name them, treat one failure as flake and confirm with a rerun; a regression is a failure beyond the known floor. Network errors are excluded from counts.
- **Protocol checks versus full completion:** routing cases stop at the checkpoint they assert (a step ceiling, context-only shell); full builds are a separate, separately billed lane, reported separately. Replay saved traces offline against new assertions before buying new runs, and keep unit negative controls for each assertion.
- **Unchanged-text baseline before editing:** reproduce the failure, then change one passage, rerun; restoring old text section by section located a regression to one sentence.

## Checklist after a description change

- [ ] Draft compared with `current` and the bare name at 3 samples; any false activation blocks.
- [ ] Category totals read, not single cells; the first-action effect considered.
- [ ] Listing budget checked for the installed set on the target host.
- [ ] Caps updated with a reason; fixtures answerable; trace read before any diagnosis.
