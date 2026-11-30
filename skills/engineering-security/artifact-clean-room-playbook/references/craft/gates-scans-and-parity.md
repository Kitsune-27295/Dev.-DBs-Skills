# Gates, Scans and Parity

Read when defining "done" for a rebuild or a change, and before anything leaves the machine. Sources: [sources.md](../sources.md) · Last verified 2026-11-30

The pass rule and the refine loop are in [parity-check-and-refine-loop.md](../parity-check-and-refine-loop.md); this file adds the gate set, scan patterns, the width and state matrix, and the other checks a rebuild kind needs. Helpers: `craft_parity_matrix.py`, `secret_path_scan.py`, `craft_licence_allowlist_check.py`.

## 1. The standard gate set

Run, in this order, and list in the report what ran and what did not: format check, lint with warnings as errors, type check, tests for the parts you changed, a build of the shipped entry point, policy scans (below), generated-doc check, secret and home-path scan, licence check. A single aggregate command is useful; it is not proof unless you read what it covered. Wasm or other secondary targets and slow suites are named as run or not run, never skipped silently.

## 2. Policy-as-scan

Turn architecture rules into scans that fail the build: layer order (a lower layer never imports a higher one), UI toolkits only in the UI layer, process spawning only in one platform module, no filesystem writes or process starts from rendering code, one lock type with a check against taking two locks in one statement. Scan syntax, not words; test code is exempt only inside real test modules (a `cfg` string that merely contains "test" proves nothing); unreadable files and symlinked source folders fail visibly rather than vanish; scans bounded and cycle-safe. Compiler checks still matter: a scan sees imports and names, not macro expansion.

## 3. Secret and home-path scan

`secret_path_scan.py` covers provider-shaped tokens, private-key blocks and home paths in both slash styles, and never prints a match. Add by hand what it does not do:

- Forbidden files in the change set: environment files, credential and token stores, private keys and keystores, local tool settings, log and plan folders. Check `git ls-files`, and ignore them in the repository's own ignore file, not a personal global one.
- Environment values of secret-named variables (key, token, secret, password, credential, auth) that are long enough and not paths. Name exceptions (a git author variable) instead of loosening the word; a name that merely contains a word is not a secret.
- A line-level allow marker for fixtures; fixtures use obviously fake values.
- Large files skipped by size are listed as skipped, never read as clean. Run the scan on history as well as the tree when a secret may have been committed; a leaked real key is rotated, not just removed.
- Run it as a pre-commit step with the project's toolchain, so a failing hook is not "fixed" by skipping it.

## 4. Width matrix and opened states (websites)

| Step | Rule |
|---|---|
| Widths | Three by default: a phone (390), a tablet (768) and a desktop (1280 or 1440, write which). Allow 320 to 3840 and cap at four. The phone width is the narrowest and below 768 |
| Pages | The start page plus a bounded set of linked pages (say how many existed, how many were taken) at each width |
| States | Open each menu, dialog or tab of the start page one at a time and measure at phone and desktop width |
| Measures | Text present, element presence and boxes, colours, fonts, spacing, per-width layout similarity |
| Verdict | Numbers per check; similarity is advisory |

Missing widths or states are `unknown` gaps, not passes. The script's `--require-widths` and `--require-states` make the gaps explicit; template: [parity-matrix.md](../../assets/craft/parity-matrix.md).

## 5. Other checks by rebuild kind

- **Accessibility floor** (optional, on the build's own capture): keyboard reachable, names and roles, contrast at 4.5:1 text and 3:1 controls, colour not the only signal. A floor, not an audit; say so.
- **Language**: decide whether translation was requested from the person's words and the original capture, never from the rebuild's own language declaration. A missing original-language measure stays unknown and keeps the content comparison.
- **Carry-over report** after a website build: forms, sign-ins, payments and bookings seen and not seen, and the pictures the owner must supply. Never say the site has none of what you did not see.
- **Programs**: build, tests, launch with a screenshot flag (about a hundred frames, non-blank, compared with supplied pictures), console programs compared by input cases (exit code and output), a scripted self-test for games (the build's own report, so label it), a mechanics check with provenance (presence is not use).
- **Claim check**: a ledger of rebuild obligations; each claim is checked against evidence, and a claim with none is a hypothesis; coverage is the share of obligations with evidence.

## 6. Capability parity (headless)

Keep a table of every user action and how it is reached without the GUI: tool (yes), partial (command line only; engine gap), pending (no; name the gap), screen-only (no; says why). Tests assert that listed tools and flags exist, that a pending row whose tool now exists fails, and that every state-changing method has a row or is marked plumbing. No "unknown" rows.

## 7. Generated and cross-cutting checks

Regenerate listings and schemas from the registry and fail on a diff (`--check`). Every user-visible name (including each tool title) must exist in every translation catalogue. One workspace version source. Licence check ([legal-and-safety.md](legal-and-safety.md)). A doc consistency check between status files and the plan.
