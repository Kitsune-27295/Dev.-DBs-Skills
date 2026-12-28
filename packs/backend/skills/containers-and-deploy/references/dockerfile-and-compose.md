# Dockerfile and Compose

Version-dependent details below were current in 2026-12; check current docs.

## Dockerfile (Python; the same shape fits other runtimes)

```dockerfile
# syntax=docker/dockerfile:1
FROM python:3.12-slim AS deps
WORKDIR /app
COPY requirements.txt .
RUN mkdir /install && pip install --no-cache-dir --prefix=/install -r requirements.txt

FROM python:3.12-slim
WORKDIR /app
RUN useradd --uid 10001 --no-create-home app
COPY --from=deps /install /usr/local
COPY . .
USER 10001
HEALTHCHECK --interval=10s --timeout=3s --start-period=5s \
  CMD ["python", "-c", "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/', timeout=2)"]
CMD ["python", "-m", "http.server", "8000"]
```

- A numeric `USER` lets an orchestrator verify the user is not root.
- The health command must exist in the image: slim and distroless images often have no `curl` or `wget`.
- Keep application files owned by root and readable by the app; give it write access only to the paths it writes.
- Static binaries fit a distroless `static` image (`:nonroot` tag). Musl (`alpine`) can force source builds of Python wheels or break native addons.
- A private registry token: `RUN --mount=type=secret,id=npmrc,target=/root/.npmrc npm ci`, built with
  `docker build --secret id=npmrc,src=$HOME/.npmrc .`
- PID 1 gets no default signal handling. Handle `SIGTERM` in the app, or run with an init (`docker run --init`,
  Compose `init: true`), which also reaps zombie children.

## Compose, hardened

```yaml
services:
  api:
    build: .
    init: true
    read_only: true
    tmpfs: [/tmp]
    cap_drop: [ALL]
    security_opt: ["no-new-privileges:true"]
    pids_limit: 200
    mem_limit: 256m
    ports: ["127.0.0.1:8000:8000"]
    secrets: [db_password]
    depends_on:
      db: {condition: service_healthy}
    networks: [front, back]
    logging: {driver: json-file, options: {max-size: "10m", max-file: "3"}}
  db:
    image: postgres:18
    environment:
      POSTGRES_PASSWORD_FILE: /run/secrets/db_password
    secrets: [db_password]
    volumes: ["pgdata:/var/lib/postgresql"]
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -h 127.0.0.1 -U postgres"]
      interval: 5s
      retries: 10
    networks: [back]
networks:
  front: {}
  back: {internal: true}
volumes:
  pgdata: {}
secrets:
  db_password:
    file: ./secrets/db_password.txt
```

- `internal: true` cuts the network off from outside; `api` needs the second network to be reachable.
- Probe the database over TCP (`-h 127.0.0.1`): during first initialization the server answers only on the socket, so
  a socket probe can report healthy too early.
- File-based secrets appear under `/run/secrets/`. The file on the host is still plain text: restrict it and keep it
  out of git. An environment variable is visible in `docker inspect`.
- `cap_add: [NET_BIND_SERVICE]` only when a non-root process must bind below 1024.
- Never mount `/var/run/docker.sock` into a workload, and avoid `privileged` and `network_mode: host`: each gives the
  container control of the host or removes its network boundary.
- `docker-compose.override.yml` is loaded automatically. Keep bind mounts and debug ports there and deploy with explicit
  `-f` files, so they never reach production.

## Testing an installer in a container

Mount the source read-only, copy it into a `tmpfs` work directory, set `network_mode: none`, pass no host credentials,
and default to a dry run. Test macOS and Windows on their own runners.
