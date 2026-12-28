# Spend control, limits, queued requests and long steps

Read before a run that uses an API key, when a run stops on a "spending" card or message, when someone asks how much a run can cost, or when requests queue. Tags: **[code]** read in source for this skill, **[report]** from analysis, **[nc]** not confirmed.

## Contents
1. What is guarded and what is not
2. The gate before each turn
3. The reservation ledger (API requests)
4. Defaults and ranges
5. Limit cards and Auto mode
6. Parallel runs, queued requests, long steps
7. Provider keys and prices (volatile)

## 1. What is guarded and what is not

- Only a builder **billed to an API key** counts. A subscription login (a coding agent signed in to its own account) and a local model are never stopped by the project limit. When no limit of the product holds the builder, the feed says so instead of showing a card.
- A coding agent that reports using a key also counts, checked **between turns**, or with a hard ceiling (`--max-budget-usd`) when the adapter accepts one. So "one turn can pass the limit" is real for agents without a ceiling.
- A remote agent over SSH is not asked how it is billed: the product warns that "the limit does not hold it".
- Generated assets are a separate budget and only the person can turn them on. A `generate_assets` flag coming from an MCP client or a coding agent is ignored and reported. `assets_key_set` takes the key as a tool parameter, so the key passes through the model: avoid it; put keys in the environment or the keychain.

## 2. The gate before each turn

`before_turn(limit, usage, watch)` **[code]** returns one of: Go; Reached (billed at or above the limit); UnknownTurn (the last turn left no price or usage); Unreadable (`usage.json`); ProjectUnreadable (`craft.json`); Next (the next request could pass the limit counting reservations); Spent (under one cent left); UnknownPrice; HoldsUnreadable (the ledger); AgentCap. Not key-billed means always Go; no limit set (`None`) means Go. **Unknown cost never counts as money left**: an unreadable record blocks, it does not allow.

A raise offered on a card is `max(billed, limit) + max(limit, 5 dollars)`, rounded up to whole cents, capped at 10,000 dollars; it is written only if the saved limit is still the one on the card (a limit the person changed meanwhile is theirs). If no raise is possible the card offers "one more turn with the limit as it is". In Auto mode there is no card: the run stops and says how to raise (`craft-anything-cli ... --budget-usd N`) or remove (`--no-limit`) the limit. **[report]** for the flag names.

If saving `usage.json` fails, the cost goes to `unsaved_billed_usd` and is added at the next save (tokens flagged incomplete).

## 3. The reservation ledger (API requests)

File `inbox/spending-holds.json`, `{version: 1, holds: [{id, owner, pid, at_ms, usd, settled, unknown}]}`, under the OS lock `inbox/spending.lock` (waits 2 seconds, then refuses with a timeout). **[code for constants, report for flow]**

1. **Before each billed request** (builder step, a summary that makes room, a retry) the loop **reserves the worst case**: estimated input tokens at the larger of the input price and the cache-write price (default 1.25 times input) plus the maximum output tokens at the output price.
2. If `billed + held + next > limit` (tolerance 1e-9) the request is **not sent**; the gate keeps the reason.
3. After the response the hold is **settled** with the real cost. With no known cost (cut response, timeout, stop) it stays at the worst case, marked `unknown`, until the run ends.
4. When the turn's cost enters `usage.json`, settled holds with known cost leave the ledger (they now count there). Holds without a reported cost stay `unknown` to the end of the run.
5. `hold_rest` reserves the rest of the limit (minus what is not yet saved, floor one cent) as the ceiling for a coding agent with its own key.
6. A hold from another process counts for 2 hours since that process last touched the ledger; the process's own holds count while the run lives. The file is capped at 1 MiB; a newer version or invalid JSON is an error and is never overwritten.

Principle: what cannot be read never counts as money left. Several builds in parallel share the limit through this lock; that is why it exists.

## 4. Defaults and ranges

