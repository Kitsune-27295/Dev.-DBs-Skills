# Rootless Podman, Pods, SELinux & Quadlet Guide

Read when running OCI containers without a root daemon, grouping containers into pods, mounting host directories under SELinux, or managing services via systemd.

## Contents
- Rootless setup and unprivileged ports
- Pods and network namespace sharing
- Declarative systemd Quadlets (replaces deprecated `generate systemd`)
- Volumes, SELinux labels, Compose, and Buildah

## Rootless setup and unprivileged ports

Rootless Podman executes inside user namespaces without root privileges or a background socket daemon:

```bash
# Verify user namespaces & subuid/subgid ranges exist
cat /proc/sys/user/max_user_namespaces
grep "^$USER:" /etc/subuid /etc/subgid
podman unshare cat /proc/self/uid_map
```

- Rootless processes cannot bind privileged ports (`< 1024`) by default. Bind application listeners to `>= 1024` (e.g., `-p 8080:8080`) or configure `net.ipv4.ip_unprivileged_port_start` explicitly as host policy.

## Pods and network namespace sharing

A Podman pod groups containers that share loopback networking (`localhost`) and IPC while running each process in its own image:

```bash
podman pod create --name app-pod -p 8080:8080
podman run -d --pod app-pod --name web my-web:1.0
podman run -d --pod app-pod --name api my-api:1.0
# web reaches api on 127.0.0.1:<api-port> without exposing api publicly
```

Export pod topologies as Kubernetes manifests (`podman generate kube app-pod > app-pod.yaml`) or tear down/replay declaratively (`podman kube play` / `podman kube down`).

## Declarative systemd Quadlets (replaces deprecated `generate systemd`)

Upstream Podman marks `podman generate systemd` **deprecated** in favor of **Quadlet** generator files placed in `~/.config/containers/systemd/` (rootless) or `/etc/containers/systemd/` (rootful).

```ini
# ~/.config/containers/systemd/webapp.container
[Unit]
Description=Example Web App Container

[Container]
Image=ghcr.io/example/webapp:1.2.0
PublishPort=8080:8080
Volume=webapp-data.volume:/data:Z
ReadOnly=true
DropCapability=ALL

[Service]
Restart=on-failure

[Install]
WantedBy=default.target
```

Activate after creating or editing Quadlet files (and enable lingering so user services survive logout):

```bash
systemctl --user daemon-reload
systemctl --user start webapp.service
loginctl enable-linger "$USER"
```

## Volumes, SELinux labels, Compose, and Buildah

- **SELinux bind mounts:** append `:Z` (private exclusive label for a single container) or `:z` (shared label across multiple containers) on host bind mounts—never apply `:Z` directly to `$HOME` or `/etc`, which relabels system/home files!
- **Named volumes over host paths:** prefer named volumes (`podman volume create`) when portability across rootless UID mappings matters.
- **Compose tooling:** enable the rootless user socket (`systemctl --user enable --now podman.socket`, `DOCKER_HOST=unix://$XDG_RUNTIME_DIR/podman/podman.sock`) for Docker Compose CLI compatibility, or run `podman compose` with a clean `compose.yaml`.
- **OCI builds:** `podman build` delegates to Buildah under the hood and reads `Containerfile` or `Dockerfile` identically (`--target` for multi-stage production targets).
