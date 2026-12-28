# Multi-host distribution without drift, plus plugin and marketplace facts

Read when one skill or ruleset ships to several agent hosts, when you keep copies of a rule in several files, when a release must reach users of plugin or marketplace installs, or when writing an installer or uninstaller. Sources: a multi-host skill project's scripts, tests and contributing guide (ponytail, MIT) and a curated skill library's plugin decisions (mattpocock/skills ADR 0002, install notes, MIT); see `sources.md`. The vendor's behaviour claims are not verified here; the mechanisms below are read from their scripts and tests. Install paths and limits per host: `validation-packaging-and-host-paths.md`.

## Part 1: no drift across hosts

**One canonical body, thin adapters.** Every host file is either generated from the canonical text or a verified copy of it. Adapters only map the host's frontmatter, paths and command format.

| Mechanism | Rule | Why |
|---|---|---|
| **Rule-copy check** | A script reads the canonical rule file and every host copy (each with its host frontmatter stripped), normalises line endings and whitespace, and fails naming the copy that drifted | Copies silently diverge otherwise |
| **Canary phrases** | Where a copy cannot be byte-compared (a longer runtime skill versus a compact rule file), pin about ten load-bearing phrases that must appear verbatim in both; a reword trips the check, which is the reminder to propagate it | Cheaper than full equality; upgrade to generated copies if it ever misses a real drift. Pin each carve-out phrase (security, data loss, accessibility) so a reword cannot drop one |
| **Generated copies plus a stale-copy test** | Generate the host package from the canonical skills (body verbatim, frontmatter rewritten, a host-specific short `description`, for example one line under 160 characters with no quotes for ClawHub-style hosts); a test renders every copy and fails when the committed file differs | The test, not discipline, keeps copies current. Two assertions: file equals the generator's output, and the body is the canonical body verbatim |
| **Command parity test** | Every command registered in one host must have a counterpart file in each host's command format (a toml for one host, a markdown file for another); the test lists the registered names and checks each file exists | A command advertised in docs but missing a file shipped unnoticed |
| **Test the documented command, not a copy** | If a doc shows a shell one-liner shipped in several copies, the test extracts it from each copy and runs it on real samples | A pattern copied into a test only tests the copy (a grep that missed block comments went unseen in four copies) |
| **One version everywhere** | List every manifest that carries the version (plugin manifests per host, extension manifest, package file) in one check; require a pinned `X.Y.Z` in each, all equal, and on a tag build equal to the tag | Manifests can all stay stale together and "agree" (the failure that shipped in one release): mutual agreement alone is not enough, compare to the tag |
| **Pinned CI** | Actions pinned by commit SHA with the version in a comment (a test can assert the pattern); publish with OIDC trusted publishing and provenance, the publish job needing the test job; `id-token: write` only in the publish job | Executable dependencies are supply chain |
| **Ruleset changes need a benchmark** | A change to always-loaded text needs a paired three-arm run (no skill, current, changed; method in `skill-effect-measurement-harness.md` sections 2 and 4), including one existing task it could break | A new rule often fights an old one; isolation rules in `eval-isolation-checklist.md`, run mechanics in `skill-effect-measurement-harness.md` |

**Observed defect (read from the source, not the vendor's claim).** The quick-reference command copies (an OpenCode markdown command and a toml command) still describe the review command as an "over-engineering review", while the canonical skill was reworded to "quality review": copies without a check drift. Neither copy was covered by the rule-copy check, which only compares the compact rule files.

**Idempotent install, clean uninstall.**

- **Install merges:** re-running replaces your own stale entries instead of duplicating them, appends to each event's list, and keeps every foreign hook. Refuse to proceed on malformed host config (leave the file byte-for-byte unchanged, say so, exit non-zero or warn) rather than overwrite it.
- **Uninstall removes only what you wrote:** mode flags, config file, the statusline copy, your own hook entries, matched by a pattern that identifies your own script path. A combined command (another plugin's segment joined by `&&` or `;`) keeps the other plugin's segment. Delete a config file only if nothing but your entries lived there; never leave an empty husk, never remove a user's own keys. Cover each rule with a test that fixtures a temporary home: foreign hooks kept, malformed file untouched, run on a clean machine does not throw.
- Reject a checkout path with shell metacharacters when the installer substitutes it into a command string; do not rely on the host to escape it.

## Part 2: plugin and marketplace facts (read 2026-12-02; verify before relying)

Dated host behaviour from one library's decision record; hosts change per release.

| Fact | Detail |
|---|---|
| Claude Code plugin manifest | `skills` accepts an **array of explicit skill directories**, so a bucketed repo can ship only its promoted set; a second file makes the repo its own marketplace |
| Validate | Run `claude plugin validate . --strict` after any manifest edit |
| Official marketplace | A listing points at the repo's git URL and **pins a commit SHA**: a release reaches installed users when that pin moves, not when you tag. The listing reads the plugin manifest directly, so the repo's own marketplace file is only a fallback (an unreleased commit, a fork) |
| Updates are version-driven | Managed routes reinstall only when the manifest `version` changes. Keep it equal to the package file's version with a sync script that also has a `--check` mode (exit 1 when they differ) and run it in CI and in the release step; a marketplace file with no `version` field cannot drift |
| Codex | As of 2026-10-07 the manifest accepts a `skills` string array and falls back to the `.claude-plugin/` manifest when there is no Codex one (earlier: a single path string only, arrays rejected). It **drops symlinks** on install, so a symlink farm arrives empty: restructure or generate a flat copy instead |
| Gemini CLI | Does not read `.claude-plugin`; a skills install takes one `--path` (one bucket), so a library with two promoted buckets needs two installs; a Gemini extension would need a flat `skills/<name>/` layout |
| Do not auto-load hook files | Gemini auto-loads `hooks/hooks.json`; do not place another host's hook map at that path |
| Plugin and copy installers are exclusive | Installing both a managed plugin and a copy-installer leaves every skill twice: always say "pick one". Prefer the copy-installer over an agent's own repo installer when the latter also pulls non-promoted buckets |
| Managed-first wording | Call a route managed only if it updates without the user running a command; put any one-time opt-in beside its command; never promise "instant"; keep install text in one canonical block and propagate from it |

## Checklist for a multi-host release

- [ ] Canonical body changed first; generator run; stale-copy test green.
- [ ] Rule-copy check and canary phrases pass; command parity test passes.
- [ ] Version check: all manifests equal, and equal to the tag on a tag build; sync script `--check` clean.
- [ ] Install run twice (no duplicates), uninstall run on a fixture home and on a clean machine; malformed config left untouched.
- [ ] Manifest validated with the host's own validator; host facts re-checked if older than the host's last release.
