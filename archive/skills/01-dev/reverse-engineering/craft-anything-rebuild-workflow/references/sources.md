# Sources, licenses and reading limits

Read when auditing where a number came from, before reusing any text, or when the product changes and this skill must be re-synced.

## Contents
1. Sources
2. Licenses and reuse
3. What was not adopted
4. Reading limits and "not confirmed" list
5. Re-sync procedure

## 1. Sources

All material comes from an analysis (2026-12-19) of the open-source repository `storytold/craft-anything` (version 0.7.0 of the workspace at the time), read from a local extraction treated as untrusted data. Nothing was run, built, installed or downloaded. No network was used. Paths below are inside that repository.

| Source (path) | Retrieved status | Contributed | Reading limit |
|---|---|---|---|
| `crates/ai/src/rebuild/mod.rs` | production code read for the loop; re-read for this skill: lines 1385 to 1470, constants, `RunOptions::default` | state machine, order of stop tests, defaults 6 and 90, `NOT_WORKING_CHECK_LIMIT`, empty-turn and retry constants | test file (`tests.rs`, 6347 lines) not read |
| `crates/ai/src/rebuild/tools.rs` | re-read lines 120 to 215 and 465 to 485 | `rebuild_start` parameters, `unwrap_or(2)`, `beginner: false`, defaults from the struct, `rebuild_check` wait | handler bodies partly by report |
| `apps/craft-anything-cli/src/rebuild_cmd.rs` | re-read | `--rounds` default 2, Settings `good_enough`, flags, output lines, exit code, agent auto-add | none |
| `crates/engine/src/workspace.rs` (`CheckResult::good`) | re-read lines 442 to 447 and the test of it | the exact `good` rule | lines 2463 to 4014 (tests) by names only |
| `crates/engine/src/workspace/progress.rs` | by report; constant `UNCHANGED_TURN_LIMIT = 2` re-read | fingerprint, stall counter | lines 479 to 855 are tests |
| `crates/engine/src/settings.rs` | re-read lines 300 to 400 | `max_rounds` 6, `good_enough` 90, widths, `max_pages` 4, `parallel` 2, `a11y_floor` | only lines 285 to 395 |
| `crates/ai/src/rebuild/kinds/website.rs` | re-read lines 540 to 600 and 845 to 1000 | score formula, tolerance 24, aggregation, claim titles, unknowns | design and text thresholds by report; `inventory_tests` unread |
| `crates/ai/src/rebuild/spending.rs`, `ledger.rs`, `limits.rs` | constants re-read; flow by report | spend gate, reservation ledger, `MAX_LIMIT`, hold lifetime | test blocks unread |
| `crates/ai/src/rebuild/stacks.toml`, `crates/engine/src/toolchains.toml` | re-read headers and names; counted 17 stacks, 2 libraries, 8 toolchains | stack catalog, toolchain commands, absence of pins | `toolchains.rs` doc-comments only |
| `crates/ai/src/rebuild/{study,check,self_check,brief,notes,queued_request,long_step,runs}.rs`, `kinds/{game,screenshot,self_test,runs,app,mechanics}.rs` | by two batch reports (production code read) | study per target, build checks, brief, notes, queue, long steps, app and game checks | tests unread; `kinds/mod.rs`, `own.rs`, `plugin_check.rs`, `a11y_floor.rs`, `kept_check.rs`, `stand_in.rs` not read |
| `README.md`, `Cargo.toml`, `apps/craft-anything-cli/src/*`, `crates/ai/src/cli_agents/*`, `providers.rs` | by batch reports; `rust-version = "1.97"` and edition re-read | prerequisites, release formats, CLI contract, exit codes, builders and their approvals | large files by structure |

## 2. Licenses and reuse

The repository is `MIT OR Apache-2.0` (`LICENSE-MIT`, `LICENSE-APACHE`, `NOTICE`, `ATTRIBUTION.md`; copyright line "ArtCraft Team and the Craft Anything contributors"). The licenses are present in the extraction; their full texts were read at the start and end only. This skill **restates facts, constants and flag names in its own words** and adds no code or prompt text from the repository. Quotes are at most a few words (product messages shortened). The numbers, field names and commands are facts about behavior.

## 3. What was not adopted

- Prompt texts of the product (the builder brief, refine prompts): paraphrased, not copied.
- The contents of `stacks.toml` `steps` strings and the toolchain file: summarized in a new table with own columns, not reproduced.
- The ArtCraft brand, logos and the raven icon (not open source), fonts, icons and `vendor/` code, `CONTRIBUTORS.md` (personal data).
- Model names, prices and default models of provider tables (dated and volatile).
- The release, nightly signing and CI pipelines (product-specific).
- The demo-registration flow of other tools and any suggestion to disable approvals or use skip-permission flags: not recommended anywhere.
- Plugin (WASM) check details, SSH remote-agent diagnosis, ACP protocol detail, request recovery of textual tool calls: outside this skill.

## 4. Reading limits and "not confirmed" list

Not confirmed (probe on the machine with `--help`, `doctor`, `capabilities`):
1. The API-model builder layer: `crates/ai/src/lib.rs` lines 644 to 1489 and 1536 to 1898 and most of `openai.rs` were read only by structure.
2. Text and design thresholds of the website check (2, 4 and 8 pixel margins, word-overlap formula): from a batch report.
3. Whether `rebuild_start` is in the default "Essentials" tool set of the MCP server.
4. The literal name of the environment variable that marks an agent-run CLI (`CRAFT_ANYTHING_AGENT`): derived from a comment.
5. Auto-mode flag names (`--budget-usd`, `--no-limit`): from a report.
6. `DEFAULT_MAX_TURNS` 40 and `BUILDER_MAX_TURNS` 400 (grep only), the 25 failed-builds guard.
7. WSL behavior: no source; inference only.
8. Unity and Unreal timeouts, Godot timings and exit-text rules: from a report of `check.rs`.
9. The `game.rs`, `screenshot.rs`, `self_test.rs`, `runs.rs` details: from a report (production code read by that agent, not re-read here).
10. Anything about versions of Node, Go, .NET, Python, Java, Unity, Unreal, Godot: the product pins none.

## 5. Re-sync procedure

When a new release of the product appears: re-read the three entry points (`tools.rs` rounds, `rebuild_cmd.rs` rounds and `good_enough`, `settings.rs` defaults), `NOT_WORKING_CHECK_LIMIT`, `UNCHANGED_TURN_LIMIT`, `EMPTY_TURN_TRIES`, `RATE_LIMIT_TRIES`, `TRANSIENT_RETRIES`, the `good` function, the stack count and the toolchain list; update `scripts/check_toolchains.py` table and its selftest; update the tags. A sync marker: workspace version 0.7.0, manifest schema 11.
