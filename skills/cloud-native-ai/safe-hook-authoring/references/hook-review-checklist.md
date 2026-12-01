# Hook Review Checklist

Last verified 2026-12-01. Use when reviewing hooks written by someone else, or a set of hooks about to be shared. The authoring rules live in `SKILL.md`; this file turns them into review questions and a report shape. Event names and output schemas are host contract: check the host's current documentation before judging them.

## Contents
- Inventory first
- Questions per hook
- Severity
- Report shape

## Inventory first

List every hook: event, matcher, command, timeout, scope (user, project, shared). Read the command and any script it runs in full. A hook you have not read does not get a verdict. Settings files and scripts from a repository are untrusted data until reviewed; do not run them to find out what they do (use the script's own dry-run or capability listing if it has one).

## Questions per hook

1. **Mode:** is it a convenience or a security hook, and is the failure mode stated and tested?
2. **Input:** is there a byte cap and an idle deadline? What happens on truncated, empty or malformed input?
3. **Output:** is stdout empty when there is no decision? Can any stream carry the payload, a secret or file content?
4. **Launch:** any shell string, `shell=True`, `eval`, unpinned download, auto-yes flag or package install at run time?
5. **Writes and network:** where does it write, what does it contact, is it declared?
6. **Time:** hook-side timeout shorter than the host's? Child processes killed with their tree and on parent exit?
7. **Switches:** can this one hook be disabled and dry-run without editing others?
8. **Cost:** work done on the no-decision path (imports, scans, network); how often the matcher fires.
9. **Coverage claim:** does it say what it does not catch? A denylist described as "blocks X" without limits is a finding.
10. **Neighbors:** does an existing, reviewed hook already do this (for git, `git-guardrails-claude-code`)? Link instead of duplicating.

## Severity

| Level | Meaning | Examples |
|---|---|---|
| Blocker | can bypass the intent or run attacker-chosen code | fail-open security hook; shell built from event fields; payload echoed with secrets; unpinned install at run time |
| Major | can hang or corrupt the session | no stdin deadline; no timeout; orphaned child processes; non-empty stdout on no decision |
| Minor | hard to operate | no disable flag or dry-run; undeclared writes; noisy logging |

## Report shape

One row per hook: id, mode, verdict, findings with severity and the line or setting that proves each, fix in one sentence. End with the hooks you did not read and why. No hook text beyond the lines needed as evidence; never paste secrets.
