# Dev.-DBs-Skills: agent rules

- Check before every push: `python check_skills.py skills`, `python check_skills.py --redundancy skills`, `node --test test/*.test.mjs` (the same as the CI job `verify`, plus the lint line below).
- Regenerate `MANIFEST.sha256` and the README table only with `python check_skills.py --write-manifest` and `--write-readme`; never hand-edit them. The manifest hashes LF bytes, so a Windows CRLF checkout gives the same result as CI (test: `test/manifest-eol.test.mjs`).
- Never merge a PR while `gh pr checks <n>` shows a failed or pending check: run `gh pr checks <n> --watch` first and merge only when all pass. A red `main` blocks every other change.
- Commit by path (`git add -- <paths>`), never `git add -A`; never push to `main` directly; one logical change per PR.
- New or changed skill: description at most 1000 characters, `SKILL.md` at most 500 lines, and pass `python skills/cloud-native-ai/skill-creation-workflow/scripts/check_skill_lint.py --strict skills` (a CI step): no cross-skill relative links (name the skill in backticks), a contents list in references over 100 lines, a "fresh context" line in skills that spawn subagents.
