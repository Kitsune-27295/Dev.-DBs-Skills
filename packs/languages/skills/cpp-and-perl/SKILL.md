---
name: cpp-and-perl
description: Use when writing, reviewing, testing or hardening C++ or Perl code, such as a crash or memory error, a flaky GoogleTest or CTest run, a CGI script that takes user input, or a .t file run with prove. Covers RAII and ownership, concurrency, sanitizers, coverage, modern Perl, taint mode, DBI and Test2. Not for C firmware, Rust, or choosing a test-first process (`test-driven-development`).
---

# C++ and Perl

One idea: both languages let unsafe code run without complaint, so let tools (sanitizers, taint, warnings) and a test that really executed prove it.

> **Kind:** reference procedure, model-invoked. **Role:** author or reviewer of C++ or Perl code.

## 1. Read the project's baseline

C++: standard (`CMAKE_CXX_STANDARD`), compilers, build system, test framework, existing sanitizer and warning flags. Perl: `perl -v`, `cpanfile`, `use v5.x` lines, test library, `.perlcriticrc`. Do not use a feature the oldest supported compiler or interpreter lacks. Match local style.

Done when: language version and test command are stated from files.

## 2. C++: ownership, then concurrency

- Own resources with objects (RAII). Prefer no special members at all (Rule of Zero); if you write one of destructor, copy or move, decide all five.
- `unique_ptr` for one owner, `shared_ptr` only for real sharing, raw pointer or reference for non-owning use.
- Views (`string_view`, `span`, iterators, references) die with their owner.
- Lock with named RAII guards; `std::scoped_lock` for several mutexes; wait on a condition variable with a predicate. `volatile` is not synchronization.

Read [references/cpp.md](references/cpp.md) when reviewing classes, templates, errors or threads, and [references/cpp-testing.md](references/cpp-testing.md) when configuring CMake, CTest, sanitizers, coverage or fuzzing.

Done when: each resource has one named owner and each shared variable a named lock or atomic.

## 3. Perl: preamble, then input

- `use v5.36;` turns on strict, warnings, `say` and signatures. Declare `use utf8` and I/O encodings separately.
- Three-argument `open` with a lexical handle; no string `eval` or string `system`.
- Anchor validation with `\A` and `\z`: `$` also matches before a trailing newline.
- SQL values go in placeholders; identifiers come from an allowlist.

Read [references/perl.md](references/perl.md) for idioms and error handling, [references/perl-security.md](references/perl-security.md) when input reaches a file, process, query or page, and [references/perl-testing.md](references/perl-testing.md) when writing or running tests.

Done when: every external value is validated at the boundary it enters.

## 4. Prove it ran

```bash
cmake -S . -B build -DCMAKE_BUILD_TYPE=Debug && cmake --build build -j
ctest --test-dir build --output-on-failure --no-tests=error
perlcritic --severity 4 lib/
prove -lr t/
```

Run memory and thread sanitizers as separate builds. A filter that selects no test is not a pass.

Done when: you saw the number of tests executed, and tool findings are fixed or reported.

## Gotchas

- Installing modules or fetching dependencies downloads code; get the user's authorization first.
- A defaulted move on a class that also stores a size leaves the source claiming data it no longer has.
- `system(@cmd)` with a one-element list uses the shell.
- Fuzz, scan or load-test only code and systems the user is authorized to test.

## Quick Decision Checklist

- [ ] Ownership and lock stated; no naked `new` or `delete`
- [ ] Sanitizer build run for memory or thread changes
- [ ] Perl input anchored with `\A...\z`; SQL parameterized; list-form process calls
- [ ] Tests executed, count read
