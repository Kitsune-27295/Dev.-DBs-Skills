# Setup and boot

Read before the first capture of the original. The skill needs no install: no package, no server, no account. It needs folders, a way to hash files, and (optionally) one Python script. Nothing here installs software; every step is a command you run yourself.

## Contents
- 1. What to prepare
- 2. Folder layout
- 3. Goldens outside the source tree
- 4. Record the original's identity
- 5. Websites and other moving targets
- 6. Noise: find it before you compare
- 7. Windows 11 and WSL notes
- 8. Verify the script, and plan B without Python
- 9. Failure messages and fixes

## 1. What to prepare

| Item | Why | How to check |
|---|---|---|
| A work folder with the layout in section 2 | Keeps baseline, spec, builder tree, oracle and ledger apart | `ls` or `dir` shows the seven folders |
| A way to hash files | Baseline and seals are SHA-256 based | `python scripts/seal_oracle.py --selftest` (Python 3.8 or newer, standard library only; confirmed with 3.12.10 on Windows 11, 3.8 not run here), or `sha256sum` on Linux, WSL and Git Bash, or `Get-FileHash -Algorithm SHA256` in PowerShell, or `certutil -hashfile <file> SHA256` in cmd |
| A version-control repository for the **builder's** folder only | The builder's history shows what was written when | `git status` inside `rebuild/` |
| The original, runnable or capturable | The baseline needs real outputs | You can run it once and see output |
| The licence decision (step 0 of the skill) | Decides whether observers and builders must be separated | Ledger header filled in |

Python launcher: on Windows use `py -3 scripts/seal_oracle.py ...` or `python`; in WSL and Linux use `python3`. If none exists, use plan B in section 8. Never install Python or tools on someone's machine from inside this skill without asking.

## 2. Folder layout

```
work/
  original/        observer side only: a read-only copy, or a note on where the original lives
  baseline/        goldens captured from the original, one folder per run id
    <run-id>/
      identity.json     the original's version, hash, environment (section 4)
      inputs/
      outputs/          the original's real outputs
      dev/  heldout/    the split: the builder may see dev, never heldout until acceptance
      SHA256SUMS
  spec/            the handoff from observer to builder (text, tables, measured values)
  rebuild/         the builder's tree, under version control
  oracle/          comparison scripts, seals (SEAL-*.json), mutation log
  ledger/          obligations.md, divergences.md, evidence-log.md
  reports/
```

Keep `original/` and `baseline/` outside `rebuild/`. In a clean-room run the builder's session gets no path to `original/` and none to `baseline/<run>/heldout/`; give the builder `spec/` and `baseline/<run>/dev/` only. Enforce it with a permission rule or hook on the builder's session, then test that a read of `original/` is refused (see `licence-triage-and-modes.md`).

## 3. Goldens outside the source tree

Store goldens in the work folder's `baseline/`, or in a separate location you point to with an environment variable (for example `GOLDEN_ROOT`), never inside `rebuild/`. Reasons: formatters, checkouts and clean commands rewrite or delete files in the source tree; a builder can edit a golden it can reach; goldens may be licensed or sensitive and must not land in the builder's repository by accident.

- Make the captured outputs read-only after hashing: `chmod -R a-w baseline/<run-id>` on Linux and macOS; `attrib +R baseline\<run-id>\* /S` on Windows. This slows accidents; it does not stop a determined writer, which is why the seal exists.
- If goldens are ever versioned, mark them binary in `.gitattributes` (`baseline/** -text`) so line-ending conversion cannot change a hash.
- Write `SHA256SUMS` right after capture: `cd baseline/<run-id> && find outputs -type f | sort | xargs -d '\n' sha256sum > SHA256SUMS` (Linux, WSL, Git Bash; `sha256sum` takes files, not folders), or let `seal_oracle.py seal` write the seal.

## 4. Record the original's identity

Create `baseline/<run-id>/identity.json` before the first run. Fields (all of them, or "not available" with a reason):

```
{
  "product": "name as shown to the user",
  "version_string": "output of the original's own --version or About box",
  "version_source": "the command or screen it came from",
  "artifact_sha256": "hash of the installer, binary, archive or capture file used",
  "retrieved_utc": "2026-12-19T10:00:00Z",
  "retrieved_from": "URL or path of the artifact",
  "licence": "name and where it was read",
  "os": "operating system and version",
  "locale_timezone": "locale and timezone the run used",
  "environment_variables": "only those that affect behaviour",
  "command_lines": ["exact commands, one per capture"],
  "seeds": ["any random seed or fixed clock used"],
  "run_twice_differences": "what differed between two runs (section 6)"
}
```

