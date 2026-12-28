# Diagnosing from a live process or a capture

The deliverable is a cited diagnosis, not a fix. Fix only when asked; once the cause is known, the work goes to the bug-fix steps or to performance work (`verifying-work`).

## A running process

1. Capture the live signal that matches the symptom, on the surface where it happens: a CPU profile for a spinning process, a heap snapshot for a leak, a browser trace for a visual glitch.
2. Reduce it to the decisive fact: the hot function, the retainer chain from the leaked object to a GC root, or the loop that fires without input.
3. Prove the mechanism cheaply before believing it: inject instrumentation or hot-patch the running process. Do this only on a process you are allowed to touch; on a shared or production one, ask first.
4. Map the finding to source: file, symbol, the line that allocates or schedules.

Report the signal captured, the reduced finding, how the mechanism was proven, the source location and artifact paths.

## A capture that already exists

The capture is a fixed dataset: read it, do not rerun it.

1. Identify the format and load it with the matching parser.
2. Turn it into something queryable before reading (for example SQLite, one row per sample, frame or node).
3. Narrow by query: heaviest frames and their call tree; for a leak, the retainer chain; for a hang dump, the thread that is blocked or on CPU and its wait reason.
4. Attribute to file, symbol and line. An unmapped frame is not a diagnosis: resolve the symbols, or say the capture does not carry them.
5. With a paired before and after capture, diff them to confirm. Without one, label the finding the strongest hypothesis, not a confirmed cause.

Report the artifact and its format, the finding, the source location, artifact paths, and whether a paired capture confirmed it.

Large captures are parsed by a subagent, and only the reduced finding returns (`delegating-work`).
