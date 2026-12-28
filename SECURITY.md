# Security

## Reporting

Report a vulnerability privately through GitHub: *Security* tab, *Report a vulnerability*. Do not open a public
issue. Only the latest release is supported.

## Model

- The server is read-only and speaks stdio. It opens no network port and runs no skill script.
- It reads only files that the loader listed inside `skills/`, plus the domain packs you ask for (`--packs`).
- Some skills carry scripts that an agent may run on your machine when a skill says so, including a localhost server
  (`designing-changes`). Read a skill's `scripts/` before allowing them.
- A skill is instructions an agent will follow: review a pull request that changes one as you review code.
- `upstream/` and `archive/` are inert. Nothing serves or runs them, apart from the mirror sync, which copies files
  and verifies their licence.
- `node bin/cli.mjs install` and `sync` write to disk and run only when you call them.
