# Sources: Dependency Supply Chain

One file, one section per origin. Statuses and dates are those recorded when each origin was authored (2026-11-25); the merge did not re-fetch anything.

## Origin: dependency-management-and-versioning (versions, locks, resolution)

Every URL below was checked during skill authoring (2026-11-25).

| Source | Retrieved status | What it contributed |
|---|---|---|
| https://semver.org/ | Retrieved (fetch OK) | Increment rules, `0.y.z`, pre-release precedence, build metadata, immutability, deprecation |
| https://github.com/package-url/purl-spec | Retrieved (fetch OK) | purl format and examples; states it is Ecma standard ECMA-427 |
| https://reproducible-builds.org/docs/source-date-epoch/ | Retrieved (fetch OK) | `SOURCE_DATE_EPOCH` meaning and usage |
| https://go.dev/ref/mod | Retrieved; first 200000 of 215534 characters read | MVS, no lockfile, `go.sum`, `go mod verify`, `go mod tidy`, `-mod=readonly`, `go get` flags, replace, retract |
| https://doc.rust-lang.org/cargo/reference/resolver.html | Retrieved (fetch OK) | Resolver behavior, SemVer unification, resolver versions, `Cargo.lock` priority, `--locked`/`--frozen` |
| https://doc.rust-lang.org/cargo/guide/cargo-toml-vs-cargo-lock.html | Retrieved (fetch OK) | `cargo update` forms; no library-vs-binary guidance on this page |
| https://doc.rust-lang.org/cargo/faq.html | Retrieved (fetch OK) | "Why have Cargo.lock in version control?" |
| https://learn.microsoft.com/en-us/dotnet/standard/library-guidance/dependencies | Retrieved (fetch OK) | Diamond dependencies, NuGet range guidance for libraries |
| https://learn.microsoft.com/en-us/nuget/concepts/dependency-resolution | Retrieved (fetch OK) | Four resolution rules, prerelease rule |
| https://learn.microsoft.com/en-us/nuget/consume-packages/central-package-management | Retrieved (fetch OK) | CPM files, properties, transitive pinning, VersionOverride |
| https://learn.microsoft.com/en-us/nuget/consume-packages/package-references-in-project-files | Retrieved (fetch OK) | Lock file, locked mode, library vs application lock advice |
| https://docs.npmjs.com/cli/v10/commands/npm-ci | Retrieved (fetch OK) | `npm ci` semantics |
| https://docs.npmjs.com/cli/v10/commands/npm-install | Retrieved (fetch OK) | `--save-dev`, `--save-exact`, `--ignore-scripts`, lock precedence |
| https://docs.npmjs.com/cli/v10/configuring-npm/package-lock-json | Retrieved (fetch OK) | Purpose, commit advice, `integrity` |
| https://docs.npmjs.com/cli/v10/configuring-npm/package-json#dependencies | Retrieved (fetch OK) | Range operators, dev/peer dependencies, overrides |
| https://pnpm.io/cli/install | Retrieved (fetch OK) | `--frozen-lockfile` and CI behavior |
| https://yarnpkg.com/cli/install | Retrieved (fetch OK) | `--immutable`, `--check-cache` |
| https://pip.pypa.io/en/stable/topics/repeatable-installs/ | Retrieved (fetch OK) | Pinning, `pip freeze`, `--hash=sha256:`, `--no-deps` |
| https://pip-tools.readthedocs.io/en/stable/ | HTTP 302 to https://pip-tools.pypa.io/en/stable/ | Redirect only |
| https://pip-tools.pypa.io/en/stable/ | Retrieved (fetch OK, after redirect) | `pip-compile`, `pip-sync`, `--generate-hashes`, `--upgrade-package` |
| https://docs.astral.sh/uv/concepts/projects/sync/ | Retrieved (fetch OK) | `--locked`, `--frozen` with `uv run`, `uv lock --check` |
| https://docs.astral.sh/uv/concepts/projects/dependencies/ | Retrieved (fetch OK) | `uv add`, `--dev`, `--group`, `uv remove` |
| https://python-poetry.org/docs/basic-usage/ | Retrieved (fetch OK) | Lock behavior, commit advice, pip ignores the lock |

Not fetched (from the candidate list): docs.kernel.org reproducible builds, SemVer rc.2, the supply-chain, SBOM, SLSA and OSV pages (owned by `software-supply-chain-security`), the Python packaging tutorial, go.dev/doc/modules/gomod-ref. No fetch failed outright; the only anomaly was the pip-tools redirect.

### Reading limits

- Pages were read through a summarizing fetch tool, so exact wording was checked only where a quote appears in the references.
- The Go module reference was read up to character 200000 of 215534.
- The SemVer, purl and Poetry pages were summarized; ranges syntax for Poetry was not defined on the page read.

### Claims not adopted as fact