Hash with one of the commands in section 1: `sha256sum <file>`, `Get-FileHash -Algorithm SHA256 <file>`, `certutil -hashfile <file> SHA256`. If the original cannot be hashed (a web service), record the capture date and a hash of the capture instead and say so.

Without this record a later difference cannot be told apart from "the original changed".

## 5. Websites and other moving targets

The live original can change between your captures. Treat the **capture** as the baseline: saved responses or archives, screenshots at fixed viewport widths, the visible text, with the time, the user agent and the viewport recorded. A re-capture is a new baseline version (new run id), never an overwrite. Only capture what a visitor can see; scripts, source maps and network internals are Deep material (see `licence-triage-and-modes.md`).

## 6. Noise: find it before you compare

Run the original at least twice with the same inputs and diff the outputs. Everything that differs (timestamps, process ids, random ids, animations, ads, clocks, ordering of unordered data) is **noise**. List each item with the surface it belongs to, then either fix it (fixed seed, fixed clock, a mask) or move the surface to the thresholded class. A comparison that silently ignores noise it never listed is a hidden tolerance.

## 7. Windows 11 and WSL notes

- Pick one side. A rebuild that runs in Windows and a baseline captured in WSL (or the reverse) differ in line endings, path separators, case sensitivity and locale. If you must mix, record both environments in `identity.json`.
- In WSL, keep the work folder inside the Linux file system (for example under the home folder). Files under `/mnt/c` are slow to hash and do not keep Linux permission bits, so read-only protection and file modes mean nothing there.
- Windows paths with spaces need quotes. Write paths in notes with forward slashes; `seal_oracle.py` stores POSIX-style relative paths so a seal made on Windows verifies on Linux, provided the bytes are identical.
- Text files can gain CRLF on a Windows checkout. If a golden is text, compare it as bytes and decide once whether the contract says LF or CRLF.
- NTFS is case-insensitive by default; two files that differ only by case collide. Avoid such names in goldens.
- PowerShell and `npm`: if a script runner is blocked, use the `.cmd` variant (`npm.cmd`) rather than changing the execution policy for the machine.

## 8. Verify the script, and plan B without Python

Verify: `python scripts/seal_oracle.py --selftest` must print `selftest: 11/11 passed` and exit 0. Run it again after copying the skill to a new machine. The script reads the files you name, writes one seal file, and does nothing else.

Plan B (no Python), same discipline by hand:

1. After capturing the held-out expectations, write their hashes: `find heldout -type f | sort | xargs -d '\n' sha256sum > SHA256SUMS-heldout` (Linux, WSL, Git Bash) or in PowerShell `Get-ChildItem -Recurse -File heldout | Get-FileHash -Algorithm SHA256 | Select-Object Hash,Path`.
2. Put the hash list somewhere the builder cannot write, and copy its own hash (`sha256sum SHA256SUMS-heldout`) into the ledger.
3. After the comparison, re-run the same command and compare the lists: `sha256sum -c SHA256SUMS-heldout` prints OK or FAILED per file. Also list files and compare the count, so an added or removed file is caught.
4. A mismatch is a failure, not a re-seal. Make a new seal for a deliberate change and say why.

## 9. Failure messages and fixes

| Message from `seal_oracle.py` | Meaning | Fix |
|---|---|---|
| `error: ... already exists. A seal is written once` | The seal file name is taken | Pick a new name (for example `SEAL-heldout-v2.json`) and record why in the ledger |
| `error: nothing to seal` | The paths hold no files | Capture the expectations first; sealing nothing would make every check pass |
| `error: path ... is outside --root` | A path escapes the root | Seal files under the work folder, or change `--root` |
| `CHANGED <path>` | The file's hash differs from the seal | Find out who or what wrote it. Do not re-seal to get green |
| `MISSING <path>` / `EXTRA <path>` | A sealed file is gone, or a new file appeared under a sealed folder | Restore it, or treat the extra file as unsealed input and decide |
| `SEAL EDITED` | The seal's own entries no longer match its digest | Do not trust this seal. Compare with the digest you copied into the ledger |
| `error: seal file ... is not readable JSON` | A damaged or wrong file | Use the original seal, or fall back to plan B and record the loss |
