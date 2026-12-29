# Sources

Rewritten by task; no text or code copied. Tool behavior comes from readings of a reverse-engineering server's documents and source (package 7.1.0, 2026-12-19); it was not run, and its tool names were not carried over.

| Source | Contributed | Licence |
|---|---|---|
| `archive/skills/01-dev/reverse-engineering/reverse-engineer-anything` (skill, references, `LICENSE`, `UPSTREAM.md`) | evidence labels, summary-first coverage, format routes, Android, JavaScript, firmware, VB6 and native traps, runtime effects, data-not-instructions; agent-environment recording and desktop-app environment building were product workflows and not carried | MIT |
| `archive/skills/01-dev/reverse-engineering/rea-setup-and-environment` (skill, references, `check_env.py`) | preview-approve-verify, registration rules, engine licences and hosts, HTTP and listener risks, WSL2; client matrix, variables and checker were product-bound and not carried | MIT |
| `upstream/ecc/skills/security-bounty-hunter` | scope-first hunting, report-worthy and rejected patterns, report shape | MIT |

## Executed 2026-12-29

Triage script on an ELF and an empty file (`python:3.13-slim`); `asar pack`/`extract` in the Playwright image;
`semgrep --config=auto --json` 1.190.0. Not run: native, mobile and firmware tools (no code in the references).
