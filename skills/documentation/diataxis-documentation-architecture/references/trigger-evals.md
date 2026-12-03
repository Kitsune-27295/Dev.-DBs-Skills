# Trigger Evals

Last verified 2026-11-27. Should trigger `diataxis-documentation-architecture`:

1. "Our README mixes install steps, every flag and design history; restructure it."
2. "Is this a how-to or a tutorial?"
3. "Should the new --dry-run flag get its own docs page?"

Near-misses:

1. "Write arc42 section 5 for our system." -> `arc42-api-contracts-architecture`
2. "Document why we picked Postgres." -> `adr-architecture`
3. "Tighten the wording of this paragraph." -> `text-quality-gate`

Added 2026-12-02 (folded `perfect-docs`; not run against a host):
- Should trigger: "Restructure our library's docs site into quick starts, Learn, Guides and Reference, and add a check that every code example compiles against the source."
- Near miss: "Tighten the wording of this docs page paragraph." -> `text-quality-gate`

---

## Merged from `writing-workflow` (2026-12-03)

# Trigger Evals

Created 2026-12-02; hand-written, not run against a host. Expected skill in brackets.

## Should trigger (`writing-workflow`)

1. "I want to write an essay about why code review feels like a tax, but I have nothing on paper yet. Interview me and keep what comes out." [explore: fragments]
2. "Here is a markdown file of messy notes and a transcript. Turn it into a blog post, one paragraph at a time, and let me pick the opening." [exploit: shape]
3. "Build this article beat by beat: show me three possible next beats each time and let me choose where it goes." [exploit: beats]
4. "Capture every sharp line and half-thought I say while we talk about onboarding, no outline yet, in one file I can mine later." [explore: fragments]
5. "I have a pile of fragments for a talk write-up. Make sure no paragraph leans on a concept the reader has not met yet." [exploit: grounding]

## Near-misses (expected skill in brackets)

1. "Here is my finished draft; tighten it and remove the AI-sounding phrases." [`text-quality-gate`]
2. "Rewrite this AGENTS.md section so the agent follows it more reliably." [`clean-code-for-agents`]
3. "Is this page a tutorial or a how-to guide, and should the flag reference be its own page?" [`diataxis-documentation-architecture`]
4. "Stress-test my plan to migrate the billing service before I start." [`grilling`]
