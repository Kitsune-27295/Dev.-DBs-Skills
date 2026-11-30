# Pitfall Index: Building and Running

Read when a child process, a platform, a provider or a toolchain misbehaves. Sources: [sources.md](../sources.md) · Last verified 2026-11-30

Hub: [pitfall-index.md](pitfall-index.md). Process lifecycle, Windows and other platform quirks, command-line limits, graphics defaults, provider limits, locks and disks.

## Processes

| Class and symptom | Cause | Fix |
|---|---|---|
| The wrong window or program was captured | Runner PID differs from the app's | Search only the launched process and its descendants; read the UI from the same PID that gave the picture |
| "Stop" did not stop it; the shell's pipe stayed open | Stop only raised a flag; or killed the group while a helper lived | Wait for the kill; ask to close first, then kill after a short wait; verify nothing is left running |
| A run hangs on shutdown | Library kill waits forever | A deadline covers its own cleanup: poll briefly, move on |
| A turn never ends although the answer is done | Waiting for process exit | The stream's final event ends the turn; a short grace for exit |
| A launcher's exit read as the program's | The launcher hands off to a second process | Start hand-off programs as such; check afterwards that nothing it started still runs |
| Console held open by a program started next door | Handles inherited at open time | Serialize program starts and console opens; end the tree before closing |
| The newest program was not the app | Picked by file date | Choose from what the project declares |
| Orphans after a screen started a program | Screens started a "background" process | Screens never start programs; read values a worker already has |
| A helper outlives a crash | Stopped only by a destructor | The helper watches its owner and ends itself; test by killing the owner |
| A stop only one process heard | Decision kept in memory of one process | Keep it where all look (a file), check on every start path |
| First analysis waited for a lock it could not take | Lock folder missing; any error read as "held" | Create the folder; only "exists" means held |
| A time limit also covered the build | Compile counted in the run | Build first, then run under the limit; do not kill by hand |
| Process listing empty on one OS | Combined `-o` columns | One `-o` per column |

## Platform and paths

| Class and symptom | Cause | Fix |
|---|---|---|
| A tool decoded nothing, exit 0 | Forward slashes on Windows | Hand programs native paths; live-test that output exists |
| Relative paths misresolved | Child's working folder differs | Absolute program, folder and path arguments |
| "Not installed" for an installed program | Interpreter missing or shim not startable | Look the program up yourself; name the file and what it needs; honour PATHEXT order |
| The Dock-launched app cannot find tools | Short system PATH | Search known roots too |
| Console windows pop up | Children of a windowed app lack the no-window flag | Set it for every child; test the windowed app, not just the command line |
| A rebuild fails on Windows | Running binary locked | Separate build folder for long runs |
| Command-line length overrun (a long brief) | Argument limit | Standard input or a file for anything that can grow |
| A separate config folder hid the agent's settings | Both read the same variable | Back up and restore the real file; leave the agent's environment alone |
| Renamed copy of the CLI cannot start the builder's tools | Finds itself by name | Copy under its own name into its own folder; package ships the CLI beside the app |
| Browser sandbox fails on some Linux | Security policy denies the sandbox | Test-only wrapper for a local browser; never disable in the product |
| A path rule fails with capitals or quotes | Lower-cased paths; split on spaces | Compare paths as written; read arguments as the shell does |

## Providers and agents

| Class and symptom | Cause | Fix |
|---|---|---|
| A prompt too long breaks a local server's request ("no user query") | Server dropped the oldest messages | Read what the server does; mark non-retryable refusals with a typed field |
| A request is refused for credit before running | Unset max output means the largest | Know the default; ask again within what it says it can afford |
| A router answers 400 from a provider without tools | Provider chosen for you | State required parameters; show the provider's own reason |
| A refusal names a person nobody asks | No card, no way to allow | A refusal says how to allow and a way exists; read commands word by word |
| Only some tool list sizes work | Too many tools for a small model | Offer what the job needs; measure the list; try a small local model |
| Debugger failure reported as an observation of zero | Exit status ignored | Check status before building evidence; compile generated code first |

## Graphics, builds and CI

| Class and symptom | Cause | Fix |
|---|---|---|
| App dies before any window; driver crash | All backends started; unsafe defaults | Start only allowed backends; leave a mark before the risky step, clear it after; the next start takes the safe path |
| Slow or lost device | Wrong GPU, shader compiler found by searching, API version taken from the OS | Name the compiler; choose the GPU that drives the screen; probe the real compiler; advice names only settings the platform reads |
| High CPU while idle-looking | Animated widget requests redraw every frame | Animations pace themselves; search every library widget for forced repaint; measure with frames being drawn |
| A build script missed a deleted file | Folder timestamp unchanged on delete | List every input file |
| A "required" switch ignored | Read only on the failure path | Check on every path that ends without the thing |
| Formatter or linter differs in CI | Older toolchain; argument list too long | Pin CI's toolchain; batch; format last |
| Hang with no report | Second lock in one statement | See [pitfall-index-design-and-state.md](pitfall-index-design-and-state.md) |
