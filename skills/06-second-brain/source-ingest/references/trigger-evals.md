# Trigger evals for `source-ingest`

## Should trigger
1. "Ingest this local PDF spec into 00_Inbox/ Markdown and promote it to 03_Sources/."
2. "Import this manuscript ZIP archive into 05_Inbox/ using nv import-manuscript."

## Should NOT trigger (near-miss)
1. "Clip this public web article URL and summarize it." -> `web-research-agent`
2. "Run full Second Brain verification checks." -> `verify-sb`
