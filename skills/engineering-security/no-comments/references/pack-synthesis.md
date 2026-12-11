# Pack synthesis for `no-comments`

Pack additions on top of the pstack `no-comments` foundation; `SKILL.md` keeps the core rule. Sources: `NOTICE.md`.

## Constraint comments: lints that name the fix (Lauren Tan, SpaceXSI talk)

When a constraint is encoded as a lint, make its error message name the root-cause fix. Banning almost all comments removes the place where an agent writes an escape-hatch justification for a quick fix.

## Deliberate deferrals (dietrichgebert/ponytail, MIT)

A scoped deferral that cannot be encoded yet gets one line, `shortcut: <the limit it has>, <the trigger to upgrade>`, so a `shortcut:` grep lists every open deferral as a debt ledger.

To build the ledger (reports only, changes nothing): search comment markers while skipping ignored files, for example `git grep --no-index --exclude-standard -nE '(#|//|/[*]) ?(shortcut|ponytail):'`, or the marker word the user names. Write one row per hit, grouped by file: `<file>:<line>, <what was simplified>. ceiling: <limit>. upgrade: <trigger>.` Tag a marker that names no upgrade trigger `no-trigger`: those are the deferrals that silently become permanent. End with `<N> markers, <M> with no trigger.`; add `git blame` for an owner per row only when asked.
