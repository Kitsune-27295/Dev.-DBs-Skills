# Sources — Diagnosing Bugs (`diagnosing-bugs`)

Every source below was checked during skill authoring (2026-11-24).

| Source | Retrieved status | What it contributed |
|---|---|---|
| [mattpocock/skills — `skills/engineering/diagnosing-bugs/`](https://github.com/mattpocock/skills/tree/main/skills/engineering/diagnosing-bugs) (`SKILL.md`, `scripts/hitl-loop.template.sh`) | 200 OK (raw files read; repository file tree confirms the path) | The six-phase diagnosis discipline (feedback loop first, reproduce and minimize, ranked falsifiable hypotheses, one-variable instrumentation, regression test at a correct seam, cleanup) and the human-in-the-loop script template. |
| [mattpocock/skills — `LICENSE`](https://github.com/mattpocock/skills/blob/main/LICENSE) | 200 OK | MIT License, Copyright (c) 2026 Matt Pocock. |

## License and attribution

The skill text and the script template are taken from the upstream repository under its MIT License (Copyright (c) 2026 Matt Pocock); the license notice is preserved here as required.

## Differences from upstream (`Dev.-DBs-Skills`)

- Frontmatter reduced to the portable `name` and `description` (a local copy also carried `model` and `effort` keys; they are harness-specific and removed).
- Appended the section "Related skills in this pack" (links to `write-integrity-fix`, `database-audit`, `tdd`, `playwright-qa-orchestrator`, `code-review`).
- The script template is unchanged; it only prompts for observations and prints them, and writes no files or secrets.

## Possible future refinement (not done)

Cross-check the phases against public sources on debugging method (for example Agans, *Debugging*; SRE incident practice) and record any differences here.

## Merge 50 (added 2026-12-01)

Ideas only, no text copied, from ECC v2.2.3 (MIT) observation fichas: `agent-introspection-debugging` (ECC-skills-S00.md, "MERGE / REJECT (deltas e razoes)"): failure record, symptom and cause table, ban on unexecuted "self-healing" claims, now in `references/agent-run-failures.md`. `orch-fix-defect` command (ECC-commands.md, "Duplicados do fluxo mattpocock (resumo)"): failing regression test before the fix: already covered by Phase 5 and `tdd` (already covered, no text added). The table of causes is a heuristic, not measured.

---

## Merged from `cross-layer-value-trace` (2026-12-03)

# Sources — Cross-Layer Value Trace

Every URL below was re-checked on 2026-11-27 (WebFetch; Firecrawl unavailable).

| Source | Retrieved status | What it contributed |
|---|---|---|
| [OpenTelemetry — Traces](https://opentelemetry.io/docs/concepts/signals/traces/) | 200 OK, read | Trace, span, span context, attributes, span events vs attributes (timestamp test), span links, span status (Unset default, Error, Ok set explicitly and usually unnecessary), span kinds; the evidence-format analogy for the per-hop ledger |
| [RFC 9413 — Maintaining Robust Protocols](https://www.rfc-editor.org/rfc/rfc9413) | 200 OK, read; Informational, June 2023, IAB; not unanimously approved | Critique of broad tolerance: protocol decay (4.1), hidden faults (6), "virtuous intolerance" (5.1), workarounds with a removal plan, applicability limit (updatable deployments) |
| [Martin Fowler — ContractTest](https://martinfowler.com/bliki/ContractTest.html) | 200 OK, read | Contract tests check that test doubles keep the real service's format; structure not data; failure means a stale double and need not break the build; run on the supplier's schedule; consumer-driven contracts |
| [Pact documentation](https://docs.pact.io) | 200 OK, landing page read | Code-first consumer-driven contract testing for HTTP and message integrations; contract generated from consumer tests; "contract by example"; fewer brittle integration tests |
| [Google SRE Book — Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/) | 200 OK, read; each cited claim re-checked | Four golden signals; explicit, implicit and policy-based errors; only end-to-end tests catch wrong content; black-box vs white-box; slow errors worse than fast ones; averages hide the tail; measurement resolution |
| [Martin Fowler — Special Case](https://martinfowler.com/eaaCatalog/specialCase.html) | 200 OK, read | Replacing null with a same-interface special-case object; the page lists no caveats, so the risk of a special case posing as real data is this skill's inference |

## Reading limits

- Pages were read through a fetch tool that returns a model-written summary, not raw HTML; wording is paraphrased and RFC section numbers come from that summary.
- The Pact page was the landing page only; provider verification and sub-pages were not read.
- No semantic-conventions page was read; trace concepts come from the traces concept page only.
- No scripts exist in this skill.

## Claims not adopted as fact

- Mapping spans to data hops, separating a hop's "no error" status from value correctness, and summing stacked cache delays for worst-case staleness are this skill's own adaptations.
- Applying RFC 9413 (Internet protocols) to internal data layers is an analogy; the RFC limits its advice to updatable deployments.
- The risk that a Special Case object reports zero or empty like real data is this skill's inference.
- The ordering of drift families by frequency in the value-and-freshness reference is a practical heuristic, not a statistic.
- Pact versus a shared schema for in-process layers is this skill's recommendation, not a docs statement.
- Third-party skill read for ideas, no text reused: an internal project's method note on tracing a value across layers (four questions per hop, walk in the data direction) informed the shape of this method; no names, layers, paths, products or commands were copied.

---

## Merged from `incident-handling` (2026-12-03)

# Sources: incident-handling

One section per origin skill. Both were verified on 2026-11-27. The Google SRE pages and the PagerDuty pages appear in both origins with different passages read.

## Origin 1: incident analyst brief (brief and live-state phases)

Every URL below was checked during skill authoring (re-verified 2026-11-27).

Pages were read with a fetch tool that returns an extracted view of each page; where a page could not be read this is stated. No text from any source is reproduced.

| Source | Retrieved status | What it contributed |
|---|---|---|
| [Google SRE book: Managing Incidents](https://sre.google/sre-book/managing-incidents/) | 200 OK 2026-11-27 (summary read) | Three failure modes of an unmanaged incident (tunnel focus, poor communication, freelancing); roles (commander, operations as the only group changing the system, communications, planning); the live shared state document; explicit handoff; when to declare (second team, visible impact, an hour unsolved); stop the bleeding and preserve evidence. |
| [Google SRE book: Emergency Response](https://sre.google/sre-book/emergency-response/) | 200 OK 2026-11-27 (summary read) | Cases where a check was missing (light canary, automation with no sanity check); advice to resolve the immediate issue first and write it up afterwards. Used for "why it escaped". |
| [PagerDuty incident response guide (response.pagerduty.com)](https://response.pagerduty.com) | 301 to docs.pagerduty.com/ops-guides/incident-response-guide, then 200 OK 2026-11-27 (response.pagerduty.com redirects, 301, to the docs URL) | Section map and role list (commander, deputy, scribe, subject-matter expert, liaisons). |
| [PagerDuty: Incident Commander](https://docs.pagerduty.com/ops-guides/incident-response-guide/incident-commander) | 200 OK 2026-11-27 | The commander's purpose is to keep the incident moving; the commander delegates and does not perform remediations or read logs; deep technical knowledge is not required. |
| [PagerDuty: Effective Postmortems](https://docs.pagerduty.com/ops-guides/incident-response-guide/effective-postmortems) | 200 OK 2026-11-27 | Dos and don'ts used for report language: avoid naming people, avoid "human error", keep hypothetical fixes out of the description. |
| Internal project skill read for method only, no text reused | Not re-read in this pass | The overall flow (symptom note, search for a recorded lesson, parallel analyst in the background, proposal-only analyst, lead review and lesson capture). All names, tools, models and paths were dropped; the flow was rewritten from the public sources above. |

### Reading limits

- The fetch tool summarizes; statements are limited to what the extracted text supported.
- The PagerDuty site is a documentation index; only the pages named above were read.
- The mapping of human roles onto lead and analyst agents is this skill's own adaptation, not a claim of the sources.

- The PagerDuty index (docs.pagerduty.com/ops-guides/incident-response-guide) itself was not re-fetched; the role list for scribe, deputy and liaisons is from the earlier read and not re-confirmed.

### Claims not adopted as fact

- PagerDuty role list beyond commander (deputy, scribe, subject-matter expert, liaisons): not re-confirmed on 2026-11-27, so the skill uses it only as the mapping reference file's analogy.

- Anything about agents and hooks: whether a given harness can start a subagent from a hook is harness-specific and was not verified here; the skill states it as a limit to be checked.
- Time thresholds for declaring an incident are human-team guidance (one hour in the SRE chapter) and are applied to agents only as a rough analogy ("before the third guess").

## Origin 2: blameless postmortem (wording and follow-up phases)

Every URL below was checked during skill authoring (2026-11-24) and re-checked on 2026-11-27 (rebuild pass).

Pages were read with a fetch tool that returns an extracted view of each page; the PDF was converted to text locally. No text from any source is reproduced.

| Source | Retrieved status | What it contributed |
|---|---|---|
| [Google SRE book: Postmortem Culture](https://sre.google/sre-book/postmortem-culture/) | 200 OK (full page read) | Definition and blameless principle; objective triggers (downtime, any data loss, manual intervention, long resolution, monitoring failure); review and sharing; no end-user identifying information; cultural pitfalls. The page points to an example postmortem and a template without listing its sections. |
| [Google SRE workbook: Postmortem Culture](https://sre.google/workbook/postmortem-culture/) | 200 OK (full page read) | Structure of a good postmortem (header, summary, impact, root causes and trigger, timeline, went well, went poorly, got lucky, action items with type, priority, one owner and a bug); bad-versus-good example; reward closing action items; warning signs. |
| [Etsy: Debriefing Facilitation Guide (PDF)](https://extfiles.etsy.com/DebriefingFacilitationGuide.pdf) | 200 OK; the summarizing fetch could not read the PDF, so it was downloaded and converted to text locally; the first 18 pages of text (introduction, preparation, structure of the discussion, remediation items) were read, the rest of the question-asking section only by headings and a few passages | Descriptions over explanations; "how" over "why"; timeline first; objective versus subjective data; neutral facilitator; hindsight; remediation items are optional, soak time, the dashboard trap. |
| [Atlassian: Incident postmortems](https://www.atlassian.com/incident-management/handbook/postmortems) | 200 OK via a direct request (the summarizing fetch returned only navigation; the page text was extracted locally) | Four-part definition; owner, approvers and time targets for priority actions; six action categories; Actionable-Specific-Bounded wording; meeting agenda; blameless rationale and roles instead of names. |
| [PagerDuty: Postmortem Process](https://docs.pagerduty.com/ops-guides/incident-response-guide/postmortem-process) | 200 OK (page text extracted locally, first section read) | Owner designation, status values, timeline first, a source for each timeline item, commands and queries posted, review scheduling. |
| [PagerDuty: Effective Postmortems](https://docs.pagerduty.com/ops-guides/incident-response-guide/effective-postmortems) | 200 OK (page text extracted locally and read) | Dos and don'ts: accurate timeline, no changing details, no naming and shaming, avoid "human error", avoid alternate-reality statements, review criteria. |
| [PagerDuty incident response guide (response.pagerduty.com)](https://response.pagerduty.com) | 301 to docs.pagerduty.com/ops-guides/incident-response-guide, then 200 OK (index read) | Site map used to find the pages above. |
| Own vault-template skill for incident write-ups, read for ideas, no text reused | Local file read | Idea of: material first, timeline with a source id per line, known cause versus guesses, follow-ups needing an owner and a date, pending-validation markers, never reproduce secrets from logs. Its engine-specific commands were dropped. |

### Re-verification 2026-11-27

All six public sources returned 200 OK. Re-read through a fetch tool: SRE book (triggers, blameless definition, no end-user identifying data, review and sharing), SRE workbook (structure, action item fields, warning signs, reward for closing items), PagerDuty process page (owner, statuses draft / in review / reviewed / closed, timeline first, evidence per item, review within 3 days for SEV-1 or 5 business days for SEV-2) and effective-postmortems page (no "outage" overstatement, no altered details, avoid "human error" and hypotheticals, review criteria). The Etsy PDF came back as binary through the fetch tool; its text was extracted locally and the passages on "how" versus "why", remediation not being the goal, soak time, the dashboard trap and hindsight were confirmed. The Atlassian page was extracted locally (the fetch tool returned only navigation): 4 or 8 week SLO, approvers, six action categories and the "Actionable" criterion confirmed. Corrections: none that change a rule. This skill's status values (draft, in review, approved) are its own; PagerDuty's differ.

### Reading limits

- The Etsy PDF was read through a local text conversion; the section on asking questions was only partly read. Statements attributed to Etsy are limited to passages seen.
- The SRE book chapter does not list its template sections; the section list here follows the workbook and Atlassian.
- The PagerDuty process page was read up to its analysis steps; later sections (communication, closing) were not.
- "Known versus assumed", the `[PENDING VALIDATION]` marker and the redaction table are this skill's own conventions, not claims of the sources.

### Claims not adopted as fact

- Any cultural claim of effectiveness (for example that blameless reviews reduce incidents) is the sources' experience, not measured here.
- Atlassian's four or eight week targets and PagerDuty's review windows are examples of one organization's choices; the skill asks only for an owner and a date.
- The example incidents in the SRE workbook are used only as illustrations of structure.
