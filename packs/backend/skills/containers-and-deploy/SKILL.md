---
name: containers-and-deploy
description: "Use when writing or reviewing a Dockerfile or compose file, running Podman or Kubernetes, rolling a release out or back, fixing a container that will not start or stop, or shipping an installer or public release. Covers image hardening, build secrets, ports, health checks, rollback and release gates. Not for dashboards (`observability`), router or VPN setup (`networking`) or replacing an API with callers (`principle-migrate-callers-then-delete-legacy-apis`)."
---

# Containers and deploy

One idea: build one immutable artifact, prove it runs as it will run in production, and know how to go back before going forward.

> **Kind:** procedure, model-invoked. **Role:** release engineer; anything that pushes, deploys, publishes or deletes data waits for the user's authorization.

## 1. Find what runs it today

Read the existing container files, CI workflow, orchestrator manifests and deploy script before writing anything. Note who else writes to the same database or volume, how the current version is rolled back, and which commands reach a live system (`docker context ls`, `kubectl config current-context`, `uc ctx ls`). A command meant for a laptop runs against whichever context is selected.

Done when: the runtime, the target context and the current rollback path are written down, or named as unknown.

## 2. Build the image

- Multi-stage; the last stage holds runtime files only. `USER` counts only in that last stage.
- Copy manifests and lockfiles and install before copying source; add `.dockerignore` (`.git`, `.env`, keys, `secrets/`, local dependency folders).
- A secret in `ARG`, `ENV` or a copied file stays in the image. Use `RUN --mount=type=secret,id=...` (BuildKit).
- Pin the base by tag, and by digest where builds must repeat; then plan how the digest gets updated, or patches stop arriving.
- Use the exec form (`CMD ["app"]`). The shell form makes a shell PID 1, which may not forward `SIGTERM`, so every stop waits out the grace period and is killed.
- Listen on `0.0.0.0` inside the container; `127.0.0.1` is unreachable through a published port.

Read [references/dockerfile-and-compose.md](references/dockerfile-and-compose.md) when writing or reviewing a Dockerfile or compose file.

Done when: the image builds, `docker image inspect` shows a non-root user, and no secret appears in `docker history --no-trunc`.

## 3. Compose and single hosts

- `"5432:5432"` publishes on every interface, and on Linux Docker's rules bypass `ufw`. Omit `ports` for internal services, or bind `127.0.0.1:5432:5432`.
- `depends_on` alone only orders starts. Use `condition: service_healthy` with a `healthcheck`, and still make the app retry its connections with a bound.
- An unhealthy container is not restarted by plain Docker or Compose; `restart:` reacts to exit, not to health.
- `docker compose down -v` deletes named volumes. Treat it as data deletion.

Read [references/podman-quadlet.md](references/podman-quadlet.md) when the host runs rootless Podman, uses SELinux or manages containers with systemd.

Done when: `docker compose config --quiet` passes, only intended ports are published, and data lives in named volumes with a tested backup or an explicit "disposable".

## 4. Orchestrators

Read [references/kubernetes.md](references/kubernetes.md) when writing or debugging Kubernetes manifests (probes, resources, secrets, ingress).

Done when: every workload has resource requests, a readiness signal and a graceful-shutdown path, or the reason it needs none.

## 5. Roll out and back

| Strategy | Needs | Way back |
|---|---|---|
| Rolling | old and new run together | redeploy previous artifact |
| Blue-green | double capacity, shared data compatible with both | switch traffic back |
| Canary | traffic splitting and per-version metrics | route 0% to the new one |

- Deploy the artifact CI tested, identified by digest or commit; do not rebuild per environment.
- Rolling back the code does not roll back the schema. Migrations follow expand, migrate, contract (`principle-migrate-callers-then-delete-legacy-apis`), run as one job, not once per replica.
- Write the abort signal before deploying: which metric, which threshold, how long to watch.

Read [references/release-and-distribution.md](references/release-and-distribution.md) when publishing a private project as open source, building a Windows installer for a Python app, or using Flox or Uncloud.

Done when: the previous artifact is identified, the rollback command is written, and the user has authorized the deploy.

## 6. Verify on the running system

Query the health endpoint and the version it reports, exercise one real request, read the logs since the start, and stop the container once to see that it exits quickly and cleanly (exit 137 means it was killed: by the stop timeout or out of memory).

Done when: the observed version equals the intended one and a real request succeeded, or the rollback ran and was verified the same way.

## Gotchas

- `apt-get clean` in a later `RUN` does not shrink the image; clean in the layer that created the files.
- PostgreSQL 18 images moved the data volume to `/var/lib/postgresql`; 17 and earlier use `/var/lib/postgresql/data` (check the image docs for your tag).
- `/docker-entrypoint-initdb.d` scripts run only on an empty data directory.
- An anonymous volume over `node_modules` keeps stale dependencies after the lockfile changes; recreate it.
- A Linux container proves nothing about macOS or Windows behaviour.
- Host and container may not see each other's file locks on a shared bind mount (seen with Docker Desktop on Windows, 2026-12); let one side write.

## Quick Decision Checklist

- [ ] Target context checked before any command that changes it
- [ ] Non-root final stage, no secret in layers, exec-form command
- [ ] Only intended ports published
- [ ] Rollback artifact and command known; schema change is backward compatible
- [ ] Deploy, push and data deletion authorized
- [ ] Verified by a real request on the running version

Sources and licences: [references/sources.md](references/sources.md), read when auditing where a rule came from.
