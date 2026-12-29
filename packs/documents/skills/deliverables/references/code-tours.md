# CodeTour files

Format facts from the `microsoft/codetour` README as read on 2026-12-28; check current docs.

## Shape

Store tours as `.tours/<reader>-<topic>.tour` (JSON). `.vscode/tours` and `.github/tours` are also read.

```json
{
  "title": "Request path for a new reviewer",
  "ref": "main",
  "steps": [
    { "directory": "src", "title": "Source root", "description": "Where runtime code lives." },
    { "file": "src/server.ts", "line": 12, "title": "Entry", "description": "Middleware is wired here." },
    { "file": "src/app.ts", "pattern": "export default class App", "title": "App", "description": "..." }
  ]
}
```

- `file` and `directory` paths are relative to the workspace root; `line` is 1-based.
- `pattern` is a regular expression, used only when `line` is absent: prefer it for files that change often.
- `uri` links an issue or pull request and excludes `file` in the same step.
- `ref` (branch, tag or commit) pins the tour. When the reader's checkout differs from a branch or commit `ref`,
  the tour replays read-only files from that revision, so a file that does not exist there will not open.

## Choosing `ref`

| Tour | `ref` |
|---|---|
| Pull request | the pull request branch, never the base (new files are not on the base) |
| Onboarding, architecture | the branch the reader will be on, or omit |
| Unsure | omit, so files are read from disk |

## Writing the steps

- Decide the reader first (new joiner, reviewer, incident investigator); depth follows. About 5 to 8 steps for a
  quick tour and rarely more than 15.
- Path: orientation, module map, main execution path, edge case or trap, what the reader can now do.
- Each description says what this is, how it works, why it matters to this reader and what is easy to miss.
- Anchor the first step to a real file or directory. Never guess a line number: read the file.
- Writing a tour changes no source file.

## Check before delivering

```bash
python - .tours/review.tour <<'EOF'
import json, pathlib, sys
for n, s in enumerate(json.load(open(sys.argv[1], encoding="utf-8"))["steps"], 1):
    path = s.get("file") or s.get("directory")
    if not path:
        continue
    p = pathlib.Path(path)
    ok = p.exists() and (not s.get("line") or s["line"] <= len(p.read_bytes().splitlines()))
    if not ok:
        print("step", n, "bad anchor:", path, s.get("line"))
EOF
```

Run it from the workspace root on the revision named by `ref`. It checks existence and range only, not that the
line is the one the description talks about: open each step's line to confirm that.
