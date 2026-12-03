---
name: dependency-supply-chain
description: "Choose, declare, lock, update, defend, and vet dependencies: SemVer 2.0.0 guarantees and limits, ranges vs lockfiles (apps lock, libraries declare ranges), deterministic CI installs, diamond/transitive conflicts across npm/pnpm/Yarn/pip/uv/Poetry/Go/Cargo/NuGet, purl and reproducible builds, supply-chain threats (dependency confusion, typosquatting, install scripts, CI compromise), SLSA v1.0, SBOM (CycloneDX, SPDX), OSV, license flagging, plus read-only OSS deep audits of untrusted external repositories using a strict safety envelope and Observation/Inference/Gap evidence ledger. Not for triaging one CVE or scanner alert (use security-audit) or auditing your own application code (use security-audit). Use when adding, pinning, or upgrading dependencies, fixing version conflicts or CI installs, hardening CI or SBOM/SLSA provenance, responding to a suspicious package, or auditing an external third-party repository before adoption."
---

# Dependency Supply Chain

One idea: a dependency is a decision with a lifetime and code you did not write — declare what you accept (a range), record what you got (a lock), install exactly that in CI, treat external repositories as untrusted read-only data labeled Observation/Inference/Gap, and verify what you trust. Sources and unconfirmed claims: [references/sources.md](references/sources.md).

Boundaries: whether one CVE is reachable and how urgent it is, whole-system threat modeling, and auditing your own application code belong to `security-audit`; commit shape to `git-commits-and-prs`; flaky CI to `ci-test-reliability`; cloud app conventions to `twelve-factor-cloud-native`; shipped binary/firmware clean-room analysis to `artifact-clean-room-playbook`.

## Modes and routing

| Task or symptom | Go to | Read when |
|---|---|---|
| **OSS Deep Audit** (vet an external repo before adopting) | [mode-oss-deep-audit.md](references/mode-oss-deep-audit.md) | Auditing an untrusted third-party repository read-only (never run install/build scripts; shallow `--no-checkout` clone; Observation/Inference/Gap evidence ledger) |
| Adding a package | Section 1 (one intake list), then 2 | Deciding whether to adopt, extend, or build a new dependency |
| Bumping a version, "update everything" | Section 3, ecosystem table | Upgrading dependencies safely one step at a time |
| What does `^1.2` / `0.x` / SemVer promise | Block A, [semver-and-version-constraints.md](references/semver-and-version-constraints.md) | Choosing version ranges or assessing breaking-change risk |
| CI rewrites or ignores the lock, `latest` floats | Block A, [lockfiles-and-deterministic-installs-by-ecosystem.md](references/lockfiles-and-deterministic-installs-by-ecosystem.md) | Setting up deterministic read-only CI installs |
| Two packages need different versions of a third | Block A, [resolution-and-diamond-conflicts.md](references/resolution-and-diamond-conflicts.md) | Resolving diamond or transitive version conflicts |
| Package identity, non-reproducible build | Block A, [purl-and-reproducible-builds.md](references/purl-and-reproducible-builds.md) | Using purl syntax, `SOURCE_DATE_EPOCH`, or hash pinning |
| Typosquat, confusion, install-script or workflow compromise | Block B, [threats-and-ci-hardening-controls.md](references/threats-and-ci-hardening-controls.md) | Hardening CI workflows, runners, or subprocess environments |
| "Which SLSA level are we" | Block B, [slsa-and-provenance.md](references/slsa-and-provenance.md) | Verifying provenance or claiming a SLSA Build level |
| Produce or read an SBOM | Block B, [sbom-cyclonedx-spdx-and-minimum-elements.md](references/sbom-cyclonedx-spdx-and-minimum-elements.md) | Generating or reviewing CycloneDX/SPDX inventories |
| Advisory hit, license question | Sections 4–5, [osv-vulnerability-data-and-license-compliance.md](references/osv-vulnerability-data-and-license-compliance.md) | Querying OSV or flagging SPDX licenses for human/legal review |

## Block A. Versions, locks, resolution

