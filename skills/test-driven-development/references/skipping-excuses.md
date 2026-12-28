# Excuses for skipping the failing test

Read when you are about to skip the red step. None of these answers licenses deleting code that already exists.

| Excuse | Answer |
|---|---|
| Too simple to test | Simple code breaks too, and its test is short. |
| I will test after | A test that passes on first run has not shown it can catch anything. |
| Tests after reach the same goal; keep the spirit, not the ritual | A later test records what the code does; an earlier one states what it should do, including cases you would forget after building. |
| Already tried it by hand | Nothing records what was covered and nothing reruns it after the next change. |
| Too much time already spent | Time spent is no reason to skip: write the test and prove it fails in a throwaway copy. |
| Being pragmatic; tests slow me down | Finding the defect later costs more than the test now. |
| I need to explore first | Explore in throwaway code, then start from a failing test. |
| I will keep my code as a reference | A test written while reading it inherits its assumptions; write it from the requirement. |
| Hard to test, so skip | Hard to test usually means hard to use: simplify the interface first. |
| The existing code has no tests | Add one for the part you change. |

The legitimate reasons to have no test are in step 1 of the skill, and they are stated in the report.
