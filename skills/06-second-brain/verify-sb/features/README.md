# `Second_Brain-Template-Framework` Feature Map

| Feature | Surface | Entry / Driver | Observable Proof |
|---|---|---|---|
| Vault Status | CLI (`sb`) | `uv --directory 99_System run --no-sync sb --vault .. status` | Prints zone counts and lock/engine status cleanly |
| Capture Sealing & Audit | CLI (`sb`) | `uv --directory 99_System run --no-sync sb --vault .. --json audit` | `sealed_mismatches: []`, `invalid_frontmatter: []`, `format_issues: []` |
| Web / YouTube Clip | CLI (`sb`) | `uv --directory 99_System run --no-sync sb --vault .. clip <url> --dest 00_Inbox/<slug>.md` | Writes sealed capture in `00_Inbox/` passing `sb audit` |
| Hybrid Search | CLI (`sb`) | `uv --directory 99_System run --no-sync sb --vault .. search "<query>"` | Returns ranked results without errors |
| Engine Gate | Script | `uv --directory 99_System run --no-sync python scripts/verify.py` | Prints `All Second Brain v2 verification gates passed.` |
