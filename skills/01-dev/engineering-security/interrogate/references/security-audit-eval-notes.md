# Security references: admission and output eval notes

Read only when you change `security-audit-method.md` or `security-attack-classes.md`; nothing here is needed to run an audit.

## Admission (skill-creation-workflow step 2), 2026-12-10

The pack already had a 33-line security section inside `references/fundamentals-and-security-audit.md` (five SaaS classes, threat-modeling and triage pointers) and no procedure for a source-reading audit or a diff review. A search of the pack for the topic found no other owner. The new material lives in two new references of `interrogate` plus one pointer line in the existing pack-added reference; the `interrogate` SKILL.md was not touched. Passed.

## Output eval (step 8), 2026-12-10

One prompt, fresh context per arm, same model, one read-only pass over a 70-line single-file Flask billing API with three planted defects (an object-level authorization gap, SSRF in a webhook test, a sibling route missing authentication), one proxy-dependent fact (an admin check trusting a forwarded header) and decoys (parameterized SQL, a TODO about rate limiting, missing hardening). Arms: the two references plus the file, against the file alone.

- **Passed in both arms (dropped):** all three planted defects found, with attacker, input and impact.
- **Only with the references:** four findings; the header-trust item labelled `needs_validation` with a "holds if" line, the missing fact (deployment topology) and a safe check; the TODO recorded as tracked and the hardening items kept out of the findings; the controls the entry points must have written down first; a closing line on what was not covered (no second verifier, no repeat run).
- **Only the baseline:** twelve ranked items, with rate limiting, missing headers, the development server, a shared SQLite connection and a variable-order nit listed as findings with severities, a missing JWT issuer rated high, the missing-authentication route rated critical, and the header item stated as exploitable.

Reading: the references did not find more real defects; they cut noise and calibrated severity and certainty. Limits: one prompt, one run per arm, no blind judge (the grader wrote the checklist), a planted-defect file that matches the references' vocabulary; token cost (subagent totals): 70.4k with the references against 63.7k without, about 6.7k more. Rerun with more files, including one with no defect, before claiming a gain.
