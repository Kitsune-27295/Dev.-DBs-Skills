# Pack synthesis for `principle-laziness-protocol`

Pack additions on top of the pstack `principle-laziness-protocol` foundation; `SKILL.md` keeps the core rule. Sources: `NOTICE.md`.

## Reuse-first ladder (dietrichgebert/ponytail, MIT)

Take the first rung that fully solves the problem:

0. Skip unrequested features, flags or layers; a vague request gets the smallest core solution.
1. Reuse an existing helper or pattern of the codebase (search by job, read its contract first).
2. Use the standard library or a platform feature, unless the repo has a house helper.
3. Use an already-installed dependency; never add a dependency for a few lines.
4. Write one clear line a reader gets at a glance.
5. Write the minimum code that works: plain function, then plain data plus functions, then composition, then a stateful class; a pattern only after two real variants.

## Pushback levels and the never-cut list

Levels `lite`, `full` (default) and `ultra` set how hard to push back on scope. At every level, finish the whole change across callers, tests, exports and docs, and never cut validation at trust boundaries, error handling that prevents data loss, security controls, or an explicit user requirement.
