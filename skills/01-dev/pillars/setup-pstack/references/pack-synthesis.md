# Pack synthesis for `setup-pstack`

Pack additions on top of the pstack `setup-pstack` foundation; `SKILL.md` keeps the core rule. Sources: `NOTICE.md`.

## Model and effort routing

For complexity levels 0 to 4, subagent tier selection and fallback rules, read [model-effort-routing.md](model-effort-routing.md).

## Tracker and domain-doc bootstrap

Setting up the issue tracker, triage labels and glossary folders is described in `poteto-mode` (reference `spec-to-ticket-flow.md`, section "Setup").

## Human-only setup steps (mattpocock/skills wizard, MIT)

When setup needs steps only a person can do (provisioning infrastructure, credentials or CI secrets, an unfamiliar dashboard, a one-off cutover), write an interactive bash wizard instead of a wall of instructions. Never use one for steps the agent can do itself.

1. **Scope from the repo, not by asking cold:** read `.env`, `.env.example`, the README, compose and framework config, and `.github/workflows/*` (every `secrets.*` or `vars.*` reference is a value to produce). For each value record where the person gets it, where it is written (`.env`, a CI secret, both, nowhere) and whether it is secret. Confirm the ordered stage list with the user.
2. **Map each journey exactly** (for example "Dashboard -> Developers -> API keys -> Reveal -> copy"). If you do not know the current UI, say so and check the docs; never invent steps.
3. **Author one stage per step, in dependency order:** open the URL before asking for its value; read secrets with hidden input; write persisted values with an idempotent upsert into `.env` at mode 0600; set CI secrets through `gh` only when CI needs them (and record a skip if `gh` is missing); ask for a yes/no confirmation before any irreversible action; show the stages remaining; end with a summary of what is still manual. Put every stage inside one function called on the last line, so editing the file mid-run cannot break a running wizard.
4. **Verify statically:** `bash -n`, `shellcheck` if available, `chmod +x`; do not run it end to end (it opens browsers and waits for input). Check that every captured value lands where step 1 said and every secret name matches a CI reference. Keep the wizard ephemeral unless the user wants a repeatable setup path.

## Additional Guides
- [`model-effort-routing.md`](model-effort-routing.md)
