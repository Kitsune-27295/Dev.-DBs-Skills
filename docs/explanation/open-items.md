# Open items

State on 2026-12-29, branch `feat/domain-packs`, [PR #98](https://github.com/Kitsune-27295/Dev.-DBs-Skills/pull/98)
(not merged). Delete each item when it is done, and this file when the list is empty.

## Release steps, in order

1. Run the examples that were not run (below).
2. Run the pack effect eval, which has tasks and graders but no result yet (`selftest` passed 5 of 5):
   `python evals/effect/run.py run --suite packs --arm none=<empty dir> --arm packs=<dir with the documents, backend
   and web3 pack skills> --models sonnet,haiku --reps 4 --out <file>`, then `report`. Record the result, gain or not.
3. Merge PR #98 once `gh pr checks 98` is green, delete the branch.
4. Set the v7.0.0 date in `CHANGELOG.md`, tag `v7.0.0`, run `node bin/cli.mjs sync`.

## Examples not fully run

The data and document examples ran (see the `Executed` notes in each skill's `references/sources.md`). The runs for
two other groups stopped halfway:

- languages and apps;
- web, backend and web3.

Some references of these groups were already corrected from the partial runs (Rails, Perl, Pi-hole, React testing,
DevTools CLI). Those corrections have no `Executed` note and no non-author review. Running the rest needs Docker.

## Known weak points

The list in [repository audit](repo-audit.md) is the owner of these: weak triggering of `scientific-databases`, and
crowded descriptions when every pack is installed.
