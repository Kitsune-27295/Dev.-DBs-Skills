# Rootless Podman and Quadlet

Current docs (2026-12) deprecate `podman generate systemd` in favour of Quadlet; check current docs for key names.

## Rootless limits

- Needs `subuid` and `subgid` ranges for the user: `grep "^$USER:" /etc/subuid /etc/subgid`.
- Ports below 1024 need the host sysctl `net.ipv4.ip_unprivileged_port_start` lowered; that is a host policy change,
  so ask first.
- A bind-mounted file appears owned by a different UID inside. `podman unshare` shows and fixes ownership in the user
  namespace; named volumes avoid the problem.
- On SELinux hosts a bind mount needs `:Z` (one container) or `:z` (shared). Never put `:Z` on `$HOME`, `/etc` or any
  directory other programs use: it relabels the files.

## Quadlet

Files go in `~/.config/containers/systemd/` (rootless) or `/etc/containers/systemd/` (rootful).

```ini
# web.container
[Container]
Image=ghcr.io/example/web:1.4.2
PublishPort=127.0.0.1:8080:8080
Volume=web-data.volume:/data
ReadOnly=true
DropCapability=all
HealthCmd=/app/healthcheck
Notify=healthy

[Service]
Restart=on-failure

[Install]
WantedBy=default.target
```

```ini
# web-data.volume (the Podman volume is named systemd-web-data unless VolumeName= is set)
[Volume]
```

```bash
systemctl --user daemon-reload
systemctl --user start web.service
loginctl enable-linger "$USER"   # keeps user services running after logout
```

- The generated units are transient: `systemctl enable` does not work. The generator applies `[Install]` itself.
- `Notify=healthy` needs a health command and delays "started" until healthy; `HealthCmd` runs inside the image.
- `AutoUpdate=registry` needs a fully qualified image name and changes the running version on a timer: use it only when
  unattended updates are wanted.
- A unit that does not appear: `/usr/lib/systemd/system-generators/podman-system-generator --user --dryrun`.

## Pods

`podman pod create --name app -p 8080:8080`, then `podman run --pod app ...`: members share `localhost`, and ports are
published on the pod, not on the containers added to it. `podman kube play` and `podman kube down` replay a Kubernetes
manifest locally.
