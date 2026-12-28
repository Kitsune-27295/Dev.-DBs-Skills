---
name: brain-dump-capture
description: "Transform a messy, unstructured brain dump of mixed ideas, tasks, plans, and fragments into a structured actionable view with zero information loss: preserve the user's exact voice and energy rather than rewriting into corporate prose, scale structure to input size (compact list for small dumps vs Projects & Ideas / Tasks / Connections for multi-topic pastes), keep explicit provenance tags, and ask at most one clarifying question mid-pass only if task-vs-project ambiguity alters structure. Not for Obsidian vault formatting (`obsidian-bases`), technical specs (`sharpen`), or engineering plans (`figure-it-out`). Use when the user pastes an unstructured stream of thoughts or says 'capture this', 'brain dump', or 'organize these thoughts'."
---

# Brain-Dump Capture & Triage

One idea: **never drop a detail and never sanitize the speaker's voice — organize immediately with structure proportional to the dump, surface connections cleanly, and wait for explicit approval before executing follow-up work.**

## 1. Zero-Loss & Voice-Preservation Rules

- **Capture everything:** every thought, half-idea, constraint, and side remark must appear in the organized output. Let the user prune later; never silently omit trivial items.
- **Preserve the user's words:** keep their casual register and energy ("build a tiny script that pings slack" stays concrete — never rewrite into "Explore scalable notification architecture").
- **Match structure to input size:** a 4-item note becomes one crisp grouped checklist, not an empty 4-section template; full multi-topic dumps expand into **Projects & Ideas**, **Tasks**, **Connections**, and **Next Actions (waiting approval)**.
- **Immediate triage (no upfront intake):** the brain dump itself triggers immediate organization; do not pause with "should I organize this?" before sorting it.

## 2. Mid-Pass Clarification Gate (Bounded)

Ask **at most one targeted question** during/after organizing *only* when an item could reasonably be either a one-step Task or a multi-step Project and picking wrong materially changes next steps. Mark genuinely ambiguous phrases explicitly (`[Ambiguous: ...]`) instead of silently guessing intent.

## 3. Clean Output Structure

- **Projects & Ideas:** grouped by theme under the user's phrasing, each with next concrete exploratory step and open questions/unknowns preserved verbatim.
- **Tasks (Standalone Actions):** atomic action items (`- [ ] ...`) separated from multi-step projects, flagging obvious blockers or missing inputs.
- **Connections & Dependencies:** cross-links where two dumped ideas reinforce, block, or duplicate each other.
- **How I Can Help (Approval Gate):** offer concrete follow-up actions (e.g., turn Project X into a spec, scaffold script Y) and **wait for the user's selection** before modifying external trackers or code.

## Quick Decision Checklist

- [ ] Zero items silently dropped from the raw paste?
- [ ] User's original voice/register preserved without corporate bloat?
- [ ] Ambiguities flagged instead of invented; no unapproved writes/side-effects executed?

## Deep references

- [references/sources.md](references/sources.md): origin attribution (`capture` skill concepts). Read when auditing provenance or reading limits.
- [references/trigger-evals.md](references/trigger-evals.md): should-trigger and near-miss eval queries. Read when tuning this skill's description.
