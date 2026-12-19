# Secrets and spend guard

Read in steps 7 and 8 of the skill. Facts come from one orchestrator's key store, detection and spend code (read December 2026). Do not hard-code prices, model ids or limits: read them from a price table you date and refresh.

Contents: 1 Key store; 2 Environment fallback; 3 Detection of what is ready; 4 Redaction; 5 Passing a key to an agent; 6 The spend gate; 7 Ledger layout; 8 Agent CLIs and spend; 9 Tests.

## 1. Key store

Read order for a named backend: the OS keychain, then a fallback file (flat table of name to key in your config dir, header saying "readable only by you", created `0600`, written atomically), then the environment variable for that provider kind.

- Keychain calls run on a thread with a deadline (3 s in the analysed code), so a locked keychain cannot hang you.
- A switch to skip the keychain for headless machines and tests (their variable is `CRAFT_ANYTHING_NO_KEYCHAIN=1`; name your own).
- `set`: an empty key is an error. If the keychain accepts it, remove the old copy from the file and report "keychain"; else write the file and report "file".
- A global lock serialises read-modify-write of the file, so two backends never overwrite each other.
- A file that cannot be read or is not UTF-8 is **never replaced**: report "couldn't read the key file" with the fix.
- `delete` is fail-closed: a locked, denied or timed-out keychain returns "the system keychain still has this key, so it wasn't removed" and touches nothing. If the file was cleared but the keychain could not confirm, say so in those words.
- Keys for generation assets use their own names (`assets:<provider id>`) and fall back to the provider's own environment variable. When a key changes, propagate to loaded sessions (a removed key must stop being spent).

## 2. Environment fallback

Provider kind to variable, as read: Anthropic `ANTHROPIC_API_KEY`, OpenAI `OPENAI_API_KEY`, OpenRouter `OPENROUTER_API_KEY` (its keys start `sk-or-`), Gemini `GEMINI_API_KEY`. OpenAI-compatible local servers and agent CLIs: no variable. More providers: `providers-and-remote.md`. A stored key beats the environment. A blank variable counts as unset. Only the key store may fall back to the environment; an agent CLI signs in by itself.

## 3. Detection of what is ready

- Probe in parallel with a budget: 300 ms per local server, 1.5 s for the whole sweep; name the parts that did not answer instead of hiding them.
- Check agent CLIs by one scan of the PATH folders for all known names. Give OpenCode its own thread and budget (about 900 ms): its probe is slow and starved the others.
- A key found only in the environment still means "ready" (`needs_key: false`), so make sure your key reader also reads the environment.
- Hints worth surfacing: a desktop Claude app without a usable `claude` ("install Claude Code apart from the desktop app"); a local model server that is off ("start the server, load a model, look again").
- Never read an agent's own credential files. Existence checks only (skill step 7).

## 4. Redaction

- Debug output of any client type shows `<redacted>` for the key.
- Redact in logs by field name (`api_key`, `token`, `secret`, `password`) and by shape. Remove `user:pass@`, query string and fragment from URLs before logging.
- For API failures log only: your internal code, HTTP status, the provider error code **only if** it is in a short known list (`api_error`, `authentication_error`, `billing_error`, `insufficient_quota`, `invalid_api_key`, `invalid_request_error`, `overloaded_error`, `permission_error`, `rate_limit_error`, `rate_limit_exceeded`), window and token counts. Omit the service's message: it can echo the key.
- The message you send to an agent is not logged in failure logs ("[your message, N characters]").

## 5. Passing a key to an agent

- Command line: never. Use `--key-env NAME` or `--key-stdin` style options in your own CLI, or set the variable in the child's environment.
- Tool parameter: avoid. A key given to a tool call enters the model context and transcript (the analysed orchestrator has one such tool and flags the residual risk). Let the person store the key out of band (a settings screen, a terminal prompt, the OS keychain) and let your process inject it.
- Over ACP, send a stored key only through `authenticate` and only under an auth method id the agent listed in `initialize`.
- Send keys only to an `https` base URL on a known host. `http://` and look-alike hosts get no key.
- Run directories are private (`0700` on Unix) and deleted after the run because an MCP config may hold an inline key.

## 6. The spend gate

Applies to any billed request made with a key (your own API loop, an agent given your key).

Before each billed request, under an OS lock:

1. `worst case = input_tokens x max(input price, cache-write price or 1.25 x input price) + max_output_tokens x output price`.
2. Refuse if `billed so far + held by others and by you + worst case > limit`.
3. Refuse when the model has no price in your table, unless the user told you to proceed. Refuse when the ledger or project file cannot be read.
4. Write the hold, release the lock, send the request.

After the request:

- **Known cost:** settle the hold at the real cost.
- **Request never answered and never sent** (could not connect, no proxy, non-2xx status other than 408 or 504): settle at zero.
- **Unknown cost** (stream cut, timeout after send, user stop): keep the worst case held until the build ends. Say so: "a few such requests can use up the rest of the limit". Unknown cost counts as the limit, never as zero.
- A request interrupted by a signal may have been billed: check before resending.
- Rate-limit: only a real HTTP 429 counts; an in-stream error with `status: 429` does not.

Ask the person only for a change of limit, never silently raise it; a tool that could loosen a limit must check who is calling and refuse the agent and the MCP caller.

Price table: store input, output, cache-read (default 10% of input) and cache-write (default 125% of input) per million tokens per model id, dated. Prices go stale: show the date.

## 7. Ledger layout

- A JSON file (analysed: `inbox/spending-holds.json`, version 1) and an OS lock file beside it; wait up to 2 s for the lock; file at most 1 MiB; a future version number is an error and the file is never rewritten.
- Holds from other processes count for 2 hours from the time that process last confirmed the ledger; your own holds count while the gate lives.
- Billed total comes from a usage file (analysed: `usage.json`, field `api_billed_usd`), the limit from the project manifest.

## 8. Agent CLIs and spend

- An agent billed by a key you give it and that accepts its own cap (Claude Code `--max-budget-usd`): hold the rest of the limit (round down to the cent, under one cent means none), pass it as the cap, settle at the turn cost.
- An agent with no own cap: check only between turns. One turn can pass the limit: say so in the setup message.
- Claude Code reports cumulative `total_cost_usd` per session; subtract the previous total (`claude-code-headless.md`).
- ACP, Aider, ZCode and plain agents report no cost: treat as unknown.
- Agents billed by sign-in (a plan) have no per-request cost; limits there are plan windows, not dollars.
- Also cap loops: a maximum turn count (40 for a chat loop and 400 for a builder in the analysed code), a limit of 25 failed builds in a row, and a cap per request rate.

## 9. Tests

1. Two processes reserve at once: the sum never passes the limit.
2. A model without a price is refused.
3. A killed stream leaves the worst case held.
4. A refused connection settles at zero.
5. The key never appears in argv, env dumps you log, or error text (scan a captured log for the key's value).
