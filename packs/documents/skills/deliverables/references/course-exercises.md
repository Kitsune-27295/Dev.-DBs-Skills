# Course exercise scaffolds

Read when creating, stubbing or renumbering exercise folders for a course or workshop.

The project's own layout and linter win. With none, this layout works:

- sections `01-section-name/`, exercises `01.03-exercise-name/`, lowercase with hyphens;
- per exercise at least one of `problem/` (learner workspace with TODOs), `solution/` (reference implementation), `explainer/` (concept, no TODOs); stub as `explainer/` when the outline does not say;
- every variant folder has a non-empty `readme.md` (a title and a sentence is enough for a stub) with no broken links.

From an outline: extract sections, exercises and variants; create the folders (brace expansion such as `{problem,solution}` is a bash feature); write the stubs; run the course linter and fix until it passes.

Renumber or rename with `git mv`, fix links that pointed to the old path, and run the linter again. Commit only where the project's rules allow it.

Write each readme in one mode (step 2 of this skill): a problem readme is a task, an explainer is an explanation.
