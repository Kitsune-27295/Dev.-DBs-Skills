# Parallel and unattended runs

## Parallel sessions

- One worktree and branch per writer: `git worktree add -b <branch> <dir> HEAD`. A new worktree has no untracked or uncommitted files; copy only the named ones it needs, never secrets by default.
- Terminal multiplexers and pane managers give visibility, not isolation: panes sharing a checkout overwrite each other.
- Each session spends its own tokens; start with few (two to four) and merge one at a time, running the checks after each.
- Poll long jobs rather than blocking on one wait call, so progress and failures surface.
- Read a failed run's report before retrying it.
- Orchestrator servers that auto-dispatch a dependency graph: review the plan first, and check what completion does (merge, push) before the first dispatch.

## Plan to agent chain

Split the plan by its own numbering or headings; give each step a self-contained task, its plan reference, one to three checkable acceptance items and only the out-of-scope text the plan states. Choose agents from those actually installed (a plugin may require a namespaced name), keep chains short, and end code-writing steps with a reviewer. Emit commands for the user to run unless asked to run them.

## Persistent setups

Keep a small routing instruction file, specialist agent files, commands, and state as plain files (decisions, append-only logs, a task inbox). State the files each agent reads and writes. Version the schema by adding fields. Do not put keys in any of these. Add a database only when concurrent writers require one.

## A software factory

Vocabulary: a **task** is a kind of work; a **run** is one execution on a disposable **runner**; a **trigger** starts it; services are the ticket tracker (the human interface), ticket sources, git host, orchestrator and, optionally, an observability platform.

- Start from the problem (untriaged tickets, slow review, a lint rule to ratchet), not from the platform.
- Three brakes: deterministic checks, cold-context automated review, human review before merge.
- Start throttled (for example one trigger in ten, or once a day) and open as the brakes earn trust.
- Rework loops stop after a set number of failures and label the item for a person.
- A ticket source must comment on the open ticket instead of filing a duplicate.
- A run that fixes the factory always gets human review, and its failure triggers nothing.
- Buy the services, build the tasks. Product limits, prices and agent features age fast: verify on the vendor's pages before choosing.

## Questions that decide a product

Triggers that reach the orchestrator as signed webhooks; a bot identity distinct from people; required checks on the user's plan; maximum run length and concurrency; rate limit per identity; what the run can reach and how secrets arrive; retention of run logs.

## Specifying a recurring workflow

Ask until an implementer needs no questions: trigger (event or schedule), steps and data sources, what is done before involving a person, the single late checkpoint, a short decision-ready brief with a link to the artifact, and the failure path. Require no AI, schedule or checkpoint unless the work shows it does.
