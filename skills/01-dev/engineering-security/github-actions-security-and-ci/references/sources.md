# Sources

Clean-room synthesis (ideas only, pack wording):
- `github-actions-hardening` (`github-copilot`): trust boundary matrix (`pull_request` vs `pull_request_target`/`workflow_run`), `${{ }}` pre-shell expansion injection, `env:` mitigation, `$GITHUB_ENV`/`$GITHUB_OUTPUT` newline injection, `permissions: {}`, 40-char SHA pinning, `persist-credentials: false`, OIDC.
- `github-actions` (`callstack`): composite actions, artifact IDs via `actions/upload-artifact@v4` + `gh run download`, and deterministic CI matrix gate structure.
