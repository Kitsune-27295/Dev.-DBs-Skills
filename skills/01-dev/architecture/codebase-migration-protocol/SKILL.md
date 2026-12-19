---
name: codebase-migration-protocol
description: "Language-agnostic protocol for migrating a legacy codebase across languages, runtimes, or frameworks (C/C++/Fortran/Python/Java/JS to Rust, Go, TypeScript, Python v2, etc.): Stage 0 external-code safety gate and deterministic golden baseline capture, Stage 1 seam mapping and latent-bug inventory, Stage 2 dependency-ordered incremental porting with bounded test/lint self-healing (max 5 iterations per milestone), and Stage 3 automated A/B differential output parity across deterministic seeds before performance tuning. Not for Rust idioms alone (`rust-best-practices`), architecture exploration (`architect`), or benchmarking alone (`benchmark-checklist`). Use when porting a whole codebase or subsystem from one language or runtime to another while preserving exact behavioral parity."
---

# Codebase Migration Protocol

One idea: **lock a deterministic golden baseline first, port bottom-up in bounded verifiable stages, prove A/B output parity on real inputs, and optimize only after parity holds.**

> **Scope boundaries:** architectural seam shaping: `architect`. Impact checks: `blast-radius`. Performance claim vetting: `benchmark-checklist`. Target-language rules: `rust-best-practices`, `typescript-best-practices`.

## Stage 0 — Safety Gate & Legacy Baseline

1. **External code confirmation:** before compiling or running an external or unfamiliar legacy repository, present the exact build command, baseline run command, and working directory to the user for confirmation unless already authorized.
2. **Capture deterministic baseline:** compile or run the legacy system in its release/production mode across a fixed set of deterministic seeds/inputs (`N >= 5` representative fixtures) and save canonical golden outputs, wall-clock duration, and peak memory (RSS).
3. **Record inventory metrics:** file count, LOC, unsafe/dynamic hotspots, and known unsupported environment assumptions.

Done when golden outputs and baseline measurements are saved on disk cleanly outside the target source tree.

## Stage 1 — Audit, Seam Map & Blueprint

1. **Order dependencies as a DAG:** port leaf data structures, types, and pure math/parsing primitives (`L0`) before domain logic (`L1`), adapters/I/O (`L2`), and CLI/entrypoints (`L3`).
2. **Log latent legacy defects:** separate intentional parity requirements (including exact tolerances like `epsilon` for floats) from bugs in the legacy code; never silently change legacy edge behavior without recording why in the blueprint.
3. **Lock definition of done:** define target safety gates (e.g., strict types, `#![forbid(unsafe_code)]`, linter zero-warnings), unit/property-test targets, and A/B parity criteria.

Done when a written migration blueprint maps every legacy module to a target module in dependency order.

## Stage 2 — Phased Port & Bounded Self-Healing

For each module/layer in the DAG:

1. **Implement target types first** so illegal states cannot compile; split modules along crisp responsibilities (`<= 400` LOC target where idiomatic).
2. **Run the verification crucible:** unit tests, doc tests, property-based boundary tests (`proptest` / `hypothesis` / `fast-check`), and strict linter/typecheck.
3. **Bound retry loops (max 5 iterations per milestone):** if tests or lints fail, diagnose root cause, fix, and rerun. If a failure persists past 5 iterations, stop, record the exact failing seed/trace and hypothesis, and reassess architecture (`principle-attack-the-premise`) instead of thrashing.

Done when all unit, property, and strict lint/type checks pass for the ported slice.

## Stage 3 — A/B Differential Parity & Tuning

1. **Automated A/B differential check:** execute legacy baseline and new implementation over identical seeds/fixtures and compare structured outputs (exact equality or explicit numeric `epsilon`). Before trusting the comparer, prove it can fail (see `references/oracle-verification.md`, read when a parity check is about to be called passed).
2. **Bisect divergence:** when an output differs, find the **first diverging step or seed** rather than comparing end-of-run totals.
3. **Optimize after parity (`benchmark-checklist`):** profile hotspots and apply target-runtime optimizations (e.g., Struct-of-Arrays, zero-copy parsing, PGO/LTO) only *after* parity passes, then re-verify A/B parity on the tuned build!
4. **Before-vs-after census:** report legacy vs target LOC, test coverage, linter warnings, safety posture, runtime speed, and memory side by side with exact commands run.

Done when A/B parity passes on both unoptimized and tuned builds with zero unverified claims.

## Quick Decision Checklist

- [ ] Legacy run commands confirmed (for external repos) and deterministic golden outputs captured?
- [ ] Port ordered bottom-up (`L0 -> L3`) with latent legacy bugs logged explicitly?
- [ ] Self-healing retries bounded (<= 5 per failure class) with strict types/lints green?
- [ ] A/B differential parity verified *before* and *after* optimization (`benchmark-checklist`)?

## Deep references

- [references/sources.md](references/sources.md): origin notes and Rust-specific vs agnostic split. Read when auditing provenance or reading limits.
- [references/oracle-verification.md](references/oracle-verification.md): sealing expected outputs before the port runs, zero tolerance for exact outputs, proving the comparer can fail, vacuous passes, stale proof, reporting the verdict. The obligation ledger and statuses live in `clean-room-reimplementation`. Read when a Stage 3 parity check is about to be called passed, a comparison tool says "equal", or a "verified" claim needs proof that the check could have failed.
- [references/trigger-evals.md](references/trigger-evals.md): should-trigger and near-miss eval queries. Read when tuning this skill's description.
