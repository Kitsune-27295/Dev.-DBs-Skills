# Verify a property and leave a check the next agent can run

## Choose the target

- Target the promise whose break harms users and that tests rarely reach: the strongest such target in the repository, not the easiest to verify.
- The goal is a project-local verify skill that lets the next agent check a change against the property.
- The user must be able to trust the result and act on it without learning the verification language.

## Choose the tool by the question

- Pick the cheapest tool that answers the question (model checker, proof assistant, SMT-backed verifier, other).
- Events in a bad order: a model checker over a small design model, TLA+ by default, in any language.
- Behaviour of the code itself (memory safety, overflow, data-structure invariant): a verifier that runs on the code.
- No verifier for the language: say so and test the real code with generated inputs, not a hand model of the function.
- A property needed at every size may need a proof, not a bound.
- Prefer a tool the repository's developers can install and run, and say why it was chosen.

## What makes the check good

- Every part of the model or proof points to code; one indivisible model step is indivisible in the code; names come from the repository.
- Show each property failing on a broken variant of the code it guards (a removed check, a reordered step).
- When current code breaks the property, report the counterexample in code terms; change no product code unless asked.
- State bounds, assumptions and omissions; a pass covers the model or bound, not the system.
- State the property and the harm in one plain sentence each, and a counterexample as short steps in the code's words.
- One command, a pinned tool version, and a run short enough to repeat on every relevant change.
- Record which files and functions each check covers, and the commit at which the description was last confirmed.

## The generated verify skill

- Give it front matter that names the area and says when to use it; without front matter it never registers.
- It lets the next agent tell whether a change touches verified code, run the check, tell a real bug from a model error, and update it for intended changes.
- It holds the coverage record and the sync commit, which moves only after the description is confirmed at the new commit.
- Use the repository's real commands, paths and nouns, with no placeholders.
- For a TLA+ check, have it show each invariant violation as its shortest path in plain words, and on a pass chart the state transitions: it names `formal-verification` and copies none of its commands, options or paths.

## Prove it before handing off

1. Follow the generated skill as the next agent would, on a scratch change that breaks the property in the real code.
2. It must catch the break. Then drop the change and confirm the baseline result returns (pass, or only the reported findings).
3. If the break is missed or a step fails, fix the skill or the verification, not the scratch change.

## Hand off

- Say what was verified, the tool and why, the bounds, the findings in plain words, how to run it, and what is not covered.
- Suggest a second target only if a close one was found.
- For later drift, point to [maintain-verification.md](maintain-verification.md).