- Any numeric limit or rate limit for registries or OSV: not checked here.
- `pip install --require-hashes`: not on the pip page read; only `--hash=sha256:<digest>` is cited.
- `uv sync --locked` and `--frozen`: the page showed them only with `uv run`; the `uv sync` forms are not claimed.
- `poetry lock`, `poetry check --lock`, `--no-update`: not on the page read. `poetry update` is stated by the page in prose only.
- Library-versus-binary lockfile advice for Cargo: not on the pages read; the FAQ says it depends on the package.
- `cargo update -p`: not on the page read; the positional form is used.
- VERS (version range syntax) as part of the purl ecosystem: the repository page only lists a file name; not described here.
- ISO standardization of purl: the page says it is being progressed; not stated as done.
- npm and pnpm hoisting or dedupe rules, Yarn resolutions, pip's resolver backtracking, uv universal resolution, Poetry's solver: not fetched; not claimed.
- Blog posts and the secondary pages on the candidate list: not used.

## Origin: software-supply-chain-security (threats, CI, SLSA, SBOM, OSV, licenses)

Every URL below was checked during skill authoring (2026-11-25).

| Source | Retrieved status | What it contributed |
|---|---|---|
| https://cheatsheetseries.owasp.org/cheatsheets/Software_Supply_Chain_Security_Cheat_Sheet.html | 200 OK | Stage-based threat grouping, pinning, platform provenance, least privilege |
| https://cheatsheetseries.owasp.org/cheatsheets/Vulnerable_Dependency_Management_Cheat_Sheet.html | 200 OK | Patch, workaround, replace, no-fix and backport cases; transitive handling |
| https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions | 200 OK | SHA pinning, read-only token, script injection, risky triggers, secrets |
| https://github.com/ossf/package-manager-best-practices/blob/main/published/npm.md | 200 OK | Lockfile and read-only install, signature check, 2FA; does not mention ignore-scripts, provenance or trusted publishing |
| https://slsa.dev/spec/v1.0/levels | 200 OK | Build L0-L3 definitions; only the Build track in v1.0 |
| https://slsa.dev/spec/v1.0/provenance | 200 OK (page marked Retired; 1.2 shown as current) | Predicate type, fields, consumer verification |
| https://cyclonedx.org/specification/overview/ | 200 OK | Version 1.7, ECMA-424, formats, media types, compositions |
| https://spdx.dev/use/specifications/ | 200 OK | SPDX 3.0 current, ISO/IEC 5962:2021 link, version table |
| https://spdx.org/licenses/ | 200 OK | Identifiers, list version 3.29.0, WITH and + syntax |
| https://google.github.io/osv.dev/api/ | 200 OK | Endpoints, no-limits statement, 32 MiB cap |
| https://google.github.io/osv.dev/post-v1-query/ | 200 OK | Base URL, request shapes, pagination, matching rules |
| https://ossf.github.io/osv-schema/ | 200 OK | Schema 1.9.2, required fields, range types |
| https://www.cisa.gov/topics/information-communications-technology-supply-chain-security/sbom | 200 OK | SBOM definition, 2026 minimum-elements update listed, no formats named |
| https://www.nist.gov/itl/executive-order-14028-improving-nations-cybersecurity/software-supply-chain-security-guidance-20 | 200 OK (page appears genuine: nist.gov address, created and updated dates; the fetch tool could not independently confirm) | SBOM purpose, limits, capability tiers |

### Reading limits

Pages were read through a summarizing fetch tool, so wording is paraphrase, not quotation. Pages with dynamic content may differ from the live site. The SLSA pages were the retired v1.0 copies. The SPDX license page and the CISA page showed no per-page dates beyond those stated above.

### Claims not adopted as fact

- Exact SBOM minimum-element field lists (CISA 2026 update, NTIA): not enumerated on fetched pages.
- SPDX file serializations (JSON, tag-value) and expression operators AND, OR, `LicenseRef`, `NOASSERTION`: not on fetched pages.
- npm `--ignore-scripts`, npm provenance and trusted publishing: not on the fetched npm guide; verify in current npm docs.
- Dependency confusion and typosquatting definitions: not defined on the fetched pages; descriptions are the skill's own.
- SLSA 1.2 changes: only the retired v1.0 text was read.
- OSV limits: a reading from the API page on this date, may change.
- Blog sources in the candidate list (not fetched): pointers only.

## Merge 49 (added 2026-12-01)

Ideas only, no text copied, from ECC v2.2.3 (MIT) observation fichas: `search-first` (ECC-skills-S04.md, "MERGE (deltas)"): prior-art search and adopt/extend/build decision, fitness criteria (section 1, items 1 and 3). Fixation of MCP / npx references (ECC-hooks-mcp.md, "5. Fichas, MERGE"): unpinned runner and typosquat risk, forbidden environment variables for subprocesses (Block B paragraph); install scripts disabled: already covered by the Block B threat table and section 1 item 6 (registered, not duplicated). `common/development-workflow` (ECC-rules.md, "Common - detalhe"): research-and-reuse step, primary sources first (section 1 item 1). The "typosquat via `tsc`" scenario is a hypothesis in the ficha, not confirmed here; the variable list is our own and illustrative, verify against the host's docs.
