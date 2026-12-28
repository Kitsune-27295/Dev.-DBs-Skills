# Test a checker or prover wrapper

The bundled tool was vendored without its tests; rebuild these properties when changing it. Tests are task code and add no dependency to the repository.

## Against the real tool

- The wrapper's exit code and shortest path must equal the plain checker's on tricky specs.
- Randomly generated models are answered by both, must agree rule by rule, and reproduce from a seed.
- Re-verify every holds or breaks claim in a report by running that rule alone in the plain checker.
- The wrapper's rendering of tool output equals the tool's plain output, with volatile fields normalized; duration formats match across unit boundaries; output cut off where the checker died still reads the same.
- Adversarial unsound proofs (cyclic mutual, term sorry, `where` helpers, simp lemmas, cross-package gaps) are never reported clean.
- Live tests are skipped unless the toolchain is configured, and check parity with the golden files.

## Without the real tool

- A fake tool records real runs and replays them.
- Pin behavior by replaying recorded checker output against committed golden chart and report files, regenerated only by an explicit update switch from a real run.
- The golden proof corpus covers clean, sorry, custom axiom, native code, failing tactic, mutual, term mode, equation arms and folded branches, each with its expected exit code.
- An oracle harness resets the reference program's global state between cases so one input cannot change the next.

## Properties to assert

- Windows line endings in tool output produce identical results.
- Output is deterministic: shuffled dump order and ids give the same result.
- Killing the tool at any phase (even SIGKILL) leaves no child process, temp folder or output; the same for proof mode and its abort signal.
- Assert drawn states and arrows by name, not internal ids.
- A view that mutates the objects it receives cannot change charts, report or facts.
- Property tests with injected no-op wrappers and rolled-back branches leave tactic attribution unchanged.
- Edge reduction keeps doubt paths and cross-kind edges.
- Errors outside the target's span do not fail a clean theorem.
- The parsed graph keeps no large source strings.
- A 10,000-state graph draws in seconds, under an asserted time bound; a synthetic large model exercises budget and interruption.
- Core and passes import only the intermediate representation and use no IO or runtime globals.

## Rendering

- Hand-written chart fixtures with regions, legend and hostile text pin renderer compatibility.
- Fuzz hostile labels against the real parser and renderer, and minimize a failure to the labels that cause it.
- A test fails when the theme lacks a style for any class the charts use.
- Pin test-only renderer packages and keep them in a cache outside the repository, installed with authorization.
