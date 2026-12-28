# Decision support, scores and records

Read when software checks drugs or doses, scores a patient, alerts, or records care.

## Fail closed

Three results, not two: `ok`, `problem`, `not_checked` (with reason). `not_checked` for: drug or route unknown,
missing weight, age, renal function or allergy status, stale or implausible value, unit mismatch, engine error.
"No allergies recorded" differs from "no known allergies".

- Dose checks compare like with like: single, daily and cumulative limits separately, in explicit units (mg, mcg, mg/kg,
  per dose or per day). A single dose compared with a daily maximum passes a dangerous order.
- Weight-, age- and renal-adjusted rules block when their input is missing; do not skip the adjustment.
- Interactions work in both directions and also against other orders in the same visit; match ingredients and classes,
  including combination products, not brand strings.

## Early warning scores (NEWS2 example, Royal College of Physicians 2017)

- Not for under-16s or pregnancy; may be unreliable with high spinal cord injury.
- Consciousness is ACVPU: **new confusion scores**, so an AVPU enum silently misses it.
- A second oxygen saturation scale applies only when a clinician prescribes an 88 to 92% target for hypercapnic
  respiratory failure.
- Triggers: aggregate 1 to 4 low; a single parameter scoring 3 needs urgent review; 5 to 6 medium; 7 or more high.
- Take parameter tables from the published chart and test every boundary. A missing parameter means no total.

qSOFA and other scores have their own intended population; do not use one as a general screen without clinical
direction.

## Alerts

Severity and override policy are clinical decisions. Critical: interrupting, not auto-dismissed, override with a
recorded reason, or no override for absolute contraindications. Too many low-value alerts get all of them ignored:
measure override rates. Colour is never the only signal.

## Records

Signed notes are not edited: add a linked, timestamped addendum and keep both visible. Guard concurrent edits with a
version check, show the patient identity and allergies on every ordering screen, and do not cascade-delete clinical
data. Parse HL7 or FHIR input at the boundary and route unparseable results to a visible queue, never drop them.

## Regulation

Clinical software may be a medical device. In the US, FDA's Clinical Decision Support guidance (revised January 2026)
decides which functions are excluded, largely on whether a professional can independently review the basis of a
recommendation; time pressure still matters, and it does not cover patient-facing tools. The EU MDR classifies many
decision-support products above the lowest class. Get a regulatory determination before release.
