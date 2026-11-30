# Claim ticket and claim registry

Post the ticket before writing code, on a branch with a type prefix and the task id. Keep the registry table where every worker reads it; check it with `python -I scripts/craft_claim_ledger.py claims REGISTRY.md`. A late claim is recorded as late.

## Ticket (one comment per claim)

```
claimed: (owner), task (id), branch (type/id-slug)
scope: (one sentence: what changes and what does not)
searched: open and closed items for the same work, and recent commits touching (files), on (date): (result)
stop rule: I will say here if I stop; two failed fixes of one check end my attempt
```

When stopping: `stopped: (reason, what was tried, where the branch is)`. When a PR exists: `in PR (number)`. When replacing someone's work: replay it on a new branch, write `supersedes (number)` in the new PR, comment on the old one.

## Registry

Status: claimed, in-pr, merged, released, stopped, superseded. Dates are ISO. Delete the example rows.

| Task | Owner | Branch | Status | Claimed | Work started | PR | Supersedes | Updated | Note |
|---|---|---|---|---|---|---|---|---|---|
| T-1 | EXAMPLE-ana | feature/t-1-parser | in-pr | 2026-11-20 | 2026-11-21 | #10 | - | 2026-11-28 | - |
| T-2 | EXAMPLE-bob | bugfix/t-2-crash | stopped | 2026-11-22 | - | - | - | 2026-11-27 | two fixes failed the same check; draft branch kept |
