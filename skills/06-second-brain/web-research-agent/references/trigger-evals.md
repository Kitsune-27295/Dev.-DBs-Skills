# Trigger evals for `web-research-agent`

## Should trigger
1. "Research this external topic online, clip the URLs with sb clip, and synthesize with sb compile."
2. "Capture these historical reference URLs via nv clip into 05_Inbox/ for worldbuilding."

## Should NOT trigger (near-miss)
1. "Convert this local DOCX file into Markdown." -> `source-ingest`
2. "Query existing vault canon for character relationships." -> `canon-query`
