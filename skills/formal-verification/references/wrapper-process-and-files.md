# Checker wrappers: processes, files and failure

Rules the bundled tool follows; keep them when changing it or wrapping another tool.

## Start

- A launcher follows absolute and relative symlinks to find its real entry script.
- It probes runtime versions (a failing `--version` counts as absent), runs the first supported one, and otherwise exits 127 naming the requirements.
- On Deno grant only read, write, run and env permissions, with no prompt.
- Scripts run directly without a build step: type check only, strict, erasable syntax, no runtime dependencies.
- Check inputs (config, source file, view file) exist before doing any work.
- Options that belong to one mode are rejected (exit 2) when given to the other, never ignored.
- The default output folder name derives from the theorem with unsafe characters sanitized.

## Output folder

- Refuse an output path that is non-empty, a file or a broken link, before running, keep what is there, and say what to pass instead.
- Create output files exclusively (`wx`) in a draft folder, renamed to done only after all are written.
- If files appear in the output folder while the check runs, keep them, write nothing and exit with an error.
- On success print the report and the output path; only result exits (0 or 1) produce output.

## Processes

- Give the worker a private temp directory (`TMPDIR`, `TEMP`, `TMP`) and remove it afterwards; remove working directories on success and on failure.
- A detached janitor holding a pipe to the parent kills the worker group and removes temp folders even if the parent is SIGKILLed.
- The parent notifies the janitor when the worker exited, so it does not kill a reused pid on Windows.
- On signal or worker crash write nothing and say so; a signal exits 128+n, a killed worker exits 2.
- Child results travel through a file, so prints from the analysed program cannot corrupt them.
- Read large tool output as a stream of lines, not one string.

## External tools

- Pin the external checker by version, URL and SHA-256 checksum. Pin the toolchain versions per platform and refuse other pins.
- Env overrides supply the tool jar and binaries; nothing is installed or downloaded by the wrapper.
- When a tool is missing, show why and how to supply it by hand.
- Resolve the prover toolchain from its env override only, never from `PATH`: a version-manager shim there downloads a missing toolchain on first use.
- Require every resolved binary to report exactly the supported version, else stop.
- On tool failure show the tool's own error lines (at most 40), not a stack trace.
