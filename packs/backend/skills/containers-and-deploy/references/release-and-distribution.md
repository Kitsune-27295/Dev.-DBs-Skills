# Releasing to others

Tool behaviour as of 2026-12; check current docs.

## Making a private project public

Publishing cannot be undone: assume anything pushed is copied. Work in a separate copy and get authorization before
creating the public repository or pushing.

1. Export the files without `.git` (`git archive HEAD | tar -x -C ../public`) and start a new history. Cleaning the old
   history is easy to get wrong.
2. Remove `.env`, keys, certificates, dumps, logs, customer data, internal hostnames, addresses and emails. Replace with
   documented placeholders in `.env.example`.
3. Run a secret scanner, then read the diff of file names yourself. A found secret is rotated, not only deleted.
4. Check that every dependency and copied file may be redistributed; choose a licence with the owner.
5. Have a fresh reviewer scan the copy, build it from a clean machine with only the public instructions, and stop
   after 3 failed rounds.

## Windows installer for a Python app (Nuitka and Inno Setup)

Ask for name, version, publisher, executable, folders and icon; do not invent them.

```bash
python -m nuitka --mode=standalone --windows-console-mode=disable --lto=yes --report=report.xml main.py
```

- Ship the standalone folder inside an installer; it starts faster than one-file, which unpacks first.
- Nuitka's MinGW64 does not support Python 3.13 or later without an experimental flag; use current MSVC.
- Shrink by evidence: read `report.xml` and the largest files, then drop unused plugins and packages, and prefer
  headless variants. Excluding a module that is imported lazily fails only at run time, so retest every feature.
- Keep `*.dist-info/METADATA` and `entry_points.txt`: `importlib.metadata` reads them.
- Avoid UPX (antivirus false positives). Code signing needs the owner's certificate and authorization.
- The Visual C++ runtime must match the architecture of the build (x86 or x64).
- In Inno Setup: keep one `AppId` for the life of the product; for 64-bit builds use
  `ArchitecturesInstallIn64BitMode=x64compatible`; do not add `[UninstallDelete]` on `{app}\*`, which deletes files the
  user put there; ask for admin only when the install location needs it.
- Test on a clean Windows machine without Python.

## Flox (reproducible developer tools, no container)

`flox init`, `flox install <pkg>`, `flox activate -- <command>`; commit `.flox/`. The manifest has `[install]`,
`[vars]`, `[hook] on-activate` (sourced by bash on every activation: keep it fast and safe to repeat) and `[profile]`
(sourced by the user's shell: put functions and aliases here). Store venvs and data under `$FLOX_ENV_CACHE`. No secret
values in the manifest.

## Uncloud (Compose over a WireGuard mesh of your own machines)

`uc` commands act on the live cluster of the current context (`uc ctx ls`). Compose extensions: `x-ports`
(`app.example.com:8000/https`; host-bound TCP or UDP uses `@host`), `x-machines` for placement, `x-caddy` for proxy
config. The Caddyfile is generated: change it through those, never by hand. An external LAN device can be proxied by
attaching a `--caddyfile` to a no-op service; `tls_insecure_skip_verify` disables certificate checking, so limit it to
that device and say so.
