# Trigger evals: Scaffold Exercises (`scaffold-exercises`)

## Should trigger

1. "Scaffold the exercises for section 05 of the course from this plan." Expected: `scaffold-exercises`.
2. "Create exercise stubs with explainer, problem and solution folders that pass the linter." Expected: `scaffold-exercises`.
3. "Renumber exercise 01.03 to 01.04 and keep git history." Expected: `scaffold-exercises`.

## Near-miss (should not trigger)

1. "Work out what the course should teach and in what order." Expected neighbour: `grilling`.
2. "Set up the folders of a monorepo with shared packages." Expected neighbour: `repository-root-monorepo-architecture`.
3. "Write the lesson content for the exercises." Expected neighbour: `teach`.
