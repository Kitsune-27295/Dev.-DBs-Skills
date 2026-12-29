# A script for steps only a person can take

Read when finishing work depends on manual steps (creating accounts or keys in a dashboard, setting CI secrets, a one-off cutover) that you cannot or may not perform. Do yourself what you can.

## Scope it from the repository

Read the environment example files, the CI workflows (each `secrets.*` and `vars.*` reference is a value to produce), the readme and compose files. List the stages in dependency order and, per value: where the person gets it, where it is written, and whether it is secret. Confirm the list. Where you do not know the current dashboard or command, check current docs or say so; never invent a menu path.

## Write it

A short bash script, kept in a scratch or `scripts/` path, one focused task per stage with "stage 2 of 5" progress. Commit it only if the user wants a repeatable setup.

```bash
set -euo pipefail
ENV_FILE="${ENV_FILE:-.env}"
write_env() { # KEY VALUE: replace the line, never append a duplicate
  local key="$1" value="$2" tmp
  # Single quotes are literal for shells and dotenv readers; neither reads an escaped one alike.
  [[ "$value" != *\'* && "$value" != *$'\n'* ]] || { echo "$key: quote or newline in value, set it by hand." >&2; return 1; }
  [[ -e "$ENV_FILE" ]] || (umask 077 && : > "$ENV_FILE")
  tmp=$(mktemp)
  grep -v "^${key}=" "$ENV_FILE" > "$tmp" || true
  printf "%s='%s'\n" "$key" "$value" >> "$tmp"
  cat "$tmp" > "$ENV_FILE"   # keeps the file mode and follows a symlink
  rm -f "$tmp"
}
confirm() { local r=""; read -r -p "$1 [y/N] " r || true; [[ "$r" == [Yy]* ]]; }
main() {
  local token=""
  read -r -s -p 'Paste the token (hidden): ' token; printf '\n'
  [[ -n "$token" ]] || { echo 'No value, nothing changed.' >&2; return 1; }
  write_env API_TOKEN "$token"
  if confirm 'Also store it as a repository secret?'; then
    printf '%s' "$token" | gh secret set API_TOKEN   # stdin, not argv
  fi
}
main "$@"; exit
```

- Wrapping the stages in a function makes bash read the whole file before the first prompt, so editing it mid-run cannot corrupt the run.
- Open the page before asking for its value, and print the URL in case no browser opens.
- Ask for confirmation before each irreversible action, naming what cannot be undone.
- A rerun must be safe: replace values, and let a blank answer keep a saved one if you add that.
- Never print a secret. Check that the env file is ignored: `git check-ignore -v .env`.
- `gh` behavior varies by version and needs a signed-in account: check current docs and report a skipped secret instead of failing silently. On Windows file systems `umask` may not restrict access.

## Hand over

Check with `bash -n` (and `shellcheck` if installed). Do not run it end to end: it waits on a person, and running it is their authorization. Trace statically that each listed value is captured and written where planned, and that secret names match the workflow references exactly. Give the run command.
