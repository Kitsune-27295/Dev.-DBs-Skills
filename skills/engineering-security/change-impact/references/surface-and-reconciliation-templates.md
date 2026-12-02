# Surface and Reconciliation Templates

Last verified 2026-12-01. Shapes for the two documents the skill produces. Keep each cell short; evidence is a command and its result summary, or a file and line.

## Contents
- Surface table
- Evidence line
- Risky-class gate
- Reconciliation table
- Worked example

## Surface table

| Axis | Item | Effect | Evidence | Status | Check that would settle it |
|---|---|---|---|---|---|
| Code | `OrderService.total()` callers | signature change | search `total(`: 14 hits in 6 files | proven | n/a |
| Data | cached totals in a key-value store | stale shape | none found in repo | unverified | ask the owner of the cache |

Status is `proven` or `unverified`; nothing else. A row without evidence cannot be `proven`.

## Evidence line

`query -> result`: what was searched (tool, pattern, scope), the count, and whether generated or vendored paths were included. Record zero results too.

## Risky-class gate

| Class touched | Rollback path | Compatibility window | Irreversible effects | Verdict |
|---|---|---|---|---|
| Migration | steps and the point after which it is costly | how long old and new coexist, and how that is observed | data dropped, messages sent | ready / blocker (name the missing item) |

## Reconciliation table

| Item from the surface | In the diff? | Test or check run this session | Artifact synced | Note |
|---|---|---|---|---|
| callers of `total()` | 14 of 14 updated | unit suite, result summarized | changelog yes, API doc no | doc missing |
| (not in surface) `report.py` | yes | none | n/a | drift: explain or revert |

Overall: aligned, aligned with listed drift, or not aligned; list open `unverified` rows.

## Worked example

Change: rename the response field `userName` to `username` in one endpoint. Surface: the handler and its tests (proven by search), a mobile client in another repository (unverified: ask its owners), a dashboard query reading the stored field (proven in one saved query). Gate: interface break, so a compatibility window is required: both fields returned for a period; rollback is reverting the handler, and nothing irreversible occurs. Missing window length is a blocker until someone states it. After implementation, the diff also touched a serializer used by two other endpoints: listed drift with a reason.
