# Vendored scripts

Licence: MIT (both sources).

| File | Source (under `upstream/`) | Changed |
|---|---|---|
| `sdd-repo` | `superpowers/skills/subagent-driven-development/scripts/sdd-repo` | messages |
| `sdd-workspace` | same folder, `sdd-workspace` | workspace folder is `.plan-work/` |
| `task-brief` | same folder, `task-brief` | workspace folder |
| `review-package` | same folder, `review-package` | workspace folder; accepts a tree snapshot as base and `WORKTREE` as head |
| `task-start` | `superpowers/skills/executing-plans/scripts/task-start` | sibling paths; tree snapshot as base when the tree is not clean |
| `task-done` | `superpowers/skills/executing-plans/scripts/task-done` | sibling paths; ledger header; records a tree range when uncommitted |
| `snapshot-tree` | written here | new |
| `worktree-audit.sh` | `pstack/skills/poteto-mode/scripts/worktree-audit.sh` | fetch only with `-f`; second PR CLI and `jq` removed; editor transcript path replaced by `SESSIONS_DIR`; `grep` instead of `rg`; untracked files hold the worktree (`hold-scratch`) |

Comments inside the vendored files that cite issue numbers or another harness come from the source.

## superpowers licence

```text
MIT License

Copyright (c) 2025 Jesse Vincent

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

## pstack licence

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
