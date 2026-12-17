#!/usr/bin/env python3
"""Static security and layer-cache linter for Dockerfiles, Containerfiles, and Compose YAML.

Run: python scripts/container_lint.py [--json] <file-or-dir> ...
     python scripts/container_lint.py --selftest
Standard library only. Reports CRITICAL/HIGH/MEDIUM/LOW findings with line numbers.
"""

from __future__ import annotations

import json
import pathlib
import re
import sys
import tempfile
from dataclasses import asdict, dataclass

SECRET_VAR_RE = re.compile(
    r"(?:^|_)(?:SECRET|TOKEN|PASSWORD|PASSWD|PRIVATE_KEY|API_KEY|ACCESS_KEY|AUTH_KEY)(?:=|\s|$)",
    re.I,
)
LOCKFILE_RE = re.compile(
    r"(package(?:-lock)?\.json|yarn\.lock|pnpm-lock\.yaml|pyproject\.toml|uv\.lock|requirements.*\.txt|Cargo\.(?:toml|lock)|go\.(?:mod|sum))",
    re.I,
)
BROAD_COPY_RE = re.compile(r"^\s*(?:COPY|ADD)\s+(?:--[^\s]+\s+)*\.\s+", re.I)


@dataclass(frozen=True)
class Finding:
    file: str
    line: int
    severity: str
    code: str
    message: str


def _logical_dockerfile_lines(text: str) -> list[tuple[int, str]]:
    out: list[tuple[int, str]] = []
    buf = ""
    start_ln = 1
    for idx, raw in enumerate(text.splitlines(), 1):
        stripped = raw.strip()
        if not buf and (not stripped or stripped.startswith("#")):
            continue
        if not buf:
            start_ln = idx
        if raw.rstrip().endswith("\\"):
            buf += raw.rstrip()[:-1] + " "
        else:
            out.append((start_ln, (buf + raw).strip()))
            buf = ""
    if buf:
        out.append((start_ln, buf.strip()))
    return out


def lint_dockerfile(path: pathlib.Path, text: str) -> list[Finding]:
    findings: list[Finding] = []
    fname = path.as_posix()
    stages: list[dict[str, object]] = []
    copied_lockfile = False

    for ln, cmd in _logical_dockerfile_lines(text):
        upper = cmd.upper()
        if upper.startswith("FROM "):
            stages.append({"line": ln, "user": False, "healthcheck": False, "scratch": False})
            image = cmd.split()[1] if len(cmd.split()) > 1 else ""
            image_ref = image.split("@")[0]
            if ":latest" in image_ref.lower() or (":" not in image_ref and image_ref.lower() != "scratch" and not image_ref.startswith("$")):
                findings.append(Finding(fname, ln, "HIGH", "IMG_UNPINNED", f"Image '{image}' uses :latest or lacks an explicit version tag"))
            if "distroless" in image_ref.lower() and ":nonroot" in image_ref.lower():
                stages[-1]["user"] = True
            if image_ref.lower() == "scratch":
                stages[-1]["scratch"] = True
            copied_lockfile = False
        elif upper.startswith("USER "):
            val = cmd.split(None, 1)[1].strip().lower()
            if val in {"0", "root", "0:0", "root:root"}:
                findings.append(Finding(fname, ln, "HIGH", "USER_ROOT", f"Explicit root user '{val}' weakens runtime isolation"))
            elif stages:
                stages[-1]["user"] = True
        elif upper.startswith("HEALTHCHECK "):
            if stages:
                stages[-1]["healthcheck"] = True
        elif upper.startswith(("ENV ", "ARG ")):
            decl = cmd.split(None, 1)[1]
            var_name = decl.split("=", 1)[0].split()[0]
            if SECRET_VAR_RE.search(var_name) and not upper.startswith("ARG "):
                findings.append(Finding(fname, ln, "CRITICAL", "SECRET_IN_ENV", f"ENV '{var_name}' persists in image config; inject secrets at runtime or via --mount=type=secret"))
            elif SECRET_VAR_RE.search(var_name):
                findings.append(Finding(fname, ln, "HIGH", "SECRET_IN_ARG", f"ARG '{var_name}' may appear in layer history; prefer BuildKit --mount=type=secret"))
        elif upper.startswith(("COPY ", "ADD ")):
            if LOCKFILE_RE.search(cmd):
                copied_lockfile = True
            elif BROAD_COPY_RE.match(cmd) and not copied_lockfile:
                findings.append(Finding(fname, ln, "MEDIUM", "CACHE_BUST_COPY", "Broad COPY/ADD '.' appears before dependency manifest copy; copy lockfiles first"))
            if upper.startswith("ADD ") and not re.search(r"\.(?:tar|tgz|gz|bz2|xz)\b", cmd, re.I):
                findings.append(Finding(fname, ln, "LOW", "PREFER_COPY", "Prefer COPY over ADD unless auto-extracting a local archive"))
        elif upper.startswith("RUN "):
            if ("apt-get install" in cmd or "apt install" in cmd) and "/var/lib/apt/lists" not in cmd:
                findings.append(Finding(fname, ln, "LOW", "APT_CACHE_LEFT", "Clean /var/lib/apt/lists/* in the same RUN layer as apt-get install"))

    if stages:
        final = stages[-1]
        if not final["user"] and not final["scratch"]:
            findings.append(Finding(fname, int(final["line"]), "CRITICAL", "NO_NONROOT_USER", "Final image stage lacks a non-root USER instruction"))
    return findings


