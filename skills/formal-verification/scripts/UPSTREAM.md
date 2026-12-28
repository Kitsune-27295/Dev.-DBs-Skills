# Vendored: statechart

- Source: `upstream/pstack/skills/statechart/scripts/` (and the style sheet of `references/render.md`, now `../assets/pele-theme.css`)
- Licence: MIT

## Changes

- `run.ts`: the `mise install` of TLC and Java is removed. `TLA2TOOLS` is required; `JAVA` or `java` on `PATH` runs it. A missing jar stops with its release address and checksum.
- `lean/run.ts`, `lean/toolchain.ts`: the `mise` lookup and install of Lean are removed. Only `LEAN_SYSROOT` is used (a `PATH` shim can download a toolchain), and a package with unfetched dependencies is refused; `releaseHint` prints where to get the pinned release.
- `package.json`: renamed; the test script and `fast-check` dev dependency are dropped with `test/`, which is not vendored.

## Verified

See [../references/trigger-evals.md](../references/trigger-evals.md) for what was and was not run.

## Licence text

```text
MIT License

Copyright (c) 2026 Lauren Tan

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```
