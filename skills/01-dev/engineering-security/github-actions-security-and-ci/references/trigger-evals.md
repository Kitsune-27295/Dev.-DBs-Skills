# Trigger evals for `github-actions-security-and-ci`

## Should trigger
1. "Audit our .github/workflows/pr.yml for pull_request_target RCE and GITHUB_TOKEN permission leaks."
2. "Pin all third-party GitHub Actions in ci.yml to commit SHAs and fix this github.event.issue.title script injection."
3. "Set up a CI workflow that builds mobile artifacts cleanly and lets us fetch artifact IDs via gh."
4. "Secure our workflow_run post-processing job with minimal permissions and OIDC."

## Should NOT trigger (near-miss)
1. "Review this PR application Python code for SQL injection and IDOR." -> `interrogate`
2. "Write a Conventional Commit message and rebase our stacked PRs." -> `git-branch-and-pull-requests`
3. "Build a multi-stage Dockerfile for our Node app." -> `docker-and-podman`
