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

Levels `lite`, `full` (default) and `ultra` set how hard to push back on scope (support session toggle `"stop ponytail"` / `"normal mode"` when sticky). At every level:
- **Pre-edit caller grep on bug fixes:** grep every caller of the function you touch before editing, and fix the root cause once in shared code.
- **Preserve error handling & tie-break for safety:** moved/merged code keeps its validation and error handling; on equal-size options, prefer edge-case correctness.
- **Minimum check:** write at least one small test or assert-based self-check for any new non-trivial logic (branch, loop, parser, money, security, new script/app), and end with a 1-2 line footer naming unchecked items and user-facing risks.
- **Never cut:** validation at trust boundaries, error handling that prevents data loss, security controls, or an explicit user requirement.
