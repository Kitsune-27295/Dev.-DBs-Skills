# Pack synthesis for `correct`

Pack additions on top of the pstack `correct` foundation; `SKILL.md` keeps the core rule. Sources: `NOTICE.md`.

## Level 1 additions: enforceable architecture (Lauren Tan, SpaceXSI talk)

- Separate incompatible contexts by directory (for example `main/` vs `renderer/`, or layers `L0 -> L1 -> L2 -> L3`) and enforce the direction with dependency-graph rules (the "Dune" idea), so the wrong import fails.
- Ban nuanced footguns in product code with lints (raw `useEffect`, implicit `os.environ`, ad hoc timers); keep the garden clean so agents do not copy deprecated patterns.

## Level 2 additions: guardrails outside the type system

- A pre-commit hook is a valid place for the check when CI is too late: run the formatter on staged files, the typecheck and the tests with the detected package manager, and verify with a real commit (mattpocock/skills setup-pre-commit, MIT).
- Block destructive git operations for agents with a pre-tool hook or a permission rule, not prose: `git push` (including force), `--no-verify`, `git reset --hard`, `git clean -f`, `git branch -D`, `git checkout .` and `git restore .`. Test the hook with a sample command that must be blocked (mattpocock/skills git-guardrails-claude-code, MIT).

## Level 3 addition: foundations before automation

Never put an automated outer loop (a "software factory") over code that still produces slop: harden the deterministic gates and the verification first (`principle-foundational-thinking`).

## CI reliability

For CI test isolation, atomic port and temp-dir allocation, and regression ledgers, read [ci-reliability-and-isolation.md](ci-reliability-and-isolation.md).

## Additional Guides
- [`ci-reliability-and-isolation.md`](ci-reliability-and-isolation.md)
