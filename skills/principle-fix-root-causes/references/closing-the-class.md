# Closing classes of mistakes across a repository

For a repository-wide pass: find the mistakes agents keep repeating and make them impossible. Run it again after each user correction.

Design for a contributor who sees only the files it opened, copies the nearest example and takes the shortest path that works: a change that looks right from one file must be right for the whole repository.

## Find the classes

Mine recent commits, reverts, review comments, instruction files and comments that explain workarounds. Group the mistakes into classes.

## Enforce

Take the highest level of step 6 that works. At the design level, hide internals so that the wrong import fails, replace hand-synced lists with one source, and delete old ways an agent would copy.

- Fix the most frequent classes first, one logical change each; commit where the project's rules allow it.
- Prove each new check fails on a real past mistake.
- The same check command runs locally and in CI.
- An exception sits on the offending line with a reason, an expiry date and a human's approval.

## Report

For each class: the evidence, the enforcement level chosen, and why a higher one did not work.