def lint_compose(path: pathlib.Path, text: str) -> list[Finding]:
    findings: list[Finding] = []
    fname = path.as_posix()
    lines = text.splitlines()
    in_services = False
    service_indent: int | None = None
    cur_service: str | None = None
    cur_line = 1
    svc_flags: dict[str, bool] = {}

    def flush_service() -> None:
        if cur_service and not svc_flags.get("healthcheck"):
            findings.append(Finding(fname, cur_line, "MEDIUM", "COMPOSE_NO_HEALTHCHECK", f"Service '{cur_service}' declares no healthcheck"))
        if cur_service and not svc_flags.get("limits"):
            findings.append(Finding(fname, cur_line, "LOW", "COMPOSE_NO_LIMITS", f"Service '{cur_service}' declares no memory/cpu resource limits"))

    for ln, raw in enumerate(lines, 1):
        stripped = raw.strip()
        if not stripped or stripped.startswith("#"):
            continue
        indent = len(raw) - len(raw.lstrip(" "))
        if indent == 0:
            if cur_service:
                flush_service()
                cur_service = None
            in_services = stripped.startswith("services:")
            service_indent = None
            continue
        if not in_services:
            continue
        if service_indent is None and stripped.endswith(":"):
            service_indent = indent
        if service_indent is not None and indent == service_indent and stripped.endswith(":"):
            flush_service()
            cur_service = stripped[:-1].strip()
            cur_line = ln
            svc_flags = {"healthcheck": False, "limits": False}
            continue

        if re.match(r"image:\s*[^\s]+:latest\b", stripped, re.I):
            findings.append(Finding(fname, ln, "HIGH", "COMPOSE_LATEST_TAG", f"Pin explicit version tag instead of :latest ({stripped})"))
        if re.match(r"privileged:\s*true\b", stripped, re.I):
            findings.append(Finding(fname, ln, "CRITICAL", "COMPOSE_PRIVILEGED", "Avoid privileged: true; grant minimal cap_add capabilities instead"))
        if re.match(r"network_mode:\s*[\"']?host\b", stripped, re.I):
            findings.append(Finding(fname, ln, "HIGH", "COMPOSE_HOST_NET", "network_mode: host bypasses network isolation"))
        if "/var/run/docker.sock" in stripped:
            findings.append(Finding(fname, ln, "CRITICAL", "COMPOSE_DOCKER_SOCK", "Mounting docker.sock exposes full host root-equivalent control"))
        if stripped.startswith("healthcheck:"):
            svc_flags["healthcheck"] = True
        if stripped.startswith(("mem_limit:", "cpus:", "limits:")):
            svc_flags["limits"] = True
    flush_service()
    return findings


