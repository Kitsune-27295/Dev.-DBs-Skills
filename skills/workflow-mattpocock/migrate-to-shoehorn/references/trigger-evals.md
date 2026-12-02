# Trigger evals: Migrate to Shoehorn (`migrate-to-shoehorn`)

## Should trigger

1. "Replace the `as Request` casts in our tests with shoehorn." Expected: `migrate-to-shoehorn`.
2. "My tests fake 20 properties to pass one field; I need partial test data that still type-checks." Expected: `migrate-to-shoehorn`.
3. "Convert `as unknown as Type` in the spec files to fromAny." Expected: `migrate-to-shoehorn`.

## Near-miss (should not trigger)

1. "Write the failing test first and pick the seam to test at." Expected neighbour: `tdd`.
2. "Model this domain type so invalid states cannot be represented in production code." Expected neighbour: `defensive-domain-modeling`.
3. "Our test suite is slow and flaky." Expected neighbour: `ci-test-reliability`.
