# Sources

Rewritten by task; no text copied. First pass on Perl 5.42: the `$` versus `\z` anchor, Unicode `\d`, one-element `system`, and `return` inside native `try` and `Try::Tiny`. Moved-from state rests on general knowledge; check current docs.

| Source | Contributed | Licence |
|---|---|---|
| `upstream/ecc/skills/cpp-coding-standards/SKILL.md` | ownership, class, error, thread and template rules. Its Rule of Five sample leaves a stale size after move; noted as a pitfall | MIT |
| `upstream/ecc/skills/cpp-testing/SKILL.md` | CMake and GoogleTest layout, coverage, sanitizers, flake rules. Its single LLVM profile file was replaced | MIT |
| `upstream/ecc/skills/perl-patterns/SKILL.md` | version idioms, error handling, objects, tooling | MIT |
| `upstream/ecc/skills/perl-security/SKILL.md` | taint, files, processes, SQL, web. Its `^...$` validators and `alarm` regex timeout were corrected | MIT |
| `upstream/ecc/skills/perl-testing/SKILL.md` | `prove`, assertions, mocks, coverage | MIT |

## Executed 2026-12-29

Images `gcc:latest` (GCC 16.2.0, CMake 3.31.6, Clang 19.1.7) and `perl:latest` (5.44, Test2-Suite 1.302226), in disposable containers.

- Ran: the CMake and GoogleTest block on a small library; the `ctest` and `--gtest_filter` lines; address+undefined, `--coverage` with `lcov`/`genhtml`, LLVM profile and libFuzzer flags; `prove`, `perlcritic`, `Test2::V0`, `Test::MockModule`, JUnit formatter, `Devel::Cover`.
- Corrected: `hash`/`array`/`bag` without `etc()` or `end()` passes extras with a notice; `--state=failed` needs saved state first; `cover -test` needs a generated `Makefile`.
- Not run: MSVC lines, thread sanitizer, `carton`.