- **SemVer 2.0.0.** MAJOR.MINOR.PATCH: MAJOR incompatible, MINOR compatible addition, PATCH compatible fix; lower numbers reset when a higher rises. `0.y.z` is initial development ("Anything MAY change at any time"): treat every `0.x` bump as potentially breaking. A pre-release ranks below its normal version; build metadata after `+` is ignored in precedence. A released version is immutable; deprecation requires a MINOR bump. It is a convention the author follows, not a guarantee a tool enforces; ecosystems lean on it (Cargo unifies by it), so a mislabelled release breaks users.
- **Ranges versus locks.** The manifest holds the range you accept; the lockfile holds the exact closure resolved and tested. Applications and anything deployed: commit the lock and install from it. Libraries: declare the widest range you tested; a library's lock does not flow to consumers (NuGet and Cargo docs say so), so also test the newest range edge in CI. Go is the exception: MVS makes the build list deterministic from `go.mod`; `go.sum` holds hashes, not a resolution.
- **Deterministic CI installs.** Install from the lock and fail if stale; never let CI rewrite it. Floating versions (`4.*`, `latest`) without a lock make two runs differ. Commands are in the ecosystem table.
- **Diamond and transitive conflicts.** Go takes the highest required minimum; NuGet the lowest applicable version with "direct dependency wins"; Cargo unifies SemVer-compatible versions and can keep incompatible majors side by side; .NET needs a single version. Fix with your own direct requirement or a central pin, never by hand-editing the lock.
- **Identity and reproducibility.** Name packages with a purl and pin inputs so builds reproduce (honor `SOURCE_DATE_EPOCH`); syntax in [purl-and-reproducible-builds.md](references/purl-and-reproducible-builds.md).

## Block B. Threats, CI, SLSA, SBOM

| Threat | Cause | First controls |
|---|---|---|
| Dependency confusion | A public package shadows an internal name | Scope internal packages, configure the registry per scope, never fall back to a public index for internal names |
| Typosquatting | Near-identical name installed by mistake | Copy the name from official docs, review every new name by hand, check age, owner, download history |
| Malicious install scripts | Install or build hooks run code | Treat install as code execution; disable lifecycle scripts by default where possible, allow-list the few needed, record an owner per exception |
| Abandoned or compromised package | Maintainer gone, account or release hijacked | Pin, lockfile, review update diffs (new hooks, new transitives), watch advisories, plan a replacement |
| CI or workflow compromise | Untrusted input reaches a privileged job, or a third-party action changes | Read-only default token, pinned actions, no untrusted checkout in privileged triggers, short-lived credentials |

CI hardening: default token read-only, raise per job; pin third-party actions to an immutable commit id from the original repo; never interpolate untrusted fields (PR title, branch name, issue text) into shell, pass them via environment variables and quote; no untrusted PR code in triggers that carry secrets; prefer short-lived federated credentials; publishing credentials separate from test jobs, scoped to one package, behind 2FA. Never run install or build of an untrusted repository on a machine holding credentials.

**Unpinned runners and subprocess environments.** A package runner invoked without a pinned version (`npx some-tool`, `npx -y`, `@latest`, or a local-binary call such as `npx tsc` without the flag that forbids installing) can fall back to fetching a same-named package from the registry, which is a typosquat and confusion path: pin an exact version, or require the already-installed local binary and fail when it is missing. Install with lifecycle scripts disabled and allow-list the few that need them. When launching subprocesses (MCP servers, hooks, build tools), build the child environment from an allow-list and refuse variables that inject code or redirect lookup: library and module loaders (`LD_PRELOAD`, `DYLD_INSERT_LIBRARIES`, `NODE_OPTIONS`, `PYTHONPATH`-style module paths) and `PATH` rewrites.

- **SLSA v1.0 (Build track only).** L0 none; L1 provenance exists (forgeable); L2 hosted build with signed provenance; L3 hardened, isolated builds with the signing secret out of reach of build steps. Provenance counts only if a consumer verifies signer, builder identity and external parameters. Claim a level only when you can name the platform producing the evidence.
- **SBOM.** An inventory of components and relationships for one build or release; formats CycloneDX (JSON/XML) and SPDX. Generate from the build or lockfile, not from memory; record tool, time and scope; state completeness honestly (CycloneDX compositions: complete, incomplete, unknown). One generated after the fact may not match what was built. Store next to the release; sign or hash it.
- **OSV.** `POST https://api.osv.dev/v1/query` (batch: `/v1/querybatch`); body `{"package":{"name":"lodash","ecosystem":"npm"},"version":"4.17.20"}`; ecosystem names are case-sensitive; follow `next_page_token` until it disappears; set the version in one place only. A hit feeds `security-audit`; a miss means "not in OSV", not "safe".

