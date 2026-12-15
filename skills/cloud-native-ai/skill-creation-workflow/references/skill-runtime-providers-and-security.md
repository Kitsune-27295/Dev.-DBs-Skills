# Skill Runtime, Providers and Security

Sources: https://agentskills.io/client-implementation/adding-skills-support (verified verbatim 2026-12-03) · https://learn.microsoft.com/en-us/agent-framework/agents/skills · https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills · https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview · Vendor pages last verified 2026-11-27

Note: the Microsoft page is about 100 KB; the final 228 characters (the end of the skills-vs-workflows comparison) were not read.

## Contents
- Vendor-neutral client implementation (agentskills.io)
- Four runtime stages (Microsoft Agent Framework)
- Skill sources (Microsoft Agent Framework)
- Provider pipeline: aggregate, dedupe, cache, filter
- Approval and script execution
- Skills versus workflows
- Security checklist
- How an agent should apply this

## Vendor-neutral client implementation (agentskills.io)

Any skills-compatible agent follows the same progressive-disclosure lifecycle (read [skill-spec-and-authoring-rules.md](skill-spec-and-authoring-rules.md) when checking spec limits or field rules):

1. **Discover skills at session start.**
   - **Scopes:** scan both client-native and cross-client `.agents/skills/` paths at project level (`<project>/.<client>/skills/`, `<project>/.agents/skills/`) and user level (`~/.<client>/skills/`, `~/.agents/skills/`); optionally scan `.claude/skills/`, ancestor directories up to the git root (monorepos), XDG config paths, or org/built-in locations.
   - **Scan rules:** look for subdirectories containing `SKILL.md`; skip `.git/` and `node_modules/`, optionally respect `.gitignore`, and bound scans (e.g., max depth 4–6 levels, max ~2,000 directories).
   - **Collisions:** **project-level skills override user-level skills**; within the same scope, pick a consistent rule (first- or last-found) and log a warning.
   - **Trust gating:** gate project-level skill loading on user trust for the repository so freshly cloned untrusted repos cannot silently inject instructions.
   - **Cloud / sandboxed agents:** project skills travel with the cloned repo; provision user/org skills via config repo, URLs/packages, or upload UI; bundle built-in skills as static deployment assets.
2. **Parse `SKILL.md` with lenient client validation.**
   - Split YAML frontmatter (`---`) from the Markdown body and store `{name, description, location}` keyed by `name` (cache body or lazy-read from `location`; derive the base directory from `location`).
   - **Malformed YAML fallback:** skills authored for other clients often have unquoted colons in `description:`; wrap or convert to a block scalar and retry before failing.
   - **Lenient client loading (contrast with strict authoring checks in step 6):** warn and still load on cosmetic issues (name ≠ directory or over length); skip and log an error only when `description` is missing/empty or YAML is unparseable.
3. **Disclose the catalog (Tier 1).**
   - Present `name`, `description` (and `location` unless a dedicated activation tool returns the skill base directory) in a structured block (`<available_skills>` XML, JSON, or list) in the system prompt or embedded in the activation tool's description, accompanied by concise behavioral instructions.
   - **Filter by hiding:** exclude disabled, permission-denied, or `disable-model-invocation` skills from the catalog entirely rather than listing and blocking at activation time.
   - **Empty catalog:** if zero skills are found, omit the catalog, behavioral instructions, and activation tool completely.
4. **Activate skills (Tier 2).**
   - **Model-driven:** either standard file-read on `location` or a dedicated `activate_skill` tool whose `name` parameter is constrained to an enum of valid skill names.
   - **User-explicit:** support slash or mention syntax (`/skill-name`, `$skill-name`) with optional autocomplete so the harness injects the skill directly.
   - **Structured wrapping:** a dedicated tool can strip or keep frontmatter and wrap output in `<skill_content name="...">` with the skill directory path and a `<skill_resources>` file listing (cap large listings; never eagerly read resource files).
   - **Permission allowlisting:** allowlist skill directories so reading bundled `scripts/`, `references/`, or `assets/` does not trigger per-file confirmation dialogs.
5. **Manage skill context over time (session context lifecycle).**
   - **Protect from context compaction:** exempt loaded skill content from pruning/summarization (via protected tool-output flags or `<skill_content>` tags); losing skill instructions mid-session causes silent degradation.
   - **Deduplicate activations:** track already-activated skills in the session and skip re-injection.
   - **Optional subagent delegation:** run complex skills in an isolated subagent session that returns a summary.

## Four runtime stages (Microsoft Agent Framework)
| Stage | Tool | Cost | Notes |
|---|---|---|---|
| Advertise | none | about 100 tokens per skill, each run | names and descriptions injected into the system prompt |
| Load | `load_skill` | under 5,000 tokens recommended | full `SKILL.md` body; always advertised |
| Read resource | `read_skill_resource` | on demand | advertised only if at least one skill has resources |
| Run script | `run_skill_script` | on demand | advertised only if at least one skill has scripts |

Anthropic's engineering article (published 2025-10-16; a 2025-12-18 update says Agent Skills was published as an open standard) describes the same levels: metadata, body, then bundled files read only when needed. It argues that code beats token generation for deterministic work such as sorting, and that a script can run without loading its source or the target file into context.

