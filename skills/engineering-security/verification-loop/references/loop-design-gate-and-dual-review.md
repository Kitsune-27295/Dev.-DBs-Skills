# Loop design gate and dual review

Read when you are about to build or approve an automatic loop (agent retries until a check passes, a scheduled fix-and-verify job) or when a change needs two independent reviewers. The loop limits themselves (caps, signatures, escalation) live in [loop-limits-and-no-progress.md](loop-limits-and-no-progress.md); this file decides whether a loop should exist and how a pair of reviewers is set up.

## 1. Four-condition gate before building a loop

Build the loop only if all four hold. One "no" means do the task by hand or add the missing piece first.

1. **It repeats.** The same task will run many times; a one-off is cheaper by hand.
2. **Verification is automatic.** A command, not a person or the maker's opinion, says pass or fail.
3. **There is a budget.** Rounds, time and spend are capped in advance and the cap counts the verifier too.
4. **The tools can see the result.** The loop can read the real output of its change (logs, state, rendered result), not only that its own command exited cleanly.

## 2. What the loop may and may not decide

- The objective must be **machine-decidable**: a check can return pass or fail without interpretation. A goal like "cleaner" or "better" is not an objective until it is turned into measurable criteria (numbered criteria format: `to-spec`).
- **Judgement and final sign-off stay with a human**: taste, product trade-offs, security acceptance, and anything irreversible. The loop proposes; a person accepts.
- **Damping against oscillation**: change one thing per round, never undo the previous round's fix without new evidence, and stop when two rounds swap the same failures (see no-progress signatures).

## 3. Five failure modes to check before approving a loop

| Mode | Question to ask | Usual guard |
|---|---|---|
| Going in circles | Can rounds repeat the same edit or flip-flop between two states? | Cap, repeated-signature stop, damping |
| Fooling the verifier | Can the loop pass by weakening or bypassing the check? | Read-only checks, proof the check can fail ([anti-cheating](anti-cheating-and-weak-checks.md)) |
| Completing the wrong answer | Does green mean the user's outcome, or only the proxy? | One criterion from the user's outcome; observe the real result |
| Runaway cost | Is there a spend or round cap that fires before the damage? | Budget written before round one |
| Side effects outside scope | Can a round touch files, data or services it should not? | Narrow permissions, dry run, human approval for destructive steps |

## 4. Adopt in three phases, never automatically on day one

1. **Observe**: the loop runs and reports what it would do; a human applies nothing.
2. **Assist**: it applies changes in a branch or sandbox; a human reviews every result.
3. **Automate**: only after several clean runs in phase 2, and only for the low-risk lane; keep the caps and a kill switch.

## 5. Dual review (two independent reviewers)

For high-risk changes, a single verifier can share the maker's blind spots. Use two:

- Same **rubric of verifiable criteria** for both (each item a yes/no check with evidence, not a feeling).
- **Isolated contexts**: each reviewer sees the criteria and the change location, never the other reviewer's notes or the maker's conclusions; preferably different models or tiers (tier choice: `model-effort-routing`).
- **Structured verdict** from each: per criterion pass or fail, evidence, and an overall approve or reject.
- **Pass only if both approve.** A split verdict is a fail; do not average it.
- **Fix-and-review loop** on a fail: the maker fixes only the failed items, both reviewers re-run, with an iteration cap (the default in the main skill) and a human escalation when the cap fires or the two keep disagreeing.
- Reviewers are read-only on the source; if either changes a file, its verdict is void.

## 6. Self-scores

An agent's own score of its work (for example "8 of 10") is a hint, not acceptance proof. Any score below the maximum must name the concrete evidence for the shortfall and propose one improvement per weak axis; a score with no evidence is discarded. Acceptance still comes from the ledger and independent certification.
