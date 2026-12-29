# Vetting a program that drives a coding agent

Such a tool runs a coding agent and build scripts with the user's privileges. The user decides after seeing this.

## Before install

1. Choose a tagged release or commit, not a moving branch; verify checksums and signatures (a checksum from the same page proves only integrity).
2. Read what it executes, what other apps' config files it edits, what it downloads, where it sends data and how keys are stored. Keys never go on a command line or into a chat, and no tool parameter should carry one through the model.
3. For source builds use the lockfile (`cargo install --locked`, `npm ci`) and the ecosystem's audit tool.
4. Check which builder agents really receive its approval controls; some run with approvals off.
5. Get an explicit yes for the install, each registration, plugins, any spending limit and any flag that removes a consent prompt.

## Registering it in an agent app

- Preview with the tool's dry-run before applying; keep a backup of each config file.
- Compare the existing entry first: a setup command may overwrite hand-added arguments (a flag that lists all tools has been lost this way), and its own doctor command may advise the step that breaks it.
- Restart the app and count the tools it actually lists; never rely on a documented number.
- Large tool results may be truncated by the client: page them by their reference.
- Uninstall through the tool, then confirm the config files.

Facts about any particular product age fast: confirm each flag with `--help` on this machine (check current docs).
