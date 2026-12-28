# Report template

Save as `report.md` in the workspace. Every section except 9 is required.

```markdown
# Session diagnosis: <session-id>
## 1. Problem statement
<copied from the case file>
## 2. Triage verdict
<what the evidence shows around the problem; path:line after every claim; confidence high | medium | low and what would raise it>
## 3. Environment
<OS, host and version, models, tooling version and sha, skill files read, plugins and MCP servers, instruction file paths>
## 4. Sessions examined
| Role | Session id | Absolute path | Lines | Bytes |
Rejected candidates: <id, path, why> or "none"
## 5. Timeline
| Turn | Line | Time | Request (one line) | Events |
## 6. Findings
### 6.1 Skill timeline
### 6.2 Plan adherence
### 6.3 Repeated work
### 6.4 Stumbles
### 6.5 Quality evidence
### 6.6 Request conflicts
### 6.7 Cost and time
### 6.8 Other plugins and skills used
## 7. Tooling involvement
not indicated | possible | likely, with evidence lines
## 8. Coverage notes
<not read and why; missing host features; in progress at read time; what the user should double-check>
## 9. Similar sessions (only when requested)
| Session id | Path | Date | Host | Matched | Did not match |
```

## Rules

- Each environment field carries a provenance label (historical evidence, unverified snapshot, current observation, unknown) and its evidence location.
- The timeline has one row per human prompt; events are skills invoked, subagents, compactions, errors, resumes, aborts.
- One subsection per dimension, findings in the analyst format. An empty one reads "none found" with what was checked.
- Section 4 lists every session examined and every rejected candidate.
- Section 7 states involvement only: it names no defect and proposes no change.
- Section 2 says nothing about what the tooling should do.
