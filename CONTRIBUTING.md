# Contributing

1. `npm ci`, then `npm run verify` before every push. Python 3.12 is also needed to run the checks bundled with
   `skill-creation-workflow` and the upstream mirror script, as CI does.
2. Branch from `main`; one logical change per pull request; stage by path.
3. Tests come with behaviour: a new check must have failed once for the reason it exists.
4. A change that reverses a [decision record](docs/adr/) adds a new record.
5. Skills: [Add or change a skill](docs/how-to/add-or-change-a-skill.md). Releases:
   [Release and sync](docs/how-to/release-and-sync.md).
6. Repository content is written in en-US.

Before reusing third-party material, confirm its licence and record it in [NOTICE.md](NOTICE.md).
