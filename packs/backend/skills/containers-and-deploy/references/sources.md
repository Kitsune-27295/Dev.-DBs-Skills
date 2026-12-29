# Sources

Retrieved 2026-12-28. Text and code in this skill are new; no source text was copied.

| Source | Contributed | Licence |
|---|---|---|
| `archive/skills/01-dev/cloud-native-ai/docker-and-podman/SKILL.md` | layer order, final-stage user, Compose hardening, Quadlet | MIT (this repository) |
| `.../docker-and-podman/references/dockerfile-and-compose.md` | multi-stage shape, secret mounts, shared-workspace lock observation | MIT (this repository) |
| `.../docker-and-podman/references/podman-rootless-and-quadlet.md` | rootless limits, SELinux labels, pods; its volume example lacked the `.volume` unit | MIT (this repository) |
| `.../docker-and-podman/references/sources.md` | provenance of the Quadlet claim | MIT (this repository) |
| `.../docker-and-podman/references/trigger-evals.md` | nothing: routing data for the old skill | MIT (this repository) |
| `.../docker-and-podman/scripts/container_lint.py` | nothing carried over; its checks became checklist items | MIT (this repository) |
| `upstream/ecc/skills/deployment-patterns/SKILL.md` | rollout strategies, rollback and readiness gates | MIT (ECC, Affaan Mustafa) |
| `upstream/ecc/skills/docker-patterns/SKILL.md` | port binding, override files, installer test isolation | MIT (ECC) |
| `upstream/ecc/skills/flox-environments/SKILL.md` | Flox manifest sections and commands | MIT (ECC repository; origin Flox) |
| `upstream/ecc/skills/generating-python-installer/SKILL.md` | parameter confirmation, Nuitka plus Inno Setup, metadata caveat; size figures and the uninstall wildcard rejected | MIT (ECC) |
| `upstream/ecc/skills/kubernetes-patterns/SKILL.md` | probes, resources, RBAC, secrets, debugging | MIT (ECC) |
| `upstream/ecc/skills/opensource-pipeline/SKILL.md` | staging copy, new history, sanitize gate, retry limit | MIT (ECC) |
| `upstream/ecc/skills/uncloud/SKILL.md` | `uc` contexts, Compose extensions, external routes | MIT (ECC) |

## Checked against primary docs

- https://docs.docker.com/engine/network/packet-filtering-firewalls/ (published ports bypass ufw)
- https://github.com/docker-library/docs/blob/master/postgres/README.md (PostgreSQL 18 volume path, init scripts)
- https://docs.docker.com/engine/swarm/secrets/ (`/run/secrets`)
- https://docs.podman.io/en/latest/markdown/podman-systemd.unit.5.html (first 100,000 characters)
- https://kubernetes.io/docs/concepts/security/secrets-good-practices/
- https://kubernetes.io/blog/2025/11/11/ingress-nginx-retirement/ (seen through search results)
- https://nuitka.net/user-documentation/user-manual.html
- https://jrsoftware.org/ishelp/topic_setup_architecturesinstallin64bitmode.htm
- https://flox.dev/docs/reference/command-reference/manifest.toml/

Not checked against primary docs: Uncloud behaviour (from its source skill only).

## Executed 2026-12-29

The Dockerfile and Compose file built and ran healthy (Docker 29.9.3, `python:3.12-slim`, `postgres:18`), with the
secret build. `securityContext` passed `ghcr.io/yannh/kubeconform`; the `kubectl` commands ran against a kwok fake
cluster without nodes (`diff` needs a local `diff` binary, absent from that client image). Quadlet files passed the
generator dry run (`quay.io/podman/stable`, Podman 6.2.1). Nuitka command and `git archive` pipe in
`python:3.12-slim` (Linux build). Not run: `systemctl`, `loginctl`, rootless runtime, the Windows installer, Flox,
Uncloud.
