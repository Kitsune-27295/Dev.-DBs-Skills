# Trigger evals: security-audit

Last verified 2026-11-27. Mental test set for the description; rerun it after any description edit.

## Should trigger

1. "I built my SaaS with an AI tool and launch Friday. Can you check it is safe before I go live?" Expected: this skill (five classes, read-only).
2. "Review this PR for security problems; it touches the orders API and a new export endpoint." Expected: this skill (diff review mode).
3. "Could a user change the id in /invoices/105 and see someone else's data? Check the whole app." Expected: this skill (IDOR, every handler).

4. "Audit our agent's hooks, MCP servers and permission settings for leaked secrets or loose rules." Expected: this skill (agent-surface add-on).
5. "We found one leaked API key in a config file. What do we do right now and what else should we check?" Expected: this skill (leak response and sweep).

## Near misses

1. "Move the price calculation out of the React component to the server." Expected: `never-trust-the-client`.
2. "Our Supabase API port and grants are open to the internet; harden them." Expected: `database-audit`.
3. "Triage this Dependabot alert and decide severity." Expected: `vulnerability-triage`.

## Added 2026-12-02 (full-audit protocol)

Should trigger:

6. "Run a full, end-to-end security audit of this repo and give me a report with verified findings only." Expected: this skill, then `references/full-audit-protocol.md` (full-audit mode, coverage ledger, independent verification).
7. "I can only spend about 30 agent calls on a security pass of this monorepo; how do you scope and budget it, and what do you say about coverage?" Expected: this skill (full-audit protocol: profiles, reserved critic and verifier calls, partial-coverage statement).

Near miss:

4. "Rate this one confirmed XSS finding and decide how fast we must patch it." Expected: `vulnerability-triage` (severity versus priority), not a full audit.
