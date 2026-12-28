# Sources

Read when verifying upstream documentation URLs, licence boundaries, and container claims in `SKILL.md` and `references/`.

| Topic | Source | Retrieved Status |
|---|---|---|
| Podman `generate systemd` deprecation & Quadlet systemd generator | https://docs.podman.io/en/latest/markdown/podman-generate-systemd.1.html and `search_web` (`docs.podman.io`) on 2026-12-17 | Verified via `search_web` summary on 2026-12-17 (deprecated status of `podman generate systemd`, Quadlet `.container`/`.pod` directories and `systemctl daemon-reload`) |
| Docker multi-stage build, Compose hardening & static analysis ideas | `alirezarezvani/claude-skills` (`docker-development`, GitHub API confirmed `license: MIT` on 2026-12-17) | Ideas restated cleanly in own words; no upstream text or script files copied |
| Rootless Podman concepts (userns, pods, SELinux `:Z`/`:z`, Buildah) | User-supplied `podman` skill outline + official Podman documentation architecture | Ideas restated in own words; upstream licence unverified so zero source text reused |

## Claims Not Adopted Without Environment Verification
- Exact kernel `user.max_user_namespaces` defaults and `systemd` version minimums for specific Quadlet keys depend on the target Linux distribution and must be verified on the deployment host.
