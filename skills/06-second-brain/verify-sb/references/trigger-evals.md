# Trigger evals for `verify-sb`

## Should trigger
1. "Run Second Brain verification (scripts/verify.py + sb audit) on the template vault."
2. "Verify sealed_sha256 integrity, orphan notes, and link checks in Second_Brain-Template-Framework."

## Should NOT trigger (near-miss)
1. "Ingest a local PDF into 00_Inbox/." -> `source-ingest`
2. "Run capability-ecosystem verification." -> `verify-cap`
