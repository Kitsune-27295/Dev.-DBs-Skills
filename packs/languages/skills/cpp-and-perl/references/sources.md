# Sources

Rewritten by task; no text copied. Run on Perl 5.42: the `$` versus `\z` anchor, Unicode `\d`, one-element `system`, and `return` inside native `try` and `Try::Tiny`. Not run: all C++ and CMake (no compiler), `Test2`, `Test::MockModule`, `perlcritic`, `Devel::Cover` (not installed). Sanitizer flags, profile file naming, moved-from state and `Test2` strictness rest on general knowledge; check current docs.

| Source | Contributed | Licence |
|---|---|---|
| `upstream/ecc/skills/cpp-coding-standards/SKILL.md` | ownership, class, error, thread and template rules. Its Rule of Five sample leaves a stale size after move; noted as a pitfall | MIT |
| `upstream/ecc/skills/cpp-testing/SKILL.md` | CMake and GoogleTest layout, coverage, sanitizers, flake rules. Its single LLVM profile file was replaced | MIT |
| `upstream/ecc/skills/perl-patterns/SKILL.md` | version idioms, error handling, objects, tooling | MIT |
| `upstream/ecc/skills/perl-security/SKILL.md` | taint, files, processes, SQL, web. Its `^...$` validators and `alarm` regex timeout were corrected | MIT |
| `upstream/ecc/skills/perl-testing/SKILL.md` | `prove`, assertions, mocks, coverage | MIT |
