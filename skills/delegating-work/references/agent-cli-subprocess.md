# An agent CLI as a subprocess

Read when a worker is a coding-agent command-line tool that your script, CI job or shell starts.
Flags, limits and variables differ by tool and version: confirm each on the machine.

## Permissions

- Never add a flag or environment variable that skips or auto-approves permission prompts to make a run work. If the
  tool cannot run without that for this access level, give it less access or stop and ask the user. Prevents: an
  unattended process acting with your rights and nobody deciding.
- Name the allowed tools and pass the tool-server config for this run only; do not inherit or edit the user's global
  config. A deny list is not a sandbox: a shell tool can still read what a read tool may not.

## Invocation

- Run the tool's `--version` and `--help` and look for every flag you depend on. A flag missing from help is
  unconfirmed, not absent (help can omit real ones): probe it in an empty directory. A real run may sign in and bill,
  so it needs authorization.
- Pass an argument list, not a shell string. Send the prompt on stdin, or in a private file, then close stdin. Prevents:
  command-line length limits (Windows: about 8,191 characters through a `.cmd` shim, 32,767 otherwise) and a run that
  hangs waiting for input.
- Starting an agent from inside an agent: drop the inherited session variables (such as `CLAUDECODE`), keeping config
  directory and provider settings.

## Supervision

- Start it in its own process group (Windows: a new group or a Job Object).
- Set two deadlines: wall clock, and idle. Silence alone is weak evidence of a stall, so also check whether files in
  the workspace are still changing.
- To stop: ask politely (`SIGTERM` to the group; on Windows, `CTRL_BREAK_EVENT` to a child started with
  `CREATE_NEW_PROCESS_GROUP` on the same console, since `taskkill` without `/F` does not stop a console process), wait
  a bounded grace, then kill the whole tree (`SIGKILL`; `taskkill /T /F`). Killing only the parent leaves children running. Stop only processes you started.
- Drain stdout and stderr concurrently with size caps, or a full pipe blocks the child.
- After the final result event, wait a few seconds and stop it: a hung shutdown hook is not a failed task.

## Results

- Exit code 0 with no text and no tool call is an empty turn, not success.
- Retry only transient and rate-limit failures, a bounded number of times. Retrying authentication, billing or
  configuration errors burns quota.
- Put generated files (prompt, config, which may hold keys) in a private per-run directory and remove it on success,
  failure and kill. No secrets on the command line or in logs.
- Test the wrapper against a fake agent that prints canned output, hangs, and ignores termination, before a real run.
- A worker's input that cannot be recreated (a queue, a log of observations) is consumed or deleted only after exit 0
  and an explicit completion marker in its output.
- A tool started from a hook must not fire that hook again in the child, or it loops: disable it there and test once.
