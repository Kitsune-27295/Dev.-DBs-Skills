# Pitfall Index: Design, State, Settings, Secrets and Errors

Read when a bug involves saved state, defaults, two writers, a secret, a retry or a wrong error message. Sources: [sources.md](../sources.md) · Last verified 2026-11-30

Hub: [pitfall-index.md](pitfall-index.md). Naming, layers, routing and engine lessons: [pitfall-index-design-and-routing.md](pitfall-index-design-and-routing.md).

## State, files and settings

| Class and symptom | Cause | Fix |
|---|---|---|
| A cached "ready" flag outlives its provider | Success cached across a provider failure | Cache unavailable for one call; reconfirm success before checking budgets |
| Two writers to one file; a run undid the person's change | Saved from a stale copy; two threads shared a temp name | One owner per file; person-owned fields change only through their own path; one atomic writer; merge what is on disk first |
| A stale settings snapshot overwrote a later choice | Guard released after cloning | Hold the guard through the disk write; on exit merge the latest, defer if busy |
| Defaults saved over the real settings | A non-blocking read fell back to defaults; any read error meant "no file"; a link's missing target meant "not found" | A fallback never stands in for data that is saved back; only "not found" on the path itself (do not follow links) means nothing to lose; mark "not loaded" defaults unsavable; keep byte-exact backups |
| UI shows a saved change that was not saved | Memory changed before the disk write | Save first, change memory after; retry on Windows; show errors where the person looks |
| A private temp file was readable briefly | Created with default mode then restricted | Set the restricted mode in the first open; short temp names beside the destination |
| A copy kept in sync from one side | Per-run copies of keys or settings | State several sessions share lives outside them under its own lock; copying code tries the lock |
| A tool locked the session it was called with; two locks in one statement | Guard lives to the end of the statement | Read the session once; check for double locks by scan; say how long since anything happened |
| An id meaningful on one computer lives in a synced folder | Session id points to local storage | Store what it points to; "not here" is a typed signal; never retry what cannot succeed |
| A per-run id a provider expects to be stable | Fallback id per run | Give each saved backend its id once at startup |
| A retry restarted a finished build | "No message" read as "brand new" | Decide from what the project records |
| Context added to the message not the note | Two delivery paths | Put shared context where every path reads it; mark told only when read |
| Files read during drawing froze the window | Disk I/O in the render path | Read on a worker; draw from memory |

## Secrets, errors and filters

| Class and symptom | Cause | Fix |
|---|---|---|
| Showing settings showed secrets | Whole struct printed | Hide in every printer; test that it does not appear |
| Network access became account access | A new default reached stored credentials | Re-check every mode that admits the tool; cover browser-saved passwords |
| A secret check matched a word inside a name; secret files ignored only by a personal ignore list | Substring match; local config | Name exceptions; ignore in the repository's own file |
| A filter written for one text broke another | Scrubber ran on scripts | Test what must survive as well as what must go |
| An error points at nothing; a retry erased recovery advice | Missing detail; wrapper default | Say what ran and what it printed; log the rest; keep supplied remediation |
| A rule in the brief taken for a guard | Agents write where told not to | Treat files a run depends on as changeable; the error says what the file is |
| A stopped call broke the next request; reset lost on failure | Unpaired calls; save only on success | Every call has a result; persist on terminal errors too |
| A command read as one shell and run by another; lower-cased paths; `cd` resolution | Parsing differs from execution | Judge a command in the shell that runs it; compare paths as written; unknown folder means refuse relative deletes |
| Money summed to "-0.00"; cost totals double counted | Empty float sum; session running totals | Start the fold at zero; add only the increase |
| A probe started what it asked about | Asking a model server about an unloaded model loaded it | Ask a server that starts models on request only for its list |
| One field, two meanings; docs and titles drift; placeholders rewrite each other | Producers differ; chained replaces | Say what the field counts; update docs in the change; fill in one pass |