def scan_paths(paths: list[str]) -> list[Finding]:
    found: list[Finding] = []
    for raw in paths:
        p = pathlib.Path(raw)
        if not p.exists():
            raise FileNotFoundError(f"Path not found: {raw}")
        targets = [p] if p.is_file() else sorted(f for f in p.rglob("*") if f.is_file())
        for f in targets:
            name = f.name.lower()
            if name == "dockerfile" or name.startswith("dockerfile.") or name == "containerfile" or name.startswith("containerfile."):
                found.extend(lint_dockerfile(f, f.read_text(encoding="utf-8")))
            elif name in {"compose.yml", "compose.yaml", "docker-compose.yml", "docker-compose.yaml"}:
                found.extend(lint_compose(f, f.read_text(encoding="utf-8")))
    return found


def selftest() -> int:
    good_df = (
        "FROM python:3.12-slim AS builder\nWORKDIR /app\n"
        "COPY requirements.txt .\nRUN pip install --no-cache-dir -r requirements.txt\n"
        "COPY . .\n"
        "FROM python:3.12-slim AS runtime\nRUN useradd -r appuser\n"
        "COPY --from=builder /app /app\nUSER appuser\n"
    )
    bad_df = (
        "FROM python:latest\nENV API_SECRET=12345\n"
        "COPY . .\nRUN apt-get update && apt-get install -y curl\n"
    )
    good_compose = (
        "services:\n  api:\n    image: ghcr.io/org/api:1.2.0\n"
        "    healthcheck:\n      test: ['CMD', 'true']\n    mem_limit: 256m\n"
    )
    bad_compose = (
        "services:\n  web:\n    image: nginx:latest\n    privileged: true\n"
        "    volumes:\n      - /var/run/docker.sock:/var/run/docker.sock\n"
    )
    with tempfile.TemporaryDirectory() as tmp:
        root = pathlib.Path(tmp)
        (root / "Dockerfile.good").write_text(good_df, encoding="utf-8")
        (root / "Dockerfile.bad").write_text(bad_df, encoding="utf-8")
        (root / "compose.good").write_text(good_compose, encoding="utf-8")
        (root / "compose.bad").write_text(bad_compose, encoding="utf-8")
        assert lint_dockerfile(root / "Dockerfile.good", good_df) == [], "Expected good Dockerfile to pass"
        bad_df_codes = {f.code for f in lint_dockerfile(root / "Dockerfile.bad", bad_df)}
        assert {"IMG_UNPINNED", "SECRET_IN_ENV", "CACHE_BUST_COPY", "APT_CACHE_LEFT", "NO_NONROOT_USER"} <= bad_df_codes
        assert lint_compose(root / "compose.good", good_compose) == [], "Expected good compose to pass"
        bad_c_codes = {f.code for f in lint_compose(root / "compose.bad", bad_compose)}
        assert {"COMPOSE_LATEST_TAG", "COMPOSE_PRIVILEGED", "COMPOSE_DOCKER_SOCK", "COMPOSE_NO_HEALTHCHECK"} <= bad_c_codes
    print("container_lint --selftest: OK")
    return 0


def main(argv: list[str]) -> int:
    if argv == ["--selftest"]:
        return selftest()
    as_json = "--json" in argv
    args = [a for a in argv if a != "--json"]
    if not args:
        print("Usage: python scripts/container_lint.py [--json] <Dockerfile|compose.yml|dir> ... | --selftest", file=sys.stderr)
        return 2
    try:
        findings = scan_paths(args)
    except FileNotFoundError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2
    if as_json:
        print(json.dumps([asdict(f) for f in findings], indent=2))
    else:
        for f in findings:
            print(f"{f.file}:{f.line}: {f.severity} {f.code} {f.message}")
        if not findings:
            print("OK: no findings")
    return 1 if any(f.severity in {"CRITICAL", "HIGH"} for f in findings) else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
