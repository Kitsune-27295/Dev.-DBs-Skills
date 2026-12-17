---
name: meeting-minutes
description: "Transform meeting transcripts, recordings, or rough notes from short internal meetings (<= 60 min) into concise, actionable minutes: capture metadata, attendees/absentees, agenda summary, explicit decisions with brief rationale, action items with mandatory owner and due date/timeframe, and unresolved Parking Lot topics while marking missing assignees/dates honestly as [UNASSIGNED] / [TBD]. Not for unstructured solo brain dumps (`brain-dump-capture`) or writing technical RFCs (`technical-writing`). Use when summarizing a standup, design review, planning sync, triage call, or raw meeting transcript."
---

# Meeting Minutes (Short Internal Meetings)

One idea: **prioritize explicit decisions and owned action items over blow-by-blow narration, and never invent missing owners or deadlines.**

## 1. Extract Metadata & Decisions First

From transcript or raw notes, pull:
- **Header:** meeting title, date, duration/window, facilitator, attendees, absentees (omit unknown fields cleanly or mark `[TBD]` rather than guessing).
- **Agenda & Short Summary:** 2-4 crisp sentences summarizing outcome and key themes (no bloated minute-by-minute prose).
- **Decisions Made:** numbered list (`D1`, `D2`, ...): exact decision, who confirmed, and 1-2 line rationale.

## 2. Format Owned Action Items & Parking Lot

Every action item MUST carry an explicit target shape so it translates 1-to-1 into issue trackers (`- [ ] **[Owner]** Action — *Due: <date/window>*`):
- If no owner or due date was agreed in the source material, mark **`[UNASSIGNED]`** or **`[TBD]`** visibly at the top of follow-up questions so someone assigns it cleanly after the meeting.
- Group unresolved debates, deferred scope, or cross-team questions into a **Parking Lot** table (`Topic | Blocker / Question | Suggested Next Owner`) instead of letting decisions blur into unfinished chatter.

## 3. Verify Grounding Before Sharing

Compare every decision and action item back against the source transcript/notes:
- Zero invented commitments, zero fabricated metrics, and clear attribution of conflicting viewpoints when consensus was partial.

## Quick Decision Checklist

- [ ] Concise header, attendees, decisions (`D1..Dn` with rationale), action items (`Owner + Due Date`), and Parking Lot included?
- [ ] Unassigned owners or missing deadlines flagged `[UNASSIGNED]` / `[TBD]` rather than invented?
- [ ] Free of blow-by-blow filler; ready to paste into team docs or issue trackers?

## Deep references

- [references/sources.md](references/sources.md): origin attribution (`meeting-minutes` concepts). Read when auditing provenance or reading limits.
- [references/trigger-evals.md](references/trigger-evals.md): should-trigger and near-miss eval queries. Read when tuning this skill's description.
