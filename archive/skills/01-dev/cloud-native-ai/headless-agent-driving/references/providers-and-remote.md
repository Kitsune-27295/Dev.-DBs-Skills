# Providers, local model servers and remote hosts

Read when the orchestrator also calls model APIs directly, uses a local model server, or runs an agent on another machine over SSH. Facts come from one orchestrator's provider, detection and SSH code (read December 2026). Model ids, default models and prices are deliberately left out: they change, and one analysed table was already marked "checked 2026-10". Ask the provider for its model list.

Contents: 1 API providers by environment variable; 2 Local servers; 3 Context window without loading a model; 4 Tool calling for models without it; 5 SSH to a remote agent host; 6 Not confirmed.

## 1. API providers by environment variable

| Provider | Variable |
|---|---|
| Anthropic | `ANTHROPIC_API_KEY` |
| OpenAI | `OPENAI_API_KEY` |
| OpenRouter | `OPENROUTER_API_KEY` (keys start `sk-or-`) |
| Gemini | `GEMINI_API_KEY` |
| Moonshot | `MOONSHOT_API_KEY` |
| DeepSeek | `DEEPSEEK_API_KEY` |
| xAI | `XAI_API_KEY` |
| Groq | `GROQ_API_KEY` |
| Mistral | `MISTRAL_API_KEY` |
| Together | `TOGETHER_API_KEY` |
| Fireworks | `FIREWORKS_API_KEY` |
| DeepInfra | `DEEPINFRA_API_KEY` |
| Requesty | `REQUESTY_API_KEY` |
| OpenCode Go (subscription) | `OPENCODEGO_API_KEY` or `OPENCODE_GO_API_KEY` |

Rules: one table drives detection, key lookup and the UI, so adding a provider is one row. Offer a paid provider only when its key is already set (OpenRouter and Gemini may always be offered with "needs a key"). Send a key only to an `https` base URL of that provider's own host; `http://` and look-alike hosts get none. The native Anthropic protocol is used only when the host is `api.anthropic.com`; any other URL speaks the OpenAI-compatible protocol. Use the provider's documented base URL (check it, do not copy from memory).

Aider keys also come from `AIDER_<KEY>` variants and files; see `agent-table.md`.

## 2. Local servers

Probe these loopback addresses, as read: Ollama `127.0.0.1:11434/v1`, LM Studio `:1234/v1`, llama.cpp `:8080/v1`, vLLM `:8000/v1`, Lemonade `:13305/api/v1`. Also read the LM Studio port from its server config file (`~/.lmstudio/.internal/http-server-config.json` or `~/.cache/lm-studio/.internal/http-server-config.json`, field `port`, file up to 1 MiB), try ports 1235 to 1239, and read servers listed in the OpenCode config (`OPENCODE_CONFIG`, or `$XDG_CONFIG_HOME` or `~/.config` under `opencode/opencode.jsonc` or `.json`; at most 6; only local-network addresses: private, loopback, link-local, a name without a dot, or `.local .lan .home.arpa .internal`).

- A probe is a model-list request (700 ms). A 404 or invalid JSON means "not a model server".
- Accept only chat models: exclude names with `embed`, `embedding`, `embeddinggemma`, `minilm`, `bge`, `rerank`, `reranker`, `whisper`, `tts`, `xtts`. Prefer the loaded model.
- A local or private-network server gets no output-token bound from you. Billing kind for such servers is "your own server", not "API key".
- If LM Studio is off: "start the server in LM Studio, load a model, then look again".

## 3. Context window without loading a model

Read the window from the model list (`context_length`, `context_window`, `max_model_len`, `meta.n_ctx`; never `n_ctx_train`), from `/props?model=..&autoload=false` (llama.cpp), LM Studio `/api/v0/models/<id>` (`loaded_context_length`), Ollama `/api/ps`. Timeout 3 s, accept 512 to 2^31. Do not ask a model server for the window of a model that is not loaded: the question can load it. A server refusal that states a limit is the truth over anything read earlier. Useful window = window minus one quarter; trim old tool results first, then summarise only if still over three quarters.

## 4. Tool calling for models without it

Offer a text fallback (ReAct-style, JSON in a fence, or a markup some model families use) only with strict rules: execute only tools you offered, and execute nothing if text follows the call. Strip `$schema` and `title` from tool schemas, force `type: object`, and convert boolean sub-schemas for servers that reject them. With a small local window, send a lean tool set.

## 5. SSH to a remote agent host

- Use the system `ssh`, always non-interactive: `-o BatchMode=yes -o ConnectTimeout=10 -o ServerAliveInterval=15 -o ServerAliveCountMax=4`, then `-T <host> -- <command>`. Quote every argument for the remote POSIX shell. `ssh` does not forward your environment: set variables inside the command (`env K=V prog args`; turn `~/x` into `$HOME/x`).
- Hosts come from `~/.ssh/config` (honour `Include`, depth up to 4, file up to 1 MiB, wildcard `*` only at the end). Suggest at most 5.
- **Refuse git servers** as an agent machine: github.com, gitlab.com, bitbucket.org, codeberg.org, git.sr.ht, ssh.dev.azure.com and aliases with `User git`.
- Test: `ssh -o BatchMode=yes -T <host> -- <program> --version`.
- Map failures to plain words: "permission denied" means set up an ssh key or agent (you cannot type a password); "host key verification failed" means connect once in a terminal; also could not resolve hostname, connection refused or timed out, no route to host, connection closed or reset, broken pipe, exec request failed. Exit 255 is ssh itself, 127 not found, 126 not executable.
- Port tunnel: `ssh -N -L 127.0.0.1:<port>:<host>:<port>` with `ExitOnForwardFailure=yes`; wait up to 12 s.
- Remote runs cannot verify flags (skill step 6): say so. ACP-only agents and ZCode refuse SSH. A spend limit of yours does not hold a remote agent that bills by its own key: say so.

## 6. Not confirmed

The `kind` string values of backend configuration, the complete provider table (one file was read only by outline), and exact model-list field names for every server. Probe with a request, do not assume.
