# Domain: supply chain and release

Last verified 2026-12-02. Condensed from the MIT-licensed Cloudflare security-audit skill (SUPPLY-CHAIN-AND-RELEASE.md); attribution in [sources.md](sources.md). Companion to [attack-classes-catalog.md](attack-classes-catalog.md); the candidate gate and verdict states are in [full-audit-protocol.md](full-audit-protocol.md).

#### When to read this file

The target resolves dependencies, builds from untrusted contributions, runs CI, creates release artifacts, signs or promotes builds, loads plugins or updates deployed software. This domain covers trust handoffs from source and dependency to the artifact a user runs. Use [domain-memory-safety-and-binary.md](domain-memory-safety-and-binary.md) for flaws inside a local binary loader and [domain-cloud-and-deployment.md](domain-cloud-and-deployment.md) for runtime workload authority. Split large targets into dependency resolution, CI isolation, artifact provenance, release authorization and updater or plugin trust.

## Core discipline (put in every agent prompt for this domain)

- A mutable or known-vulnerable dependency is not a finding by itself: show who can influence resolution, which build consumes it and what execution or release boundary follows.
- Follow integrity across every handoff: source identity, resolved inputs, build worker, artifact identity, test result, signature or attestation, promotion and update consumer.
- CI configuration is authorization code: establish which event triggered a workflow, whose code runs, which secrets and tokens exist and what it may publish or mutate.
- A checksum fetched from the same untrusted place as the artifact is not independent integrity; identify the trusted root and the failure behavior.
- `confirmed` for in-repo control-flow failures with bounded local validation; `needs_validation` for branch protection, hosted runner, registry, signing-service or production promotion facts that cannot be observed.

## Dependency and build-input classes

**Dependency source and namespace confusion**
Resolver configuration can select an unintended public or private namespace, fallback registry, mirror, repository or source URL. Review package names, source priority, lockfile and checksum use, alternate build files, platform-specific resolution, and first-install versus update behavior.

**Mutable and unbound build inputs**
Builds consume branches, tags, unverified submodules, downloaded tools, generated assets, remote includes, floating CI actions or container tags whose content can change without source review. Require a lower-trust writer and a path into trusted build output; reproducibility alone does not prove authenticity.

**Generated-source and codegen provenance gaps**
Schemas, vendored archives, generated clients, localization, documentation examples or binary blobs produce executable or shipped content without the review and integrity gate source gets. Compare local regeneration with committed output and verify who controls the input and the generator.

**Build-context inclusion**
Secrets, local configuration, repository metadata, test fixtures or developer artifacts enter a package or image because the build context and ignore rules exceed the intended release inputs. Confirm the resulting artifact exposes a real credential, private data or privileged configuration.

## CI and automation classes

**Untrusted code in a privileged workflow**
A pull request, issue comment, fork, dependency update or external event runs contributor-controlled code with protected secrets, write tokens, deployment authority or a trusted runner. Compare trigger type, checkout ref, approval gate, environment protection and permission narrowing; assume no repository-host default that is not in source.

**Workflow command and expression confusion**
Attacker-controlled branch names, commit messages, issue fields, artifact names, matrix values or generated output enter shell commands, template expressions, paths or privileged workflow inputs without canonical validation.

**Cache, artifact, and workspace trust mixing**
A lower-trust job populates a cache, artifact, shared workspace or output that a higher-trust job later restores and executes or releases. Review cache keys and namespaces, artifact producer identity, digest binding, retention, and whether promotion re-resolves by mutable name.

**Automation identity overreach**
CI jobs get permissions beyond the operation, repository, environment or duration needed, and untrusted job inputs can select the affected resource. Missing least privilege alone is hardening; require a reachable privileged action.

## Release and update classes

**Build-to-promotion substitution**
Tests, review, signature and publication refer to mutable tags, filenames, channels or artifact ids rather than the same immutable digest. Check every copy, repack, architecture merge and provenance step between build and release.

**Release authorization and signing-policy gaps**
A release or signature is accepted from the wrong workflow, repository, branch, environment, key role or threshold. Review identity claims inside attestations and verify the consumer validates them, not just a valid signature; rotation, expiry and revocation must fail closed where policy requires.

**Update metadata and rollback confusion**
An updater authenticates payload bytes but not version, product, platform, channel, target path, expiry or rollback state, or accepts metadata and payload from different authorized transactions. Verify atomic installation and recovery; a signature API call with no policy binding is incomplete.

**Plugin and extension trust expansion**
An extension package gains host authority beyond its declared scope, a lower-trust publisher can replace another publisher's identity, or install and update hooks run before authenticity and capability checks. Intended installation of arbitrary same-user plugins is not a privilege boundary.

## Universal moves

- Walk backward from a released digest or installed update to every source, generated input, credential, worker, cache, test result and authorization decision.
- Compare untrusted and protected workflow events side by side; mark each persisted channel crossing between them and require an immutable identity plus producer trust.
- Review revoked key, failed download, missing attestation, partial platform release, rollback and registry outage paths: the failure policy is part of release integrity.

## Validation rules (before reporting any finding here)

1. Name the lower-trust actor, the controllable source, cache, artifact or metadata, the consuming trusted job or updater, and the resulting unauthorized publication, code inclusion, secret disclosure or privileged execution.
2. Prove artifact identity across the broken handoff: a different mutable name or unbound digest must reach a real consumer.
3. Verify built-in package-manager, repository-host, registry and signing defaults for the pinned version; unknown hosted controls mean `needs_validation`.
4. Keep local validation bounded: a harmless fixture repository, a dummy credential marker, a local registry or config and a non-production artifact namespace. Never publish or alter a real release.
5. `confirmed` only with a complete source-visible handoff and a meaningful result; `needs_validation` with the precise branch, runner, registry, signing or deployment fact an owner must observe.
