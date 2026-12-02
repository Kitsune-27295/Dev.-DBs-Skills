# Agent Surfaces and Code-Level Validation

Sources: own synthesis from the ECC fichas (`agent-security-hardening`, `security-scan`); no external page read · Last verified 2026-12-01

Read when the project is, or hosts, an AI agent: it has hooks, tool servers (MCP), permission lists or instruction files. These surfaces are audited read-only like the rest.

## 1. Surfaces to inventory

| Surface | Look for |
|---|---|
| Hooks and scripts the agent runs | commands built from untrusted text, shell string concatenation, no timeout, failures that fail open on a security gate |
| Tool servers (MCP) | unpinned or unreviewed servers, broad filesystem or network reach, secrets passed on the command line or in a committed config |
| Permission settings | blanket allow rules, allow rules for destructive or network commands, deny rules that a wrapper bypasses |
| Instruction and memory files | secrets, internal URLs, instructions that tell the agent to skip a check |
| Secrets | keys in settings, env files, logs or transcripts |

Report each as a normal finding: file and line, source, sink, missing control, severity. A scanner for these files is a tool, not a verdict: run it read-only, pin its version, and verify what it reports in the code (the "Free tools" rule in `SKILL.md`).

## 2. Controls belong in code, not in the prompt

A sentence in a prompt is a request; only code is a control. For each agent-facing function check that the code itself:

1. Validates identifiers, environment names and URLs against an allowlist or a strict pattern before use.
2. Contains paths: resolve and normalise first, then check that the result still sits under the permitted root (a prefix check on the raw string is the classic miss).
3. Redacts secrets before anything is logged, printed or sent back to the model.
4. Bounds the size of tool output and strips control or markup content before it re-enters the context.
5. Treats tool output and fetched content as data (see `threat-modeling` for the trust-boundary view).

Finding wording: "the prompt says X, the code does not enforce X". Where a sandbox or zone-restriction tool exists in the project, check its rules cover the paths above; this pack has no skill for it.
