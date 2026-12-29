# Hunting reportable vulnerabilities

Read the program's scope, `SECURITY.md`, disclosure channel and exclusions first. Test only in scope; prefer a local copy. No denial of service, no other people's data, no persistence. Submitting a report sends data out: the user approves the text and the recipient.

Favor remotely reachable, attacker-controlled paths:

| Pattern | CWE |
|---|---|
| Server-side request forgery from user URLs | 918 |
| Authentication or authorization bypass | 287, 862 |
| Unsafe deserialization or upload leading to code execution | 502, 434 |
| SQL or command injection in request handlers | 89, 78 |
| Path traversal in file serving | 22 |
| Cross-site scripting that fires without victim effort | 79 |

Usually rejected unless the program says otherwise: local-only deserialization, `eval` in a local CLI, `shell=True` on constants, missing headers alone, rate limiting without impact, self-XSS, test or example code, out-of-scope CI.

1. Map entry points: handlers, uploads, jobs, webhooks, parsers, integrations.
2. Scanner output is triage, not a finding. `semgrep --config=auto --json` sends usage data and fetches rules from a registry: say so, or use local rules.
3. Read the path from input to sink end to end.
4. Prove control and impact with the smallest harmless proof.
5. Check advisories, CVEs and open issues for duplicates.

Report: description, vulnerable code with file and lines, proof of concept, impact, affected version or commit.
