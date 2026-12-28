# Waiting on conditions instead of time

A fixed delay guesses how long something takes. It passes on a fast machine and fails under load.

Replace the delay with a wait for the thing the test needs: an event recorded, a state reached, a count met, a file present.

The waiting helper needs:

- a fresh read of the state on every poll, not a value cached before the loop;
- a short polling interval (around 10 ms) so it does not spin;
- a timeout whose error names what was awaited and what was seen;
- reuse of the test framework's own wait utility when it has one.

A fixed delay is right when timing itself is under test (debounce, throttle, a periodic tick). First wait for the triggering condition, then delay by a duration derived from the known interval, and say why in a comment.

If waiting on the condition still fails intermittently, the race is in the product code. Return to tracing.