## Skill sources (Microsoft Agent Framework)
- **File-based:** `SKILL.md` folders; the provider searches up to two levels deep by default (configurable). Resources come from `references/` and `assets/` (`.md .json .yaml .yml .csv .xml .txt`); scripts from `scripts/` (Python `.py`; C# also `.js .sh .ps1 .cs .csx`). File-based scripts take their arguments as a JSON array of strings.
- **Code-defined:** inline skills with closures, runtime-generated; scripts run in-process, so no script runner is needed.
- **Class-based:** a class that packages the skill (for example as a NuGet or PyPI package).
- **MCP-based:** `skill://index.json` lists entries of type `skill-md` (fetched on demand) or `archive` (a ZIP downloaded and unpacked). A `digest` must be `sha256:` plus 64 lowercase hex characters when present; a mismatch skips that entry, and a matching digest proves only consistency with the index, not that the server is trustworthy. A missing or unparsable index yields an empty list. Python's MCP source is experimental. **Scripts inside MCP archives are never executed**; they are exposed only as read-only resources.

Loading is strict: invalid YAML, duplicate recognized fields, wrong casing, or a collection where a scalar belongs stops that skill from loading. Unknown top-level fields are ignored. Bad `metadata` entries are skipped with a warning.

## Provider pipeline
Leaf sources feed an aggregating source (registration order, no dedup or filter), wrapped by chainable decorators:
- **Deduplicating:** case-insensitive, first occurrence wins, duplicates logged as warnings.
- **Caching:** concurrent callers for one key share a single fetch; optional refresh interval (default: no expiry).
- **Filtering:** a predicate over the skill and the source context (agent, session).

A caller-supplied source is used as-is in Python (not auto-deduplicated or cached). **Tenant isolation trap:** caching a context-aware source in one shared bucket can replay one agent's or tenant's skills for another; supply a cache isolation key selector (low-cardinality and stable). For long-running Python agents, `UnloadSkillsCompactionStrategy` lets the agent drop loaded skill instructions and resources after the work is done.

## Approval and script execution
All three skill tools require approval by default. Ready-made rules exist: a read-only rule approves `load_skill` and `read_skill_resource` while still prompting for `run_skill_script`; an all-tools rule approves everything. Both reject hosted function calls. Per-tool opt-out flags exist, but the page warns to disable approval only for sources you trust, because skill instructions are injected into the agent's context and `run_skill_script` executes code supplied by the source.
- The bundled subprocess runner is **demonstration only**. Production needs sandboxing (containers; in Python also seccomp or firejail), CPU, memory and wall-clock limits, input validation with an allow-list of scripts, and audit logging.
- **Host-only values:** in Python, declare a `FunctionInvocationContext` parameter on a script or runner; it is hidden from the model-visible schema. A script's `**kwargs` can also receive undeclared model-supplied entries, so a value there is not proof the host supplied it.
- **Error details (C#):** `IncludeDetailedErrors` forwards exception messages to the model; the page warns they can hold connection strings, file paths or a prompt-injection payload. The page does not describe a Python equivalent.

## Skills versus workflows
From the page's comparison (read up to its truncated last bullet): a skill lets the model decide how to execute and runs within one agent turn, so a failure means retrying the whole operation; it suits focused, single-domain tasks and idempotent or low-risk operations. Prefer a workflow for deterministic paths, checkpoint and resume, and steps with side effects that must not repeat (sending email, charging payments).

## Security checklist
Anthropic's article and overview and Microsoft's page agree: a skill is instructions plus code, so a malicious one can inject prompts, exfiltrate data, or run unintended actions.
1. Install only from trusted, versioned sources. (Typosquatting is this pack's own caution, not stated by the sources.)
2. Read `SKILL.md`, scripts, dependencies and bundled resources before enabling; look for unexpected network calls and instructions that connect to external sources. Anthropic adds that fetched external content can carry malicious instructions and that dependencies can change under a trusted skill.
3. Treat MCP skill servers as untrusted input; connect only to vetted ones.
4. Sandbox script execution; limit filesystem and network.
5. Log which skills load, which resources are read, which scripts run.
6. Disable approval only for sources you control.

## How an agent should apply this
- Follow the vendor-neutral 5-step client lifecycle when adding skills support to an agent: bounded multi-scope discovery (`.agents/skills/` + project-overrides-user + trust gating), lenient YAML fallback, hidden filtered skills, `<skill_content>`/`<skill_resources>` wrapping with skill-dir allowlisting, and compaction exemption + activation deduplication.
- Design skills for three disclosure tiers: `SKILL.md` as the routing layer, bulk in resources.
- For multi-tenant hosting, call out cache-key isolation and dedup order (first registration wins) explicitly.
- Default to read-only auto-approval plus gated script execution; never recommend the demo subprocess runner for production.
- Before using a third-party skill, audit scripts, dependencies and outbound URLs and report findings (`interrogate` (`references/fundamentals-and-security-audit.md`) owns the broader review).
- Prefer a deterministic bundled script over model-generated code for sorting, parsing and extraction.
