# Report and Handoff

Read at phase 8. Template: [report-template.md](../assets/report-template.md). Sources: [sources.md](sources.md) · Last verified 2026-11-30

The write-up is where honest limits are easiest to lose. Build it from the ledger, not from memory, and let a reader who never saw the session see exactly what was established, what was not, and what would settle it.

## 1. Shape of the write-up

1. **Identity and authorization**: target line, gate outcome, tool versions, scope and highest rung reached.
2. **Answers**: each question from the request closed as answered, partial or unresolved, with one sentence and the rows behind it. An answer is never more certain than its weakest supporting row.
3. **Ledger**: the table, passing `ledger_lint.py`. Observation, Inference and Gap stay visibly separate.
4. **Gaps and effects not exercised**: each Gap with what would resolve it and the authority needed; the rungs never climbed; search boundaries, truncations and sampling.
5. **Rebuild and parity** (if any): spec check result, who observed, built and verified, contamination check result, matrix summary, rounds, stop reason, unknowns.
6. **Release exposure** (own build): fixed ids with status, coverage, inapplicable list. No grade.
7. **Next steps**: each with the permission, environment or tool it needs and an owner.
8. **Status**: complete for the stated questions, partially complete (list the open ones), or blocked (name what is missing). Do not round up; do not call a broad investigation complete while a required question is open.

## 2. Wording rules

- Say "static analysis shows" for what was read and "a run showed" for what was observed. Never imply a static pass observed execution.
- "Not found" always carries its search boundary. "Absent" is reserved for a complete, compatible set.
- Name tool versions; analysers change between releases and results can differ.
- Analysis output can be wrong. Mark consequential claims with the second observation that supports them, or as single-source.

## 3. Handoff to another person or session

The handoff is the report plus: the ledger file, the spec (if built), the matrix, the licence and asset table, and the commands to rerun the scripts. It never includes the artifact, extracted code, raw captures or the analysis database. Say where those are kept, who may open them and when they will be deleted.

If work will continue in a fresh session, add a short "where I stopped" block: the last rung climbed, open rung requests, the next three actions, and what not to repeat (searches already done, with their boundaries).

## 4. Scrub before sharing

Run `python -I scripts/secret_path_scan.py REPORT_FOLDER`. Fix every finding: replace home paths with a placeholder, remove tokens and rotate any that were live, drop session values from captures. Re-run until clean. The scan never prints what it matched, so its output is safe to paste into a ticket.

## 5. Retention and publication

Keep evidence only as long as the questions need it and in a place with the access you declared in the gate. Do not publish the artifact, extracted proprietary code, decompiled listings or samples of malware. Share hashes, rule ids, locations and the report. Results of analysis grant no rights to the original program.

## 6. Hand-off with `dependency-supply-chain`

The boundary runs both ways. A **source repository** (clone, manifests, history) belongs to `dependency-supply-chain`; a **shipped artifact, binary, packaged app or rebuild** belongs here. When both exist (an app and its public repo), split the work: the repo audit answers what the source says, this playbook answers what the shipped build contains and does; a mismatch between them (a release asset that is not the tagged source, extra files, minified blobs) is recorded as a Gap in both reports, never resolved by assuming one side.

Both skills share one ledger format: Observation, Inference, Gap, with evidence, coverage and confidence ([ledger-template](../assets/ledger-template.md)). Carry row ids across the hand-off by prefixing them (`ART-F3`, `REPO-F7`) so a claim can cite the other report. Hand-off note: the question, the other skill's findings you rely on (as Inference at most until you re-read them), the artifact hash and the repository commit being compared. Never pass the artifact or captures into a repo-audit session, or repo text into an observer session that must stay clean-room.

## 7. Closure checklist

- [ ] Every request question has a status and its rows.
- [ ] Every Gap says what would resolve it.
- [ ] Effects not exercised are listed.
- [ ] Lints pass; scrub passes.
- [ ] Status line is one of the three and matches the facts.
