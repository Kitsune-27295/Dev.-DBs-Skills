---
name: grill-with-docs
description: "Runs the relentless grilling interview on a plan or design and, as decisions settle, records the docs a repo needs: domain terms in GLOSSARY.md and hard-to-reverse decisions as ADRs. Not for an interview that must leave no files behind (use `grill-me`) nor for the bare interview primitive (use `grilling`). Use when the user works inside a repository and wants to sharpen an idea, plan or design while building the project glossary and ADRs as they go."
---

User-invoked only: run this when the user asks (`/grill-with-docs`); do not start it on your own.

Call the Skill tool with `grilling` and then with `domain-modeling` (or read and follow `grilling/SKILL.md` and `domain-modeling/SKILL.md` directly if your harness has no Skill tool).

Keep the docs current as each decision settles: add or sharpen the term in `GLOSSARY.md`, and record a hard-to-reverse, surprising decision with a real trade-off as an ADR (template: `adr-architecture`). Write nothing the user has not confirmed.
