# Modern Perl

Version notes are for Perl 5.36 to 5.42; check current docs.

## Contents
- Language by version
- Errors
- Objects and data
- Layout and tools

## Language by version

| Feature | Status |
|---|---|
| `use v5.36` | strict, warnings, `say`, signatures (arity is checked), infix `isa` |
| native `try`/`catch` | experimental from 5.34, stable with `use v5.40`; `return` inside leaves the enclosing sub |
| `for my ($k, $v) (%h)` | experimental in 5.36, stable later (`use v5.40`) |
| `class`/`field`/`method` | experimental from 5.38; needs `use feature 'class'` |
| postfix deref `$r->@*`, `$r->%*` | stable since 5.24 |

## Errors

- With `Try::Tiny`, `return` inside the block returns only from the block, unlike native `try`; end the statement with a semicolon. This is the usual bug when migrating between them.
- With plain `eval`, test its result, not `$@` alone: `my $ok = eval { ...; 1 }; die $@ unless $ok;`.
- Catching and returning `undef` hides the difference between "not found" and "database down".

## Objects and data

- `Moo` with `Types::Standard` and `is => 'ro'`, `required => 1`; `Moose` only when its meta-protocol is needed. Keep the project's choice.
- `Foo->new`, never indirect `new Foo`.
- Named captures with `/x` for any pattern with more than two groups; `qr//` for reuse.
- Scalar context gives a count: use `scalar @items` to make it visible.
- Load modules by name with `Module::Runtime`, never `eval "require $x"`.

## Layout and tools

`lib/`, `bin/`, `t/`, `cpanfile`. Format with `perltidy`, lint with `perlcritic`. `carton install` then `carton exec -- ...` uses locked dependencies (downloads code: ask first). `Path::Tiny` gives `slurp_utf8`/`spew_utf8`; `use autodie` makes failed `open` and `close` die. Export with `use Exporter 'import';` and `@EXPORT_OK`, not `@EXPORT`.
