# Legal and Safety: Dual-Use Boundaries for Study and Build Tools

Read before building or exposing any tool that studies or rebuilds software, and before choosing dependencies. Sources: [sources.md](../sources.md) · Last verified 2026-11-30

Not legal advice. Extends [authorization-and-use-boundary.md](../authorization-and-use-boundary.md), [observer-builder-separation.md](../observer-builder-separation.md) and [licence-allowlist.md](../licence-allowlist.md); only what they lack is here.

## 1. Clean-room standard, restated

- Do not copy another product's code, assets or wording.
- Do not read GPL, LGPL or AGPL source of the product you imitate: reading it can taint the rebuild even if nothing is copied. Public documentation and observed behaviour are the allowed inputs.
- An agent that operates the proprietary app writes only a behaviour spec; an agent that writes code never operates that app or reads its install. The attestation template is [clean-room-attestation.md](../../assets/craft/clean-room-attestation.md).
- The original standard was not available; this is rebuilt from the studied project's rule lines.

## 2. Provenance and brand

Every asset and fixture is your own work or allowed by the licence table, with its provenance recorded in the same change. Fonts live in one dedicated place, not scattered. The original's name, wordmark, logos and application icon are outside any code licence and are never reused; a fork of a project with a brand must remove it. Name your features in your own words.

## 3. Licence allow-list delta

The base policy is [licence-allowlist.md](../licence-allowlist.md). Extra points from the studied project:

- Allowed for linked code: MIT, Apache-2.0 (also with the LLVM exception), BSD-2 and 3-Clause, ISC, Zlib, 0BSD, Unicode-3.0, BSL-1.0, CDLA-Permissive-2.0. Font licences (OFL-1.1, Ubuntu font) apply to fonts only. File-level copyleft (MPL-2.0) is allowed per named package, never broadly. Dual licences pass through their permissive option.
- Never linked or bundled: GPL, LGPL, AGPL, SSPL, EUPL, CC-BY-SA families. Programs you only run as separate processes may carry any licence, because you do not copy or ship their code; the person installs them or you download the upstream release on request.
- A new dependency needs an allow-list entry or a recorded decision first; leave it out until then.
- Traps: an image-similarity library under AGPL; a 3D model whose licence excludes some regions; model weights with non-commercial terms (use through a hosted service whose terms allow your use). Prefer royalty-free codecs (AV1, VP9, Opus, FLAC, PNG, WebP) and avoid adding encoders for patent-encumbered ones.
- Check with `python -I scripts/craft_licence_allowlist_check.py`; the dependency scanner of your ecosystem checks advisories, yanked versions, wildcard versions and unknown registries; release bundles carry a generated third-party licence file kept in step with the allow-list.

## 4. Responsible use

Study only software you own or may examine. Never bypass DRM, sign-ins or anti-cheat. Tell the builder not to copy logos, photographs or text unless the owner confirms. Asset extraction never decrypts or cracks. A rebuild of a game or app from a Deep study is private unless the owner allows more.

## 5. Consent and approvals for a builder agent

Group actions into kinds: web, commands, files outside the project, push and publish, deletes outside the project, system changes, other tools. Each project sets allow, ask or refuse per kind; asking offers "once" and "always"; the builder may only tighten, never loosen. "Always" on push, delete or system change covers the whole kind, so word the card honestly. Edits inside the rebuild folder and a fixed list of build commands are pre-allowed; dev servers are refused. Document plainly that this raises the bar and is not a wall: a builder allowed to run any command acts with the person's rights. A refusal says how the person can allow it, and a way exists. Read shell commands word by word in the shell that runs them; remember dangerous kinds whole, not by first word. Consent is `consent_required`-style: ask, never route around.

## 6. Installing dependencies runs code

Install scripts, build scripts and source packages execute during installation. Ask before a new kind of command; use the no-scripts option when you can; do it in a throwaway folder first when the source is unknown.

## 7. Secrets in tools

Settings and plugin environments hide secret values in every output; journals redact by field name and tests prove it; password fields never expose title or value in a UI tree; a narrower mode (restricted, web only) must not gain stored sign-ins through a default; "never store a password" covers what the browser itself offers to keep. A filter written for one text type is tested on what must survive as well as what must go.

## 8. Hostile input and the never-crash rule

Every parser is bounded (size caps, nesting guards, row caps with a truncation report) and fails closed. Reportable defects: a crash, hang or runaway memory on any file or page; target code running without consent; an agent acting outside its project; secrets in logs or output; a plugin escaping its sandbox. Report vulnerabilities privately.

## 9. Plugins and sandboxes

Component plugins import nothing, have a work limit and a memory limit, and start fresh per call; tool-server plugins ask before each call. Host packaging can change the picture (a sandboxed package cannot launch the host browser or write the agent's own config folder); document the consequences and keep the agent's own sign-in separate.

## 10. Using another vendor's agent as a builder

Run the vendor's own unmodified program with the person's own sign-in; never read, store or forward credentials; no resale of access; only documented flags; no vendor logos as feature names; a managed tier uses an API key.

## 11. Never

A study or build tool must not defeat protection, run target code without consent, touch a live third-party system, copy protected material into a handoff, or present a pass as proof of safety.
