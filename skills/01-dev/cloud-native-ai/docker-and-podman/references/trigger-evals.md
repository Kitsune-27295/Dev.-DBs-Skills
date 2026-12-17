# Trigger Evals: `docker-and-podman`

> **Scored run, 2026-12-17 (3 runs, 83-skill shuffled catalog, fresh-context `flash` router + deterministic `search_skills`):** should-trigger 2/2 (`dp-1` 3/3, `dp-2` 3/3), near-miss (`dp-nm` -> `mcp-server-architect`) 3/3 avoided false activation.
> **Paired output eval, 2026-12-17 (fresh-context `flash` baseline vs with-skill):** shared checks (`node:latest`, `--mount=type=secret`, lockfile copy order, non-root `USER`, Quadlet vs deprecated `generate systemd`, SELinux `:Z`/`:z`) passed in both arms and were dropped. Discriminating wins with skill: added runtime `HEALTHCHECK`, rootless host checks (`max_user_namespaces`, `/etc/subuid`, `podman unshare`, unprivileged ports >= 1024), and concrete `scripts/container_lint.py` rule codes (`IMG_UNPINNED`, `SECRET_IN_ENV`, `CACHE_BUST_COPY`, `NO_NONROOT_USER`).

## Should Trigger
1. "Optimize this multi-stage Python Dockerfile, shrink image size, and stop running as root."
2. "Review our compose.yaml for missing healthchecks, network isolation, and hardcoded secrets."
3. "Set up a rootless Podman pod managed by systemd Quadlet instead of podman generate systemd."
4. "Fix our Docker build cache bust caused by COPY . . running before npm ci."
5. "Why is my Podman bind mount failing with permission denied on SELinux Fedora?"

## Should NOT Trigger (Near Misses)
1. "Containerize our stdio MCP server and add OAuth 2.1 Streamable HTTP transport." -> `mcp-server-architect`
2. "Audit the security of our whole SaaS codebase, auth boundaries, and database exposure." -> `interrogate` or `database-audit`
3. "Write a GitHub Actions workflow to run pytest across Ubuntu and Windows." -> `correct` or CI tooling
