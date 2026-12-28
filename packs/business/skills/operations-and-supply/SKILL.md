---
name: operations-and-supply
description: "Use when the user works on freight or carriers, a late or damaged shipment, customs or tariff classification, energy buying, demand forecasts or safety stock, production schedules, a quality nonconformance, or returns and warranty claims. Covers claim deadlines, carrier vetting, HS codes and penalties, tariff and PPA risk, inventory formulas, bottleneck and changeover rules, CAPA and control charts, disposition and return fraud. Not for software architecture (`engineering-principles`), and not legal or tax advice."
---

# Operations and supply

One idea: in operations the expensive mistakes are a missed deadline, an unstated assumption and a rule of thumb applied as law.

> **Kind:** procedure, model-invoked. **Role:** analyst; the accountable person decides, signs, files and pays.

This is not legal, tax, customs-broker or engineering advice. Regulated decisions go to the qualified person.

## 1. Pick the domain and read its file

| Task | Read |
|---|---|
| Carrier vetting, RFP, rates, late, lost or damaged freight, claims | [references/freight.md](references/freight.md) before quoting a deadline or liability |
| Tariff codes, import documents, valuation, origin, screening, penalties | [references/customs.md](references/customs.md) before classifying or advising on an entry |
| Electricity or gas contracts, demand charges, PPAs, RECs | [references/energy.md](references/energy.md) before comparing offers |
| Forecasting, safety stock, promotions, markdowns | [references/inventory.md](references/inventory.md) before computing stock levels |
| Sequencing, bottlenecks, changeovers, disruption | [references/production.md](references/production.md) before re-sequencing |
| Nonconformance, root cause, CAPA, SPC, sampling | [references/quality.md](references/quality.md) before disposition or closure |
| Returns, grading, refunds, fraud, warranty, vendor recovery | [references/returns.md](references/returns.md) before deciding a refund or hold |

Done when: the domain is named and its file read.

## 2. Fix jurisdiction, contract and data

Ask or find: country and regime, transport mode, the contract or tariff text, the standard the site is certified to, dates of the triggering events, and the data behind each number. The contract and current law override any rule of thumb. Targets and thresholds come from the organization's own policy; if you propose one, label it a proposal.

Done when: each input has a source or is marked as an assumption.

## 3. Compute and check deadlines

Show formulas, units and the sensitivity to the assumption that matters most. List every running clock with its start date, its source and what is lost if it is missed.

Done when: the calculation can be re-run and the next deadline is stated.

## 4. Prepare, do not execute

Draft the claim, instruction, schedule or message. Sending it, filing with an authority, tendering or cancelling, signing, releasing or scrapping goods, refunding, holding a refund, changing production or buying energy needs the responsible person's authorization.

Done when: the draft, the decision needed and who takes it are named.

## Gotchas

- Version-dependent law in the reference files carries a check date; re-verify before acting.
- Never release quarantined material, clear a screening match or lift a safety hold to meet a date.
- "In specification" is not "in control"; "delivered" is not "received intact".
- Do not tell a customer they are suspected of fraud; record indicators internally and follow policy.

## Quick Decision Checklist

- [ ] Jurisdiction, contract and dates established
- [ ] Deadlines listed with sources
- [ ] Numbers traceable, assumptions marked
- [ ] Outward or irreversible actions left for authorization
- [ ] Specialist review flagged where regulated

## Evidence

Read [references/sources.md](references/sources.md) when auditing where these rules came from.
