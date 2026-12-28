# Patient data: law, access, audit, leaks

Read when a change stores, shows, sends or logs patient data. Checked 2026-12-28; check current law.

## HIPAA (US)

- PHI is individually identifiable health information held by a covered entity or business associate.
- A vendor that creates, receives, keeps or transmits it needs a business associate agreement, including a cloud host
  that stores only encrypted data and has no key (HHS FAQ). This covers model providers and error trackers.
- Minimum necessary (45 CFR 164.502(b)) limits use and disclosure, except treatment disclosures to providers,
  authorized, required-by-law and a few other cases.
- De-identification, Safe Harbor (164.514(b)(2)): remove 18 identifier classes, including all date parts except year,
  ages over 89 and most of the ZIP code, with no actual knowledge of re-identification; or use expert determination.
  Removing names is not enough.
- Breach: notify individuals without unreasonable delay, at most 60 calendar days from discovery (discovery includes
  when a workforce member should have known). HHS: at the same time for 500 or more; for fewer, a log reported within
  60 days after year end. Media and state law duties may be stricter and faster.
- The Security Rule proposal of January 2025 (mandatory encryption, MFA and more) is not final; OCR projects 2027. The
  current rule applies. Encrypt anyway.

## Elsewhere

GDPR treats health data as a special category (Article 9) and requires breach notice to the authority within 72 hours
(Article 33). India's law is the DPDP Act 2023; the older DISHA health bill was never enacted.

## Access and audit

- Decide on the server from the authenticated identity: role, facility or care relationship, purpose. Deny by default;
  emergency "break the glass" access is explicit, reasoned and reviewed.
- Test with a second facility's user: zero rows, and no difference that reveals the record exists.
- PostgreSQL row security: the table owner is typically exempt unless `FORCE ROW LEVEL SECURITY`; superusers and
  `BYPASSRLS` roles (service keys often) always bypass; `TRUNCATE` is not subject to it. Run the app as a non-owner.
- Audit reads, writes, prints, exports and failed attempts: who, patient ID, action, time, origin. Database triggers
  miss reads. Make the log append-only by privilege (no update, delete or truncate grant), copied to separate storage.
  Keep PHI values out of it where possible. HIPAA documentation retention is 6 years; record retention varies.

## Leak paths

Error messages and stack traces; logs and traces; URLs and query strings; referrers; browser storage and caches;
analytics and session replay; notifications and email subjects; exports and screenshots; test fixtures, seed files and
support tickets; model prompts and their retention. Use opaque internal IDs, but remember they are still linkable
data. Set session timeout and no-store caching on record pages.
