# Perl security

## Contents
- Boundaries
- Files
- Processes
- SQL
- Web
- Regular expressions and dependencies

## Boundaries

- Taint mode (`-T`) for code that takes outside input. It blocks unsafe use until data passes through a capture. Set `$ENV{PATH}` to fixed directories and `delete @ENV{qw(IFS CDPATH ENV BASH_ENV)}`.
- Untaint with a narrow allowlist. `/(.*)/s` removes the protection.

```perl
die "bad username\n" unless $in =~ /\A([A-Za-z0-9_]{3,30})\z/;
my $user = $1;
```

- `^...$` accepts `"admin\n"`. `\d` and `\w` match Unicode characters; write `[0-9]` or add `/a` when ASCII is meant.
- Check the capture only after a successful match: a failed match leaves the earlier `$1`.

## Files

- `open my $fh, '<', $path or die ...` (three arguments). Two-argument `open` runs commands when the name starts or ends with `|`.
- Containment: resolve with `Cwd::realpath`, then require the base directory plus a separator as a prefix, using `\Q...\E`. Adjust the separator per platform and handle targets that do not exist yet.
- Create without overwrite with `sysopen(..., O_WRONLY|O_CREAT|O_EXCL, 0600)`; temporary files with `File::Temp`.

## Processes

- A string, or a list of one element, goes through the shell. Force no shell with `system { $cmd[0] } @cmd` for a single element, and check `$?`.
- Put `--` before user values so `-x` is not read as an option.
- On Windows list form still builds one command line; treat batch files and `cmd` as shells.
- To capture output, `IPC::Run3` with an array reference; no backticks with interpolation.

## SQL

- `prepare` with `?` and pass values to `execute`. Connect with `RaiseError => 1`.
- Placeholders cannot bind table, column or sort direction: map user input to a fixed set of strings.
- For `LIKE`, escape `%`, `_` and the escape character in user text and declare `ESCAPE`.

## Web

- Encode for the output context: `HTML::Entities::encode_entities` for HTML, `URI::Escape` for URL parts. JSON placed inside a `script` element also needs `<` escaped.
- In Mojolicious `<%= %>` escapes and `<%== %>` does not; Template Toolkit needs `| html`.
- Use the framework's CSRF protection; compare secrets in constant time; random bytes from `Crypt::URandom`.
- Cookies `Secure`, `HttpOnly`, `SameSite`; set CSP, `nosniff`, HSTS; validate redirect targets; no stack traces to clients; secrets from the environment, not source.

## Regular expressions and dependencies

- Avoid nested quantifiers over overlapping text; bound input length first; use possessive (`++`) or atomic `(?>...)` groups. Never compile a user's pattern without isolation: an `alarm` handler may be deferred, so use a child process you can kill.
- Pin versions in `cpanfile`, review new modules, and run `perlcritic --theme security --severity 3 lib/`.
