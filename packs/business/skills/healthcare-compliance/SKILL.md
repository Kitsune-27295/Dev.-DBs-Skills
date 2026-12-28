---
name: healthcare-compliance
description: "Use when code or a design touches patient data or clinical care: HIPAA or PHI questions, an EHR feature, drug interaction or dose checks, early warning scores, clinical alerts, or a safety gate before deploying a health app. Covers HIPAA duties and breach clocks, access control, audit trails, leak paths, fail-closed decision support, signed records, device regulation and release tests. Not for access control outside health data, and not medical or legal advice."
---

# Healthcare compliance

One idea: patient safety and privacy checks fail closed, and "not checked" is never shown as "safe".

> **Kind:** procedure, model-invoked. **Role:** engineer and reviewer; clinicians own clinical content, privacy and legal owners own compliance.

Not medical or legal advice. Law checked 2026-12-28; check current law and guidance.

## 1. Classify data, roles and jurisdiction

Name the data (health, identifying, both), the countries, and each party (controller or covered entity, processor or business associate, vendors). HIPAA is US law and does not cover every health app; GDPR and national laws may apply instead or as well. Read [references/privacy.md](references/privacy.md) when the change stores, shows, sends or logs patient data.

Done when: data classes, regimes and every recipient are listed.

## 2. Gate the data path

No real patient data goes to a model, log service, analytics or support tool before the agreement and legal basis are confirmed by the responsible person. Develop and test with synthetic data. Never weaken access control to make something work.

Done when: each recipient is approved or removed.

## 3. Make clinical logic fail closed

Read [references/clinical-safety.md](references/clinical-safety.md) when the software checks drugs or doses, scores a patient, alerts or records care. Clinical rules, thresholds and drug knowledge come from a licensed or published source chosen by clinicians, with a version; do not write them from memory. Ask early whether the software is a regulated medical device.

Done when: each rule has a source and version, and missing input produces a visible "cannot check".

## 4. Test the safety and privacy properties

Read [references/release-gate.md](references/release-gate.md) when adding tests or a deployment gate. A release that changes clinical logic, access rules or schema passes it, and a clinician validates clinical behaviour.

Done when: the gate failed on a seeded violation, then passed on the real build.

## 5. Report

State what was checked, what was not, open clinical and legal questions and who must answer them. Do not declare anything "HIPAA compliant": compliance is an organizational determination. Deploying to a clinical setting needs authorization.

Done when: every unverified item has an owner.

## Gotchas

- A lookup with no rule that returns "valid" tells the clinician it was checked.
- Database row security does not constrain superusers, bypass roles or (by default) table owners, and not `TRUNCATE`.
- A suspected exposure starts a clock: tell the privacy owner at once; do not investigate silently or delete evidence.
- Minimum necessary does not apply to disclosures to or requests by a provider for treatment: do not hide data a treating clinician needs.

## Quick Decision Checklist

- [ ] Data, regime and recipients listed and approved
- [ ] Synthetic data only outside production
- [ ] Missing input or rule is visible, never "safe"
- [ ] Reads and writes of records audited; audit not editable by the application
- [ ] Gate proven to fail on a violation
- [ ] Clinical and legal owners named

## Evidence

Read [references/sources.md](references/sources.md) when auditing where these rules came from.
