---
name: observability
description: "Use when adding logs, metrics or traces, building a Grafana or similar dashboard, writing alerts, cutting alert noise, routing notifications, or keeping a long-running service or agent under watch. Covers service indicators, PromQL pitfalls, burn-rate alerts, deduplication, kill switches and incident steps. Not for finding the cause of one bug (`principle-fix-root-causes`), container health probes (`containers-and-deploy`) or grading model answers (`ai-evals`)."
---

# Observability

One idea: every signal answers a question someone will act on; anything else is noise or cost.

> **Kind:** procedure, model-invoked. **Role:** operator's designer; creating or changing live alerts, routes and dashboards, and sending test notifications, wait for the user's authorization.

## 1. Start from the questions

Read what already exists: instrumentation, dashboards, alert rules, notification channels, scripts and hooks that already send messages. Then write the questions: is it healthy for users, where is the bottleneck, what changed, what should the reader do. For each service pick indicators users feel (success ratio, latency percentile, freshness for pipelines, queue age for workers) and a target over a window.

Done when: each question names its audience, and each indicator its exact numerator, denominator and target.

## 2. Instrument

- Structured logs with operation name, request or trace ID and outcome. No secrets, tokens or personal data.
- Metric labels take a small fixed set of values. A user ID, URL with IDs, email or error message as a label multiplies series and cost; put it in logs or traces.
- Latency goes in histograms, not averages or per-instance quantiles.
- Propagate trace context across HTTP calls and queue messages, or the trace stops at the first boundary.
- A missing value is not zero. Show "no data" as such, and alert on absence.

Done when: one real request can be found in logs by its ID, and the new series appear in the backend with the expected label values.

## 3. Build the dashboard

Top row: the indicators against their targets. Then traffic, errors and latency by dependency, then saturation, then the failures specific to this system (lag, replication, shard state). Every panel has a title, unit and the question it answers; cut the rest. Inspect an existing dashboard for its schema, variables and naming before generating JSON. Read [references/promql-and-dashboards.md](references/promql-and-dashboards.md) when writing queries or dashboard JSON.

Done when: the dashboard loads with real data, each panel was compared with a direct query, and the JSON is versioned where the project keeps it.

## 4. Alert on symptoms

Page only for user harm that needs a person now; everything else is a ticket or a panel. Every alert has an owner, a first action and a runbook link. Read [references/alerts-and-routing.md](references/alerts-and-routing.md) when writing alert rules, routing or notification policy.

Done when: each rule was seen to fire on real or synthetic bad data and to clear afterwards, or it is reported as untested.

## 5. Route and reduce noise

Inventory sources and channels first. For each event: who needs it, how fast, interrupt, digest or only log. Merge duplicates to one summary with one owner and one primary channel, with a fallback. Fix the flapping source before adding a silence.

Done when: every event family has a row (source, severity, channel, owner, action), and the suppressed ones are listed.

## 6. Watch long-running workers and agents

Besides service signals: task success rate, retries per task, time to recover, cost per successful task and failures by class. Give them hard timeouts, retry and spend budgets, least-privilege credentials, an audit log for high-risk actions and a tested way to stop them. Read [references/coding-agent-tracing.md](references/coding-agent-tracing.md) when turning a coding agent's hooks or transcripts into traces. When failures spike: freeze the rollout, keep representative traces, isolate the failing path, make the smallest fix, rerun the checks, resume gradually.

Done when: the stop command was exercised, and each budget has a value and an alert.

## Gotchas

- `sum(rate(x[5m]))` is right; `rate(sum(x)[5m:])` hides counter resets.
- Averaging percentiles across instances produces a meaningless number.
- An alert on a query that returns nothing never fires; a renamed metric silences it.
- An error ratio with no traffic is `NaN` or empty, not zero.
- The monitoring system needs its own outside check, or silence looks like health.
- A notification body can carry secrets and personal data to a chat tool; send links and IDs.

## Quick Decision Checklist

- [ ] Each signal tied to a question and a reader
- [ ] Labels bounded; no secrets or personal data
- [ ] Panels have units and were checked against queries
- [ ] Alerts fire on symptoms, have owner and action, and were tested
- [ ] One event, one primary notification
- [ ] Live changes and test messages authorized

Sources and licences: [references/sources.md](references/sources.md), read when auditing where a rule came from.
