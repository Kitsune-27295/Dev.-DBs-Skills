# Multi-Stage Dockerfile & Compose Hardening Patterns

Read when authoring or refactoring `Dockerfile` / `Containerfile` stages (Go/Rust, Node.js/TypeScript, Python) or structuring `compose.yaml` / `docker-compose.yml` across development and production.

## Contents
- Base image selection matrix
- Language multi-stage templates
- Compose service & network hardening
- One workspace shared by host and container

## Base image selection matrix

| Workload | Recommended base | Avoid |
|---|---|---|
| Static binary (Go, Rust, C/C++) | `gcr.io/distroless/static-debian12` or `scratch` | Full `golang:1.22` / `rust` toolchain images at runtime |
| Node.js / TypeScript needing shell or native addons | `node:22-alpine` (or `distroless/nodejs22` if no shell needed) | `node:latest`, `ubuntu` + manual node curl |
| Python (C-extensions / wheels needing glibc) | `python:3.12-slim` (built via builder `pip`/`uv` install) | `python:3.12` full (~1 GB), musl `alpine` when binary wheels fail |

## Language multi-stage templates

### Go static binary

```dockerfile
FROM golang:1.23-alpine AS builder
WORKDIR /src
COPY go.mod go.sum ./
RUN go mod download
COPY . .
RUN CGO_ENABLED=0 GOOS=linux go build -ldflags="-s -w" -o /out/server ./cmd/server

FROM gcr.io/distroless/static-debian12:nonroot
COPY --from=builder /out/server /server
USER nonroot:nonroot
ENTRYPOINT ["/server"]
```

### Node.js / TypeScript

```dockerfile
FROM node:22-alpine AS deps
WORKDIR /app
COPY package.json package-lock.json ./
RUN npm ci

FROM deps AS builder
COPY . .
RUN npm run build && npm prune --omit=dev

FROM node:22-alpine AS runtime
WORKDIR /app
RUN addgroup -g 1001 -S appgroup && adduser -S appuser -u 1001
COPY --from=builder /app/dist ./dist
COPY --from=builder /app/node_modules ./node_modules
COPY package.json ./
USER appuser
EXPOSE 3000
HEALTHCHECK --interval=30s --timeout=3s --start-period=10s CMD wget -qO- http://127.0.0.1:3000/health || exit 1
CMD ["node", "dist/index.js"]
```

### Python (`uv` / virtual environment copy)

```dockerfile
FROM python:3.12-slim AS builder
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

FROM python:3.12-slim AS runtime
WORKDIR /app
RUN groupadd -r appgroup && useradd -r -g appgroup appuser
COPY --from=builder /install /usr/local
COPY src/ ./src/
USER appuser
EXPOSE 8000
HEALTHCHECK --interval=30s --timeout=3s --start-period=10s CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/health')"
CMD ["python", "-m", "uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

## Compose service & network hardening

- **Split networks:** keep database/cache/queue services on `backend: { internal: true }` and attach only web/API proxies to both `frontend` and `backend`.
- **Health-gated startup:** pair `healthcheck` (concrete HTTP/TCP/DB readiness probe) with `depends_on: { db: { condition: service_healthy } }`.
- **Profile / override separation:** reserve `compose.override.yml` or `profiles: [dev]` for bind mounts and debug ports; production keeps named volumes, `restart: unless-stopped`, `cap_drop: [ALL]`, `read_only: true` + `tmpfs: [/tmp]`, and `deploy.resources.limits` (or `mem_limit` / `cpus`).
- **BuildKit secret mounts:** pass private registry auth via `RUN --mount=type=secret,id=npmrc,target=/root/.npmrc ...` instead of `ARG NPM_TOKEN` (BuildKit secrets never enter image layer history).

## One workspace shared by host and container

Observed with Docker Desktop on a Windows host (2026-12-23); repeat the probe on your own platform.

- A file lock held on the host was also granted inside the container: the two sides do not see each other's locks. Let only one side write, and make the tool refuse the mix.
- SQLite in WAL mode took 4 writers and 400 writes inside one container without error, on a Windows bind mount and on a volume. Host and container writing the same database was not tested.
- A tool that records absolute paths or the interpreter at setup is bound to the side that ran setup. Run setup inside the container and check for the mismatch at startup.
