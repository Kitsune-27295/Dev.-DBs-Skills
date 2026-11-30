# Pitfall Index: Agent Tooling and Shell Hazards

Read before an agent edits files through a shell, drives a coding-agent program, or exposes tools. Sources: [sources.md](../sources.md) · Last verified 2026-11-30

Hub: [pitfall-index.md](pitfall-index.md). Git specifics are in [git-chain-safety-pitfalls.md](git-chain-safety-pitfalls.md).

## Shell and scripted edits

| Class and symptom | Cause | Fix |
|---|---|---|
| Quotes, triple quotes or `\n` mangled in a generated edit | Heredoc carrying a program | Write the script to a file with the editor tool, run only the file |
| Every line became CRLF on Windows | Text-mode write | Write bytes; check line endings after scripted edits (`git ls-files --eol -m`) |
| "A helper is left behind" after every run, new pid each time | The search's own command line matched | Build the pattern from parts; never stop processes by pattern where real builds run |
| A command hung for minutes (pager; empty interpreter script; repeated habit) | It waited for a terminal | Never run anything that can page or prompt; no-pager flag; never feed an interpreter an empty or stdin script; check stash and status after a timeout |
| Script passes in bash, fails in dash | `/bin/sh` is not bash | Try with dash or a bashism checker; keep to what both accept |
| "No such files" on a Mac | `timeout` absent, errors sent to null | Do not hide errors when empty means something; set the limit on the tool call |
| zsh passed a list as one path | No word splitting | Pipe lists to the splitting tool; check that the edit landed before reading tests |
| A scripted edit stopped half-way | A later anchor failed after earlier writes | Check every anchor before writing; `git status` after any failure |
| A scripted edit deleted a next section | Search ran past the section's end | Bound searches by heading; read the diff |
| A test run killed by a time limit that covered the build | Compile counted | Build first, then run under the limit |
| A fix applied to one of two copies | Duplicate rules | One implementation |

## Protocols and servers

| Class and symptom | Cause | Fix |
|---|---|---|
| A CLI-only effort level reached a provider unchanged | Shared enum | Normalise at the provider boundary; test each model family |
| A sender exceeded the receiver's target limit | No handoff bound | Bound by the receiver's accepted count and keep the active one |
| A present protocol field acted on though invalid (null token) | Presence checked, not type | Check the type; test missing, null, wrong type |
| A finding edit reset confidence | Omitted field defaulted | Edits preserve unless changed |
| Concurrent updates lost | Process mutex plus rename, no cross-process lock | One OS file lock from load through all writes; bound the wait; never treat malformed state as empty |
| A view refresh failed the builder's turn | Optional work on the fatal path | Log and continue |
| A generic error named the wrong adapter | Hard-coded name | Use the current adapter's name and guidance |
| An agent's findings lived only in its session | Separate process, no shared store | Attach a shared investigation; test the child's targets |
| Handshake passed, tools missing; empty tool list enabled all | Server not exposed; empty list means default | Verify what the fake model actually received, including no-tools |
| A call the server could not read was taken as the answer | Text without a call read as final | Read the model's own call format; when it names a missing tool, say so and name the ones available |
| Fence parsing disagreed between paths | Two parsers for backticks | One boundary parser; test malformed suffixes and non-call examples |
| JSON-RPC line cut | Partial line cap | See [pitfall-index-limits-and-parsers.md](pitfall-index-limits-and-parsers.md) |
| Tool-name list drifted from the registry | List of names | Mark by property on the tool; compare canonical ids; keep ids in one constant |
| A new tool got an id outside the scheme | Doc unread | Read the naming page first |
| A UI tree showed a password | Provider not registered | Register providers; never read password fields; treat unknown edit boxes as secret; test with a real window |

## Focus, scroll and settings screens (summary)

Ask focus as the previous frame ended, since the library may clear it first; scroll into view on the frame something changed, never as a standing request; give transient state (drafts, jobs, cursors) layout-independent identities; wait for background work before the next action in a smoke test; reserve fixed rows and set minimum heights on scrolling parts; test the smallest window at the highest zoom.

## Workflow and routing

| Class and symptom | Cause | Fix |
|---|---|---|
| A suggestion was sent as the person's choice | A prefilled form value | Keep "nothing chosen" distinct; leave the decision with its owner |
| A key check in front of all providers locked out keyless ones | One global gate | Check per provider where the key is read; test with no key |
| A workflow's size limited before placeholders filled | Limit on the template | See [pitfall-index-limits-and-parsers.md](pitfall-index-limits-and-parsers.md) |
| Naming a language did not prove translation was needed | Used the rebuild's own declaration | Compare the requested locale with the original; missing evidence stays unknown |
| Roadmap read from the wrong branch; shared artifacts between worktrees | See the git table | Read from the remote default; one build folder per worktree; do not clean a shared cache as recovery |
| A test wrote to the real config folder | Hand-written path | Go through the stores that tests redirect |
