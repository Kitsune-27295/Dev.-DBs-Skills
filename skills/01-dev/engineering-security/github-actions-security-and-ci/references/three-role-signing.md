# Release pipeline in three roles: build, sign, verify

Read when: designing or auditing a pipeline that builds artifacts and signs, notarizes or publishes them (installers, binaries, packages), when a signing key or token must exist in CI, or when you must prove by test that a workflow change cannot give the build step the secrets.

Facts marked "reference project" come from the nightly release pipeline of the Craft Anything repository (MIT OR Apache-2.0) and the CI of REA (MIT), read 2026-12-19. Version numbers and hashes there are examples, not pins to copy.

## Contents
- The three roles
- Wiring the roles in workflows
- Prove the split by mutating workflows
- Per-download pins and publish hygiene
- Honest limits
- Review points the source leaves open
- Checklist

## The three roles

| Role | Holds secrets | May do | Must never do |
|---|---|---|---|
| Build | none | compile, package unsigned output | start with any signing variable present in its environment |
| Sign | all signing material | take the unsigned artifact, sign, notarize, write one output | compile, or run anything from the payload |
| Verify | none | check the signed output with an empty environment | start with signing variables present; trust the signer's word |

Details that make each role real, not nominal:
1. **Build refuses secrets.** A first step checks a list of signing variable names (certificate, passwords, cloud-signing credentials, signing keys) and aborts if one is set. Do the same in the Windows packaging script with a separate "check build environment" mode that cannot sign.
2. **Sign refuses fallbacks.** All required secrets must be present. There is no ad-hoc or unsigned fallback in the signer, because a quiet fallback produces a release that looks signed. (A stable-release packager may fall back to unsigned with a warning; a trust pipeline must not.)
3. **Sign never builds.** It takes the unsigned archive, writes only the declared output file by exclusive creation (never replacing one), and removes its temporary keychain and work directory on every exit path.
4. **Verify runs the payload last, without secrets.** The first run of the product's own code (for example the version query) happens here, with an empty environment and a hard time limit, and the output must match an exact expected string with nothing extra on stderr.
5. **Verify checks identity against a pinned expectation:** the signing team identifier or key fingerprint supplied from policy, hardened runtime and secure timestamp, a stapled notarization ticket, and the OS gatekeeper's verdict. `--expect signed|unsigned` makes the same script cover pull-request builds.

Artifact intake between roles is hostile input: accept flat member names only, regular files only, no links, caps on member count and size (reference project: 128 members, 512 MiB each, 1 GiB total), exclusive creation with no link following, and a private working directory owned by the runner user with no group or other permissions.

## Wiring the roles in workflows

This extends the privileged-trigger rules in the main skill.
- The producer workflow has no secret bindings at all. The signer workflow lists exactly the secrets it needs, and the caller may pass only that reviewed list. An `environment:` binding (with its approval rules) sits only in the callee that actually signs.
- Run the signer on its own dedicated branch. Automatic dispatch is transport only: triggered by `workflow_run` completion of the producer on the default branch, first attempt only, with `permissions: {}`, a single job, and no checkout, no `uses`, no environment, no secrets. A manual trigger is limited to a reviewed list of actors that does not overlap the automatic one.
- Serialize release jobs in one concurrency group with `cancel-in-progress: false`, so a newer run cannot cancel a half-signed release.
- No cache actions inside the trusted closure; a restored cache is untrusted input to the signer.
- Keep the schedule and trigger set pinned by a test. An accidental `on:` change should need review.
- A policy file holds the facts the verifier trusts: repository, workflow paths and ids, tooling revision, platforms, maximum artifact age (at most seven days in the reference project), maximum artifact size and the expected signing identities. Keep it in the repo and validate its schema in a test.

## Prove the split by mutating workflows

Prose and review do not hold a workflow invariant; a test must. The reference project's tests read the real workflow files, apply a text mutation, run the same validator the CI uses, and require it to reject the result.

