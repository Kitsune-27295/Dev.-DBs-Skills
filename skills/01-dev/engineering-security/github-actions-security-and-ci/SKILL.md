---
name: github-actions-security-and-ci
description: "Author, audit, and harden GitHub Actions workflows (.github/workflows/*.yml): eliminate ${{ }} shell/script injection via env vars, stop pull_request_target/workflow_run RCE on untrusted fork checkouts, enforce top-level least-privilege GITHUB_TOKEN permissions (permissions: {}), pin third-party actions to full 40-char commit SHAs, protect $GITHUB_ENV/$GITHUB_OUTPUT with random delimiters, use OIDC over static cloud keys, and design reliable matrix/artifact workflows (upload-artifact/download-artifact + gh run download). Not for application code vulnerability reviews (`interrogate`) or git branch workflows (`git-branch-and-pull-requests`). Use when creating, reviewing, or hardening GitHub Actions CI/CD YAML files or build-artifact pipelines."
---

# GitHub Actions Security & CI Pipelines

One idea: **never interpolate untrusted GitHub event expressions directly inside `run:` or `script:` blocks, lock down `GITHUB_TOKEN` to `permissions: {}` at workflow root, and keep privileged triggers isolated from fork code execution.**

> **Scope boundaries:** application code security audits: `interrogate`. Local branch/PR commands: `git-branch-and-pull-requests`.

## 1. Map Triggers & Trust Boundaries First

For every `.github/workflows/*.yml`:
- **Unprivileged (`pull_request`):** fork PRs receive read-only `GITHUB_TOKEN` and no secrets — running repo tests here is safe, assuming no self-hosted runner exposure on a public repo.
- **Privileged (`pull_request_target`, `workflow_run`, `issue_comment`):** runs with base-repo write permissions and secrets! **CRITICAL:** never checkout PR head (`github.event.pull_request.head.sha`) and execute untrusted build/install/test scripts in the same privileged workflow. Split untrusted code execution into `pull_request` (uploading an artifact or JSON status) and let `workflow_run` read strictly validated artifacts without executing code from the fork.

For release pipelines that also sign, notarize or publish, split build, sign and verify into separate jobs with separate secrets (see `references/three-role-signing.md`, read when such a pipeline is designed or audited).

## 2. Eliminate Expression & Env/Output Injection

`${{ ... }}` is expanded as raw text *before* the shell or JS parser runs:
- **Never** inline `github.event.issue.title`, `.pull_request.title`, `.pull_request.body`, `.head.ref`, `.comment.body`, `.commits.*.message`, or `github.head_ref` inside `run:` or `actions/github-script`.
- **Safe fix:** bind the expression to an explicit `env:` variable and reference `"$VAR"` quoted inside the shell script (or `process.env.VAR` in `github-script`):
  ```yaml
  - env:
      PR_TITLE: ${{ github.event.pull_request.title }}
    run: printf '%s\n' "$PR_TITLE"
  ```
- **Guard `$GITHUB_ENV` & `$GITHUB_OUTPUT`:** when appending dynamic multiline strings, use a randomized delimiter heredoc (`EOF_<rand>`) and validate inputs so outside data cannot inject `LD_PRELOAD` / `NODE_OPTIONS` / `PATH`.

## 3. Lock Down Permissions, Secrets, and Supply Chain

- **Minimal `permissions:`:** declare top-level `permissions: {}` (or `contents: read`) and grant write scopes (`pull-requests: write`, `id-token: write`) exclusively on the specific job that needs them. Never leave `permissions` omitted on repos with read-write defaults, and never use `permissions: write-all`.
- **Pin third-party `uses:`:** pin third-party actions to immutable **full 40-character commit SHAs** with trailing `# vX.Y.Z` comments (`@main` or mutable tags like `@v1` allow upstream tag hijack); enable Dependabot `package-ecosystem: "github-actions"` to keep SHAs fresh.
- **Checkout token & secrets hygiene:** set `persist-credentials: false` on `actions/checkout` whenever later steps run untrusted third-party code; prefer OIDC (`id-token: write`) over static long-lived cloud secrets; never echo secrets or enable `set -x` around secret-bearing steps.

## 4. Artifact & Build Workflow Reliability

- Keep composite actions deterministic (`shell: bash` explicit on cross-platform runners, `--locked` / frozen lockfiles).
- Publish build outputs with `actions/upload-artifact@v4`, capturing `steps.<id>.outputs.artifact-id` for downstream jobs or scripted `gh run download <run-id> -n <name>` / REST retrieval.
- Pair `verify-matrix` OS jobs with a final aggregator gate job (`if: ${{ !cancelled() }}` checking `needs.<matrix>.result == 'success'`) so branch protection checks remain stable cleanly.

## Quick Decision Checklist

- [ ] No `${{ github.event.* }}` / `github.head_ref` interpolated inside `run:` or `github-script`?
- [ ] Zero `pull_request_target` / `workflow_run` checking out and running fork code?
- [ ] Top-level `permissions: {}` (or `contents: read`), per-job minimum grants, `persist-credentials: false` where needed?
- [ ] Third-party actions pinned to 40-char commit SHAs with version comments (no `@main` / unpinned tags)?

## Deep references

- [references/sources.md](references/sources.md): synthesis notes from `github-actions-hardening` & `github-actions`. Read when auditing provenance or reading limits.
- [references/trigger-evals.md](references/trigger-evals.md): should-trigger and near-miss eval queries. Read when tuning this skill's description.
- [references/three-role-signing.md](references/three-role-signing.md): release pipeline split into build without secrets, sign without building, verify without secrets; wiring and mutation tests that prove the split; per-download SHA-256 pins and publish hygiene; review points (unpinned signing client, `http://` timestamp, secrets in command-line arguments, action referenced by branch, sandbox-escaping Flatpak permission). Read when a pipeline builds and also signs, notarizes or publishes artifacts, when a signing key or token must live in CI, or when you must test by mutation that a workflow edit cannot hand the build job a secret.
