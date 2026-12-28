# Run `scripts/statechart`

## Runtime

- Node 22.18 to 22.x, Node 23.6 or later, Bun 1.1.5 or later, or Deno 2.0 or later; the launcher picks the first supported one and otherwise exits 127 naming them.
- Native Windows (no POSIX shell): `node --disable-warning=ExperimentalWarning <skill-dir>/scripts/statechart.ts`.

## Arguments

```sh
<skill-dir>/scripts/statechart SPEC.tla [--config FILE] [--view FILE] [--out DIR]
<skill-dir>/scripts/statechart FILE.lean THEOREM [--view FILE] [--tactics] [--out DIR]
```

- `<skill-dir>` is the folder of this skill. The first argument picks the mode; an option of the other mode exits 2 instead of being ignored.
- `--out` must be new or empty in both modes. Defaults: `SPEC-chart`, or `<short-theorem>-proof` beside the Lean file.
- The config defaults to `SPEC.cfg` beside the spec; it names exactly one of `SPECIFICATION` or `INIT`/`NEXT`.

## Tools it needs, never downloaded

| Mode | Needs | Where it looks |
|---|---|---|
| TLA+ | `tla2tools.jar` 1.7.4 and Java 11 or later | `TLA2TOOLS` (required), then `JAVA` or `java` on `PATH` |
| Lean 4 | `lean` and `lake` v4.34.1 exactly | `LEAN_SYSROOT` only; dependencies already fetched |

When one is missing the run stops with the pinned release address and checksum. Ask the user before fetching it, verify the checksum, and keep it outside the repository.

## Exit codes

- `0`: every rule holds, or the proof is clean. `1`: a rule breaks, or an audit finding. Only these write output.
- `2`: tool or check error. `130` or `143`: stopped by a signal; the worker group is killed and nothing is written.

## When it cannot run

Say which tool is missing and report the property as not checked. Do not report a chart or verdict that was not produced, and do not replace the run with a reading of the model.
