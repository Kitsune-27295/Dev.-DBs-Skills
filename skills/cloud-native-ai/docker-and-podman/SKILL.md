---
name: docker-and-podman
description: "Design, optimize, harden, and troubleshoot OCI containers across Docker, Docker Compose, and daemonless rootless Podman: multi-stage Dockerfiles/Containerfiles, BuildKit cache/secrets, Compose healthchecks and isolated networks, rootless Podman pods, SELinux labels, and declarative systemd Quadlets. Not for MCP-specific server transport or tool contracts (use mcp-server-architect) or infrastructure deployment/IaC audits alone (use interrogate). Use when writing or reviewing a Dockerfile, Containerfile, compose file, container security posture, or rootless Podman/Quadlet setup."
---

# Docker & Podman Container Engineering

One invariant: **ship minimal multi-stage OCI images running as a non-root user with pinned versions, explicit healthchecks, dropped capabilities, and zero secrets in build layers—preferring daemonless rootless Podman and declarative Quadlets where host policy allows.**

## 1. Pick the runtime and service unit

| Need | Default choice | Why |
|---|---|---|
| Local dev / CI parity with Docker daemon | Docker Engine + BuildKit + Compose | Standard `compose.yaml` + `--mount=type=cache,target=...` |
| Daemonless / rootless Linux host security | Podman + Buildah + `podman pod` | No root daemon; user namespaces map host UIDs safely |
| Managed systemd lifecycle on Linux | Podman **Quadlet** (`.container`, `.pod`) | Declarative unit generation; `podman generate systemd` is deprecated |

## 2. Build minimal, cached, non-root images (`Dockerfile` / `Containerfile`)

1. **Pin base images and cut bloat:** pick exact version tags (`python:3.12-slim`, `node:20-alpine`, `gcr.io/distroless/static-debian12`) and pin `@sha256:...` digests in CI; never use `:latest`.
2. **Order layers by change frequency:** add `.dockerignore` / `.containerignore` (`.git`, `.venv`, `node_modules`, `.env`, test artifacts) first, copy lockfiles/manifests (`package*.json`, `pyproject.toml`, `uv.lock`, `go.mod`) before source code, and install dependencies before `COPY . .`.
3. **Separate build from runtime:** compile or install build toolchains in `AS builder` / `AS deps` stages, then `COPY --from=builder` only runtime artifacts into a minimal runtime stage with no compilers or dev headers.
4. **Clean package caches and guard secrets:** remove package indexes in the same `RUN` step (`rm -rf /var/lib/apt/lists/*` or `apk add --no-cache`) and use `--mount=type=secret` for private registries—never put tokens or keys in `ENV` or `ARG`.
5. **Drop root in the final stage:** create a dedicated system user/group and set `USER <nonroot>` plus an explicit `HEALTHCHECK` (when the orchestrator relies on image health).

Detailed multi-stage templates (Go/Rust, Node/TS, Python): read [references/dockerfile-and-compose.md](references/dockerfile-and-compose.md).

## 3. Harden Compose topologies

- Order startup with `depends_on` + `condition: service_healthy` and define `healthcheck` per service.
- Create explicit `frontend` and `backend` networks; set `internal: true` on backend-only networks and expose only public ingress ports.
- Set runtime hardening defaults: non-root `user`, `read_only: true` (with explicit `tmpfs` for `/tmp`), `cap_drop: [ALL]`, `security_opt: [no-new-privileges:true]`, bounded `mem_limit`/`cpus`, and rotating logging limits; never use `privileged: true`, `network_mode: host`, or mount `/var/run/docker.sock` in production workloads.
- Keep secrets out of inline `environment:` and git; supply runtime env via untracked `env_file` or secret mounts, with a documented `.env.example`.

## 4. Run daemonless rootless Podman & Quadlets

For `subuid`/`subgid` user namespaces, unprivileged port binding (`>= 1024` or `net.ipv4.ip_unprivileged_port_start`), multi-container `podman pod`, SELinux `:Z`/`:z` bind-mount labels, and declarative systemd Quadlets (`~/.config/containers/systemd/*.container`): read [references/podman-rootless-and-quadlet.md](references/podman-rootless-and-quadlet.md).

## 5. Run the deterministic linter before finishing

Run the bundled analyzer (Python stdlib only; no network or external deps) against every created or edited container file:

```bash
python scripts/container_lint.py --selftest
python scripts/container_lint.py Dockerfile compose.yml
```

Add `--json` for machine-readable output. Fix every `CRITICAL` and `HIGH` finding before returning the result.

## Gotchas

- Putting `RUN apt-get clean` or `rm -rf` in a *later* `RUN` instruction leaves the deleted cache baked into the earlier image layer.
- Running `USER nonroot` in an intermediate build stage does not carry over to the next `FROM` stage; verify `USER` sits in the *final* stage.
- Legacy `podman generate systemd` is deprecated upstream; emit Quadlet `.container` / `.pod` units and run `systemctl --user daemon-reload`.
- Mounting local directories on SELinux-enforcing hosts without `:Z` (private) or `:z` (shared) causes `Permission denied` even inside rootless containers.

## Quick Decision Checklist

- [ ] Base image uses explicit pinned version/digest (never `:latest`) and minimal variant (`distroless`/`slim`/`alpine`).
- [ ] `.dockerignore` / `.containerignore` exists and lockfiles copy before application source.
- [ ] Multi-stage build strips build tools; no secrets live in `ENV` or `ARG`.
- [ ] Final stage sets non-root `USER`; runtime config drops capabilities (`cap_drop: [ALL]`) and sets `read_only` + resource limits where applicable.
- [ ] Compose services define healthchecks and explicit isolated networks (`internal: true` for data tiers).
- [ ] For Podman on Linux: rootless user namespaces, SELinux `:Z`/`:z` labels, and Quadlet units verified instead of deprecated `generate systemd`.
- [ ] `python scripts/container_lint.py` passes with zero `CRITICAL`/`HIGH` findings.

## Deep references

- [references/dockerfile-and-compose.md](references/dockerfile-and-compose.md) — read when writing multi-stage builds (Go/Rust, Node/TypeScript, Python) or configuring hardened Compose dev/prod services.
- [references/podman-rootless-and-quadlet.md](references/podman-rootless-and-quadlet.md) — read when deploying rootless Podman containers, pods, SELinux bind mounts, Compose compatibility, or systemd Quadlet units.
- [references/trigger-evals.md](references/trigger-evals.md) — read when testing or tuning this skill's description.
- [references/sources.md](references/sources.md) — read when checking upstream provenance, licence notes, and verified documentation references.