| Limit | Default | Range or note |
|---|---|---|
| Project build budget (`build_budget_usd`) | **10 dollars** for a new project | `None` = no limit; a negative or NaN value is read as the default (a damaged file never becomes "no limit"); typed 0 to 10,000 (`MAX_LIMIT`) |
| Asset budget (`asset_budget_usd`) | 5 dollars | per project; asks before passing |
| Command limit (`command_limit_minutes`) | 120 minutes (Settings) | 1 to 480; a command with no limit of its own gets 20 minutes (`COMMAND_DEFAULT_LIMIT`) |
| `max_rounds` | by entry point, see `references/loop-and-stop-conditions.md` | |
| `good_enough` | 90 percent | |
| `NOT_WORKING_CHECK_LIMIT` | 10 | across runs |
| `UNCHANGED_TURN_LIMIT` | 2 | builder turns |
| `EMPTY_TURN_TRIES` | 2 | |
| Hold lifetime | 2 hours | other processes |
| Lock wait | 2 seconds | |
| Spending wait / limits wait | 30 minutes each | cards: at most 2 spending, 3 limits cards per turn |
| Rate-limit tries / transient retries | 15 / 3 | |
| Long-step notice | after 10 minutes, repeats every 30 | never kills |
| Builder turns | 40 default, builder 400 maximum (`agent.rs`, grep only **[nc]**) | up to 25 failed builds in a row in the API loop **[report]** |
| Attachments | image 20 MB, video 100 MB | |
| Parallel builds | 2 | `build.parallel` |

## 5. Limit cards and Auto mode

A new project shows, before the first build, a card with the limits that apply to its builder (spend and command time) with choices Start, "Start, and use these for every new project", Change; after Change another card accepts only Start and the feed names the saved limits. The value parser accepts "25", "$12.50", "1,250" (a comma only as a thousands separator in groups of 3). Under Auto mode, with the card turned off in Settings, or when no limit of ours holds the builder, it becomes one line in the feed. An older project with `limits_to_tell = changed` is told once about the new command ceiling and, if on an API key with no limit, offered one; the product **never offers to raise or remove an existing limit**, so an agent that answers "no" spends no more. Agents must not raise limits on their own: that is the person's decision.

Approvals by kind of action: `web` (allowed in both modes), `commands` and `outside_files` (auto allows, manual asks), `publish`, `delete_outside`, `system`, `other_tools` (auto refuses, manual asks). The project's choice beats the default. A run that cannot read the app's approvals (busy session) asks.

## 6. Parallel runs, queued requests, long steps

- `RunSet` runs up to `parallel` projects (default 2); the rest wait FIFO. The request stays saved in `inbox/queued-request.json` (version 3, migrates 1 and 2, up to 16 MiB) and is removed only when the run starts. An unreadable or newer file **blocks** the start and is never discarded. Stopping a queued run takes it off the queue but keeps the request.
- A builder command longer than 10 minutes posts a notice to the feed, repeating every 30 minutes (up to 256 steps tracked; subagents are not noticed). It is **never killed**: to cut it, stop the run.
- The computer is kept awake for the length of a run.

## 7. Provider keys and prices (volatile)

Keys by environment variable, used only for HTTPS hosts of the product's own table (never a look-alike host, never plain HTTP): `ANTHROPIC_API_KEY`, `OPENAI_API_KEY`, `OPENROUTER_API_KEY`, `GEMINI_API_KEY`, `XAI_API_KEY`, `MOONSHOT_API_KEY`, `DEEPSEEK_API_KEY`, `GROQ_API_KEY`, `MISTRAL_API_KEY`, `TOGETHER_API_KEY`, `FIREWORKS_API_KEY`, `DEEPINFRA_API_KEY`, `REQUESTY_API_KEY`, `OPENCODEGO_API_KEY` or `OPENCODE_GO_API_KEY`. Key storage order: OS keychain, then a 0600 file, then environment. Keys enter by environment variable name or stdin, never on a command line. Model names and prices in the product's tables carry dates (checked in 2026) and change; never copy them as facts. The default model of a provider is its table's choice, not a recommendation. Setting these up is the companion skill's job (`craft-anything-setup-and-operation`).
