# Formats, Docs, Release and Examples

Read when you persist records, document a project, or ship a build. Sources: [sources.md](../sources.md) · Last verified 2026-11-30

## 1. Versioned files

Every persisted record has a version field, a named owner and a migration step. Rules the studied project follows:

- Parse into a raw tree first, migrate old versions up in order, then decode into typed data. A missing version means 0 (or the first version, say which).
- A newer file than you know: open read-only, never save over it, tell the person to update; a build that read it before a newer program migrated it must not save either.
- Unsupported, malformed, linked, non-regular or oversized records are preserved, never treated as absent and never overwritten.
- A caps file (a queued request, a feed) states its size limit; the reader refuses past it.
- Persist the person-owned fields (budgets, approvals) only through the person's own path.
- Mode and provenance travel in the record (a Deep session migrates as Deep).
- One atomic writer for the whole program: a temp file in the destination folder, mode restricted to the owner from the first open, a short retry on Windows. Do not write another.
- Records without a version get one the first time their shape changes.

Typical records: the project manifest, build progress, a queued request, settings, project metadata, a conversation transcript, a mechanics sheet, a self-test result, usage totals, questions, pins, a recorded-response stand-in, a resumable export state, a feed, an inbox delivery receipt. Choose your own names.

## 2. Schemas

Generate JSON schemas from the typed definitions and fail the build when the committed copy differs (`--check`). Do not copy another project's schemas; the six it publishes (manifest, build progress, mechanics, self-test, export state, stopped-analysis) are product-specific.

## 3. Documents map for a project

A short README (plus translations if you serve other languages), one rules file for agents (and a one-line include for other agent tools), contributing and security files, a plan with ids, a status file, a log of past plan items, a pitfalls file of what happened and the rule, a generated tool list and a naming-scheme page, one page per supported agent program, an extension guide, a file-format page, a localisation page, a design-system page, a licence page and a release page. Keep pitfalls short: what happened, then the rule; add an entry when you make a new mistake worth not repeating. Keep large plan and status files out of agent context unless needed.

## 4. Assets and credits

Application icons, fonts and icon sets are credited in an attribution file and a notice; the project's own brand is not licensed with its code. Do not ship any of them in a rebuild of the thing they came from.

## 5. Release process

1. One source for the version; a single command sets it everywhere.
2. Release by fast-forwarding a protected release branch; its workflow builds all platforms, signs in a protected environment (a fork's run is unsigned) and creates a draft.
3. Before publishing, check the **packaged** build on each platform with a real signed-in agent: the bundled command-line program's version equals the candidate; the server it starts is the bundled one; the reported mode is correct; an approval card is displayed and answered "once" and the builder continues; the build and its checks reach Ready; the result launches and does what was asked. A source build proves nothing about the package.
4. Record package file name, version, commit, OS and agent versions, request, tool result, card and answer, outcome. No credentials, no personal paths. A platform not checked is recorded as pending and the release stays a draft.
5. After publishing: for each ticket waiting on a fix, verify the published tag contains the fix (`git merge-base --is-ancestor FIX TAG`), read the ticket's version and symptoms, close with the version and a link, and say whether the case was reproduced or checked another way. Keep a ticket open when the cause is uncertain.

## 6. Packaging and continuous integration (low priority)

Windows installer and portable archive (several architectures), macOS image notarized plus a command-line archive, Linux AppImage, Flatpak, deb, rpm and tarballs, FreeBSD tarball, a web archive, and a checksum file. Workflows for check, nightly builds with signing policy, packaging lint and platform extras; code-quality and review bots; dependency updates; a workflow linter. Do not change workflows in a feature change; do it in its own change.

## 7. Verify a downloaded macOS app

`spctl --assess` (accepted), `xcrun stapler validate` (ticket present), `codesign --verify --deep --strict` (valid). The authority shows a developer identity. If any fails, do not run it; report.

## 8. Examples

Two tiny component plugins (a tool and a check) exist in the studied project as build exercises. Their Rust sources are excluded here; the plugin contract is in [interfaces-backends-and-plugins.md](interfaces-backends-and-plugins.md). A minimal plugin skeleton for your stack is better than a copy.
