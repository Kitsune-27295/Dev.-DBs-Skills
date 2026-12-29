# Alerts and routing

## Burn-rate alerts

Burn rate is the observed error ratio divided by the allowed one (`1 - target`). Starting points for a 99.9% target from
the Google SRE workbook; each alert requires both windows above the rate:

| Severity | Long / short window | Burn rate | Budget used |
|---|---|---|---|
| page | 1h / 5m | 14.4 | 2% |
| page | 6h / 30m | 6 | 5% |
| ticket | 3d / 6h | 1 | 10% |

```yaml
groups:
  - name: api-slo
    rules:
      - alert: ApiErrorBudgetFastBurn
        expr: |
          job:http_error_ratio:rate1h{job="api"} > (14.4 * 0.001)
          and job:http_error_ratio:rate5m{job="api"} > (14.4 * 0.001)
        labels: {severity: page}
        annotations: {summary: "API burning error budget fast", runbook_url: "https://example.com/runbooks/api"}
```

(The two recording rules named above must exist.) With little traffic one failure can page: add synthetic traffic, group
small services, or lengthen the window.

## Rule hygiene

- `for:` delays firing and ignores short spikes; a gap in data resets it.
- Add an `absent()` or `up == 0` alert for the signals that matter.
- Test with `promtool check rules` and `promtool test rules`.
- Keep a heartbeat alert that always fires and is expected by an outside service; when it stops, alerting is broken.

## Alertmanager

Defaults: `group_wait` 30s, `group_interval` 5m, `repeat_interval` 4h.

- `group_by` decides what becomes one message: by alert name and service, not by instance.
- Routes are tried in order and stop at the first match unless `continue: true`.
- Inhibition mutes consequences when the cause fires; a label missing on both sides counts as equal in `equal:`, which can
  mute far more than intended.
- Silences need an owner, a reason and an end.

## Severity and channel

| Class | Examples | Handling |
|---|---|---|
| critical | users failing, security event, broken main branch, failed deploy | interrupt now |
| high | review or decision blocking someone | same day |
| medium | state changes, comments | digest |
| low | repeated successes, routine churn | log only |

When the cost of interrupting is unclear, start with a digest. Deduplicate the same event arriving from several tools by
a stable key (repository, item, event type) before adding a channel. A sender that retries must be safe to receive twice.

Report a notification review as: current sources and channels, duplicates and gaps, the routing table, what to suppress
and merge, and the next change.