## 1. Before adding a dependency (one list)

1. Need and prior art: can the standard library or code already in the repo do it in a few lines? Then do not add. Otherwise, before writing a utility or integration yourself, look for an existing package, MCP server, skill or repository, reading primary sources (the project's own docs, registry page, repo) before a wide web search, then decide adopt, extend or build and say why. `kiss-yagni-aha` links here for this step.
2. Name: verify against the official project page, not a search result or a model's memory; check age, owner and download history for typosquats.
3. Maintenance and fitness: recent releases, responsive issues, stable major; a license compatible with your use; a dependency footprint you can afford. A dead package is a future fork.
4. Weight: inspect what it pulls in (`cargo tree`, `go list -m all`, the lockfile diff); fewer dependencies, fewer diamonds.
5. License and vulnerabilities: apply sections 4 and 5 below.
6. Install scripts: disable or allow-list; record the owner of each exception.
7. Pin: application gets the lock plus a compatible range; library gets the widest tested range, no exact pin.
8. Group: tests, linters and build tools go in dev, never runtime.
9. One dependency per commit, manifest and lockfile together.

## 2. Lockfile and install rules

CI installs from the committed lock with the read-only form; a job that rewrites the lock is a finding. Review the diff of every update (version, changed hooks, new transitive packages), bots included; auto-merge only after tests and policy checks.

## 3. Rules when updating

Bump one dependency (or one tight group) per commit; read the changelog for the span crossed; run the full tests; prefer targeted upgrades; never hand-edit or delete a lockfile; revert a bump whose fix is large. Numbered list: [dependency-versioning-and-lockfile-guide.md](references/dependency-versioning-and-lockfile-guide.md), section 7.

| Ecosystem | Do | Do not |
|---|---|---|
| npm | `npm ci` in CI; `npm install --save-dev <pkg>` for dev tools; `--save-exact` when you must pin | `npm install` in CI (may rewrite the lock) |
| pnpm | `pnpm install --frozen-lockfile` | `--no-frozen-lockfile` in CI unless a bump is the job |
| Yarn | `yarn install --immutable` | disabling immutability in CI |
| pip | pin with `==`; `pip freeze` as a start; `--hash=sha256:<digest>` | unpinned `pip install foo` in CI |
| pip-tools | `pip-compile requirements.in`, `pip-compile --upgrade-package <pkg>`, `pip-sync` | `pip-compile --upgrade` for a one-package bump |
| uv | `uv add <pkg>`, `uv add --dev <pkg>`, `uv remove <pkg>`, `uv lock --check`, `uv run --locked` | `uv run --frozen` when you need staleness caught |
| Poetry | commit `poetry.lock` for applications; `poetry install` uses it | assuming `pip install` reads it (it does not) |
| Go | `go get <module>@<version>`, `go get -u=patch ./...`, `go mod tidy`, `go mod tidy -diff` in CI, `go mod verify` | `-u` across everything for one fix; `go get -insecure` |
| Cargo | `cargo update <name>`, `cargo tree -d` for duplicates, `--locked` in CI, `cargo install --locked` | `cargo update` with no argument for a single fix |
| NuGet | `dotnet restore --locked-mode` in CI, `RestorePackagesWithLockFile`, central versions in `Directory.Packages.props` | upper-bound or exact-version ranges in libraries |

## 4. One license rule

Identify each component's license with an SPDX identifier (`MIT`, `Apache-2.0`, `GPL-2.0-or-later`). Group as permissive (mostly notices) or copyleft (obligations that can reach code you distribute). Collect and list; do not interpret. Flag unknown, missing, custom, conflicting or copyleft-in-distributed-code cases for human or legal review, before adding and when reviewing an SBOM. Never say something is legally safe or compliant.

## 5. One vulnerable-dependency rule

Ask `security-audit` first whether the flaw is reachable. Then in order of preference: patch (upgrade to a fixed version, run tests); workaround (provider mitigation or disabling the feature, temporary, documented, alert suppression scoped to that advisory); replace with a maintained alternative; last resort, backport the security change onto your version line and track its upkeep. For a transitive package act through the direct dependency that pulls it in. Record the decision and the expiry date of any accepted risk; risk acceptance is a named owner's call, not the agent's.

## 6. What the agent must not claim

- "No vulnerabilities": a clean scan covers known, published, matched entries only.
- "Safe" or "trusted": an SBOM lists components, it proves nothing about behavior.
- "SLSA Lx": without verified provenance from a named builder.
- "Compliant": license output is a list for review, not a legal opinion.
- Any number, version or standard status you did not read this session: say "not verified".

## Quick Decision Checklist

- [ ] Need stated; name verified; maintenance, weight and license checked; right group (runtime or dev)?
- [ ] Application: lock committed; library: wide range, no exact pin?
- [ ] Manifest and lock changed together, one dependency or bump per commit?
- [ ] CI installs read-only from the lock and fails if stale; no `latest` without a lock?
- [ ] Install scripts disabled or allow-listed with owners; update diff reviewed incl. transitives?
- [ ] Changelog read for the span; MAJOR and `0.x` flagged; full tests ran?
- [ ] Conflict fixed with a direct requirement or central pin, not a hand-edited lock?
- [ ] CI token read-only; actions pinned; no untrusted input in shell?
- [ ] SLSA level stated only with verified provenance; SBOM from the build with scope and completeness?
- [ ] Scanner hits routed to `security-audit`; decision and expiry recorded; licenses flagged by SPDX id?
- [ ] External repo audit stayed strictly read-only with no install/build execution and Observation/Inference/Gap labels?
- [ ] Report says what was not checked.

## Deep references

- [mode-oss-deep-audit.md](references/mode-oss-deep-audit.md): read when auditing an untrusted external/third-party repository before adoption (safety envelope, `--no-checkout` shallow clone, Observation/Inference/Gap evidence ledger, scope tiers).
- [semver-and-version-constraints.md](references/semver-and-version-constraints.md): read for SemVer rules, range syntax, what is not guaranteed.
- [lockfiles-and-deterministic-installs-by-ecosystem.md](references/lockfiles-and-deterministic-installs-by-ecosystem.md): read when setting a CI install step or lockfile policy.
- [resolution-and-diamond-conflicts.md](references/resolution-and-diamond-conflicts.md): read when a version conflict appears.
- [purl-and-reproducible-builds.md](references/purl-and-reproducible-builds.md): read for purl syntax, `SOURCE_DATE_EPOCH`, hashes.
- [threats-and-ci-hardening-controls.md](references/threats-and-ci-hardening-controls.md): read for each control and its limits.
- [slsa-and-provenance.md](references/slsa-and-provenance.md): read before stating a SLSA level.
- [sbom-cyclonedx-spdx-and-minimum-elements.md](references/sbom-cyclonedx-spdx-and-minimum-elements.md): read when generating or reviewing an SBOM.
- [osv-vulnerability-data-and-license-compliance.md](references/osv-vulnerability-data-and-license-compliance.md): read for OSV schema notes and license grouping.
- [dependency-versioning-and-lockfile-guide.md](references/dependency-versioning-and-lockfile-guide.md): read for the full original text of the versions-and-locks guide.
- [supply-chain-security-guide.md](references/supply-chain-security-guide.md): read for the full original text of the supply-chain guide.
- [sources.md](references/sources.md): read for retrieved statuses, reading limits, claims not adopted.
- [trigger-evals.md](references/trigger-evals.md): read when tuning the description or checking neighbors.
- [references/existing-audit-skills-compared.md](references/existing-audit-skills-compared.md) — read when you need Existing Audit Skills Compared.
- [references/rea-evidence-and-phase-discipline.md](references/rea-evidence-and-phase-discipline.md) — read when you need REA evidence and phase discipline.
- [references/rea-report-and-handoff-patterns.md](references/rea-report-and-handoff-patterns.md) — read when you need REA report and handoff patterns.
- [references/rea-to-oss-audit-mapping.md](references/rea-to-oss-audit-mapping.md) — read when you need REA concepts mapped to an open-source repository audit.
- [references/read-only-report-folder-and-leads.md](references/read-only-report-folder-and-leads.md) — read when you need Read-Only Report Folder, Unapplied Patches and Unverified Leads.
- [references/repo-recon-and-health-checks.md](references/repo-recon-and-health-checks.md) — read when you need Repo Recon and Health Checks.
- [references/report-templates-and-verdict-rubric.md](references/report-templates-and-verdict-rubric.md) — read when you need Report Templates and Verdict Rubric.
- [references/security-and-supply-chain-pass.md](references/security-and-supply-chain-pass.md) — read when you need Security and Supply-Chain Pass.
