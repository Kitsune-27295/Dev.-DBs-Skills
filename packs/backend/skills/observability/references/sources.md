# Sources

Retrieved 2026-12-28. Text and code are new; no source text was copied.

| Source | Contributed | Licence |
|---|---|---|
| `upstream/ecc/skills/dashboard-builder/SKILL.md` | operator questions first, no vanity panels, panel sets per system | MIT (ECC, Affaan Mustafa) |
| `upstream/ecc/skills/enterprise-agent-ops/SKILL.md` | long-running worker controls, metrics, incident order | MIT (ECC) |
| `upstream/ecc/skills/unified-notifications-ops/SKILL.md` | severity classes, capture to route to collapse, digest default | MIT (ECC) |

The sources are thin on measurement; query, alert and routing facts come from:

- https://prometheus.io/docs/practices/histograms/
- https://prometheus.io/docs/alerting/latest/configuration/ (first 100,000 characters)
- https://grafana.com/docs/grafana/latest/datasources/prometheus/template-variables/
- https://sre.google/workbook/alerting-on-slos/

## Executed 2026-12-29

`prom/prometheus` (promtool 3.17.0): the alert rule passed `check rules` and `test rules`; the three queries and
the fill pattern loaded as recording rules. Not run: Alertmanager, Grafana, queries on real series.