1. Write small validators that parse the workflow text and answer one question each: which secrets does this job bind, from which sources, under which names; which triggers exist; which jobs and keys does the dispatch workflow have.
2. Write a positive test: the real files pass.
3. Write mutation tests, each expecting a rejection:
   - rename a secret's source, remove a binding, duplicate a name, add a YAML alias or merge key, move a secret reference outside the reviewed map;
   - append a secret-bearing step or environment block to the producer;
   - add a cache step to a trusted job, or add `uses`, `environment` or a secrets reference to the dispatch job;
   - widen, reorder or re-case the reviewed actor list, or alter a guard expression;
   - pin the schedule and the trigger set with exact assertions, so an edit to either needs review.
4. Have the validators refuse YAML features they cannot reason about (anchors, aliases, merge keys, nested flow style, tabs) instead of parsing them loosely.
5. Practice added here, in the spirit of testing the oracle: confirm each mutation test fails when its validator is stubbed out. A mutation whose target text was not found passes for the wrong reason, so assert that the mutated text differs from the original (the reference tests assert the original snippet exists before replacing it).

## Per-download pins and publish hygiene

- Every tool the pipeline downloads has a pinned version and a pinned SHA-256, checked before use, for each architecture. A mismatch fails the job. Examples in the reference projects: AppImage tool and runtime, a decompiler distribution, a disassembler, a linter, a registry publisher, Node headers checked against the published checksum list.
- Download over HTTPS only (`--proto '=https'`) and require HTTPS at every redirect.
- Where upstream publishes no signature, a pinned hash is the floor; say so in the notes, and do not describe it as verified authorship.
- Install packages in CI with `--ignore-scripts` and strip any variable that re-enables scripts. Keep the third-party action list on full commit SHAs (the main skill owns this rule); the reference project's REA workflows did this together with `persist-credentials: false` and minimal permissions.
- Before publishing: claim the release candidate (so two runs cannot both publish), then compare the published bytes with the qualified tarball. Provenance via OIDC needs `id-token: write` on that job only.
- A lane or tool that is required but missing must fail the job (a `--require-tools` style switch). A skipped lane does not count as a pass; if the lane planner is unsure which tests apply, it runs everything.

## Honest limits

- Text-level validators are heuristics, not a model of the CI platform. They guard against edits, not against a compromised runner. The reference project says its archive intake is not a sandbox against root or a malicious process under the same user.
- The split limits blast radius. It does not make the signed software trustworthy.

## Review points the source leaves open

Treat these as findings when you reuse the method; the reference project did not fix them at the time of reading.
- **Unpinned signing client:** the Windows signing script downloaded a signing client package from a package feed with no version and no hash. Pin both, or vendor and hash.
- **Plain-HTTP timestamp URL:** timestamp services over `http://` can be tampered with in transit. Use an HTTPS endpoint if the service supports it, otherwise record the exception and the compensating check.
- **Secrets as command-line arguments:** certificate passwords and notarization passwords passed as flags are visible in the process list of the runner. Use environment variables read by the tool, standard input, or a stored keychain profile.
- **Action referenced by branch:** shared workflows called at `@main` follow whatever lands on that branch. Pin to a full commit SHA. In that repository a test asserted the branch name, which shows a test can lock in a bad choice: review the test's assertion too.
- **Sandbox escape permission:** a Flatpak manifest granting talk access to the Flatpak host service lets the app run commands outside its sandbox. List each permission in review (host filesystem, network, device, session bus names) and justify it.
- **Unsigned fallback exit code:** a packaging script that warns and exits 0 when no signing credentials exist yields an unsigned release from a green job. Require signing explicitly for release builds.

## Checklist
- [ ] Build job aborts when any signing variable exists; signer holds every secret and compiles nothing; verifier has none?
- [ ] Callers pass only the reviewed secret list; `environment:` only on the signing callee; dispatch is transport only?
- [ ] Mutation tests cover secret binding, triggers, cache steps, actor list, and each fails when its validator is disabled?
- [ ] Every download pinned by version and SHA-256 per architecture; HTTPS at each redirect?
- [ ] Signing material never in command-line arguments; timestamps over HTTPS; no `@branch` action references?
