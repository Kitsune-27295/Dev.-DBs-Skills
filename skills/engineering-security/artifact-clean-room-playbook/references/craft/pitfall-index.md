# Pitfall Index: Hub and Test Pitfalls

Read when a test is flaky, passes only on one machine, or when you want the lesson of a past mistake. Sources: [sources.md](../sources.md) · Last verified 2026-11-30

The studied project keeps a long dated list of mistakes, each as "what happened, then the rule". This index covers every class in it, grouped, in new words with symptom, cause and fix. The git and PR section is in [git-chain-safety-pitfalls.md](git-chain-safety-pitfalls.md).

## Where each section is indexed

| Source section | File |
|---|---|
| Git and pull requests | [git-chain-safety-pitfalls.md](git-chain-safety-pitfalls.md) |
| Tests | this file |
| Caps, limits, parsers and readers | [pitfall-index-limits-and-parsers.md](pitfall-index-limits-and-parsers.md) |
| Building and running (processes, platforms, providers, toolchains) | [pitfall-index-building-and-runtime.md](pitfall-index-building-and-runtime.md) |
| Design: state, files, settings, secrets, errors | [pitfall-index-design-and-state.md](pitfall-index-design-and-state.md) |
| Design: naming, layers, routing, engines, screens | [pitfall-index-design-and-routing.md](pitfall-index-design-and-routing.md) |
| Agent tooling (protocols, edits, shell hazards) | [pitfall-index-agent-tooling.md](pitfall-index-agent-tooling.md) |

Search by symptom; add your own row for a new mistake.

## Test pitfalls

| Class and symptom | Cause | Fix |
|---|---|---|
| Platform-gated fixtures fail on one system (invalid-byte file names on Apple file systems; FreeBSD stubs; a Windows-only test no CI runs) | A "unix" gate is broader than the capability; the test platform is not in CI | Gate on the capability; grep tests of any list you change; run on the platform or say you could not |
| A viewport test keeps the old size | Zoom and resize in the same frame | Zoom first, then resize, then assert the real viewport |
| A click misses, or a UI test counts frames and fails in CI | The layout moved after a state change; work moved to a worker | Run a frame or two after a layout change; wait for the result, never a fixed frame count; settle scrolling first |
| Mock socket server closes or resets valid connections | Accepted sockets inherit non-blocking mode (Windows); TCP splits headers and the fixture read once | Set blocking mode, consume the whole header before replying, bound by size and deadline |
| A socket option fails only on macOS | Set after the peer already closed | Set options right after connecting |
| A "port refused" probe answered by another test; a stopped server's port taken as its identity | A released ephemeral port was reused | Probe port zero; never reserve then release; observe the registered server itself |
| One test failure in four runs: "interrupted system call" read as "no answer" | A signal reached the thread | Decide by the typed error kind; repeat a safe call within the same limit; make every stand-in accept the repeat |
| A stand-in answers requests in order and the wrong request gets the reply | Replies scripted by sequence | Script by request; unknown requests get the answer a real server would |
| A test downloads, installs or opens something on a contributor's machine | Widened tool behaviour reached an old test | Tests never touch network, installers or GUI, nor write outside temp; grep the tests of a widened tool |
| A demo app or test writes to the real config, keychain or session folder | A default constructor used the real stores | Build everything through injectable stores pointed at temp; refuse default constructors in tests by a scan |
| A test passes only where a program is installed (three times) | Lookup searched the real PATH; a mode ordering changed what ran first | Point the tool path at a stand-in; make the session find only configured engines; run new tests on a machine without the program |
| Tests pass without, fail with the developer's build-folder variable; an isolated PATH links tools at fixed paths | Lookup took any same-named program in a shared folder; `/bin` assumed | Prove a file is this project's, not just its name; run with the variable set; resolve tools on the host, absolute |
| Test finds the program by its build tool's folder layout; main breaks overnight | A toolchain release moved intermediate files | Do not depend on intermediate layout; compare toolchain lines first when CI breaks without a code change |
| A process-wide value or static leaks between tests (a banner moved another test's layout; a shared lock emptied) | Parallel tests share the process | Put process-wide settings in their own test program, or take a shared test lock |
| Fixtures leak into each other | Two cases share one temp folder and detection walks up | One fresh temp folder per case |
| A released lock still looks held; "Text file busy" after writing and running a script | Another thread's child inherited the handle until exec | Retry briefly through a retrying spawn or lock; no sleeps; run lock tests inside the whole suite |
| A heartbeat race hides a correct stop; child fixtures write in the working folder | Sampled before shutdown; fixtures run directly | Probe exit with a lock only a dead process releases; add a launch guard |
| A failing package hides the next package's tests | The runner stopped at first failure; the rerun was filtered | Use the run-all-failures option; rerun whole packages after a fix |
| A compile check passes on stale bytecode | A fast edit within the same timestamp second | Force a rebuild for build checks; give valid and broken fixtures the same timestamp |
| A refactor that must not change output changes prompts | Substring tests | Dump outputs for every combination before and after and compare bytes |
| A guard phrase fails on the wording it protects | The forbidden phrase matched the new allowed text | Use exact words; check each still appears where it should; break the code once to see it fail |
| A policy scan stopped at the first test marker and hid later production code | Marker ended the scan; unreadable files read as empty | Inspect the actual test item; keep checking siblings; report source failures |
