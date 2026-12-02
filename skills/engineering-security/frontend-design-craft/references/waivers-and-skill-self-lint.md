# Waivers, skill self-lint and eval method

Read when a build must record an exception to a reflex gate, when a design skill (this one or a derived one) is being edited and needs its own invariants checked, or when the skill's output quality must be tested. Waivers extend "How a rule binds" in [floor-and-gates.md](floor-and-gates.md); the generic rules for any skill (frontmatter, size, descriptions, trigger evals, output evals, isolation) belong to `skill-creation-workflow` and are not repeated here.

## 1. Waiver protocol

Only a **reflex** can be waived. A floor gate is fixed, a finish check is answered, a ledger note is bookkeeping, and a suspected hit (a warning) is confirmed and fixed or dismissed. The pack's "brief override" is the same record: the guard evidence is the source of the pin.

**Form: three fields, one line:** the gate by its clause (`47b`, not `47`, wherever clauses exist), the **guard evidence**, and the reason.

```
/* Hallmark · waive 47b · one frame, a real terminal capture inside · the terminal is the product being sold */
```

That is the source checker's exact form (middle-dot separators, in a comment at the top of the stylesheet); with no such checker, put the same three fields in the hand-off. A tool that checks waivers re-derives the guard itself; a builder who cannot state the guard usually finds it does not hold.

**Guard evidence by gate** (see [gates-extended.md](gates-extended.md) for each gate's tell):

| Gate | The guard that must hold |
|---|---|
| G1 | two or more families are declared on purpose |
| G2b | a single-hue ramp (stops within 40 degrees of hue), both stops tokens, contrast passes |
| G7b | the brief or brand pins an absolute surface |
| G23 | a colour posture is declared |
| G26b | the control is not a form control and `aria-disabled` is nowhere in the markup |
| G37 | four families at most, the extra one a font slot with its stand-in |
| G38ii | italic declared on the display token, on every head at that level, true italic, `font-synthesis: none` |
| G38iii | the theme names the accented word as its signature and it appears once, in the hero |
| G42, G44 | the build names its nav and footer shape; names its hero posture |
| G64 | a monospace face is the display, body or outlier face, or the text is code |
| G65 | the user asked for the look by name |

**A waiver is rejected when:** it names a floor, finish or ledger gate; it names a number where clauses exist; the gate was already waived once (one per gate); the reason is under 24 characters; the reason is boilerplate (strip the phrases and filler below, and fewer than 12 characters remain); the same reason text appears on another waiver; the reason shares no word of four letters or more with the page's own text; the guard does not hold. A line that does not have three fields is ignored and reported. A rejected waiver leaves the finding standing.

- **Boilerplate phrases:** design choice, design decision, intentional, intentionally, by design, looks better, aesthetic, necessary, the prompt (or brief) requires it, on purpose, deliberate, deliberately, it works, works better, needed, required, fine, ok.
- **Filler dropped before measuring:** a, an, the, is, it, this, that, was, are, and, but, so, very, just, really, here, quite, more, most.
- **The reason is about this page,** in its own nouns: "the manifesto is printed white on black" passes where "it looks better" does not.

**House style.** More than three reflexes waived on one build, or the same gate waived on three builds in a row, is not a set of exceptions: it is a house style. Move it to the project's design file ([product-and-design-context-files.md](product-and-design-context-files.md)) so later pages inherit it instead of re-arguing it, and report the waiver count as a note, never as a failure.

**Answers and dismissals.** A finish finding is answered in one line: the check and a reason of 24+ characters that is not boilerplate ("F3: the display head is one word and cannot wrap"). A suspected hit is dismissed the same way, naming what was checked ("58: the window holds a five-row table, counted twice across the sticky pane"). A reason under 24 characters or boilerplate is rejected.

**Grades, so a report stays honest:** FAIL (floor, nothing ships), REFLEX (unanswered: fix or waive), WAIVED (guard holds, visible), WARN (suspected), ANSWERED, DISMISSED, NOTE (bookkeeping). Floor failures and unanswered reflexes are counted separately, so "0 floor failures" stays a true sentence. Nothing ships with an open FAIL or REFLEX; a finish finding is read and answered. Counts of waived items count findings, not gates (one gate can fire on several rules). Words the owner insists on are material: record "copy verbatim" and the copy gates (cliche and buzzword copy, screen budget, the echo) report as notes ([redesign-record.md](redesign-record.md) section 3).

**Pre-emit score, sixth axis.** [sweep-and-evidence.md](sweep-and-evidence.md) scores five axes; where earlier builds in the project are on record, add **variety**: 3 means the structure differs from the last three builds on three of six axes (heading placement, body composition, divider, button voice, image treatment, reveal), 5 means it shares almost nothing with them. Anything under 3 on any axis is revised before building.

## 2. Self-lint for a design skill

The generic checks (frontmatter keys, description length, line budget, relative links, redundancy) are `skill-creation-workflow` and `python check_skills.py`. A skill that ships a numbered gate table, a token vocabulary and sample code adds these, each cheap to run mechanically:

| # | Invariant | Why |
|---|---|---|
| 1 | The part of SKILL.md that a harness re-attaches after compaction still holds the last step. The source holds SKILL.md to 19,000 bytes so about 5,000 tokens reach Step 7 | the sweep is the step that gets dropped |
| 2 | Every cited gate, finish check, section (`section n`) and file exists; citations to steps stay within the real step range | stale numbers mislead faster than missing ones |
| 3 | A removed gate number is **retired** and listed in the table; it is never reused | an older report must still read |
| 4 | The tier map in code and the tier column in the doc agree; a gate missing from the code map defaults to the strictest tier, so a typo fails closed | two sources of truth drift silently |
| 5 | Token names used in examples exist in the vocabulary; known phantom names are rejected with the right name suggested ([token-exports.md](token-exports.md)) | an undeclared token resolves to nothing |
| 6 | Sample HTML and CSS in the docs obey the rules they teach: no arrow glued to link text, no middle-dot meta string, no tracked or small caps in label styles, no colour literal outside a token block | a skill that models the tell teaches the tell |
| 7 | Every reference file is reachable from SKILL.md (orphans are findings); every mention of a file by name resolves | unreachable files are dead weight |
| 8 | Versions agree across the manifest, docs, script constants and any stamp the skill prints | mixed versions break stamp parsing |
| 9 | Every shipped exemplar page lints clean (no fails, reflexes or warnings), and each linter gate has a small fixture page with its expected result | the linter's own recall |
| 10 | Linter robustness: directory symlink cycles terminate and each real file is read once; a build folder named on the command line is linted in either argument order while nested build folders are skipped; a dot folder named on the command line is linted while dot folders inside it are skipped; no new dependencies; paths work on every OS | real projects contain all of these |

Fixture expectations worth copying: an eyebrow fixture must fire six times and its passing twin zero; the waiver fixture must end with 0 floor failures, 0 reflexes, 5 waived findings, 2 rejected, 1 answered and 1 note; a kept fixture (a before page and an after page) must fail on the lost link, field, handler, test hook and script hook, warn on the lost id, and not fail an item recorded as dropped. A false alarm costs a user more than a miss, so a changed gate is compared before and after on the project's own pages; a new gate gets one table row and its tier entry, and a floor gate needs a pattern no good page breaks on purpose.

## 3. Evaluating the skill's output

Trigger evals are in [trigger-evals.md](trigger-evals.md) and `skill-creation-workflow`. This is the output side, as the source ran it (its own measurements, not re-run here).

**Two tiers.**
1. **Bare prompt.** Compile the skill text into a system prompt, send the brief as the user message, no tools, no files, no vision, one nudge when no page comes back. Run two packs: the floor block alone, and the full text (SKILL.md, the craft rules and the gate table). It measures how much of the skill survives as pure prompt.
2. **Real harness.** Drive the actual agent non-interactively with the skill copied into a scratch project, and read its transcript for conformance: the skill loaded (the stamp is present), files written, how many references were read and in what order, cost. Skills do not auto-trigger in headless mode, so call the skill by name; this tier tests whether it follows its own discipline, not whether it fires. Add a **no-skill control arm** with the same binary and auth and a project-only settings source so a user-level install cannot leak in, and treat "stamp present in the control" as the leak detector (it must be false). Raise the per-run budget rather than reading a run cut off mid-sweep as a skill result.

**The brief set** (30 entries in the source, by kind): reruns of earlier briefs for parity; one that tempts invented metrics while stating that no numbers exist; one component-scope brief ("just a signup form"); one vision-probe brief with no image, where the correct output is a decline; one fast-path brief; one photo-led trade brief; the same brief with a named theme, run twice in fresh projects, whose two pages must differ; eleven named-business briefs run with and without the skill; seven vague one-liners; three "custom" briefs.

**Acceptance** (per model arm): every brief yields an artifact (a correct decline counts for the vision probe); at least 90% pass the mechanical checks as generated, with no repair; zero floor failures; zero invented metrics on the metric brief; structural variety across the stamps (no shape repeated across the set); the judge's mean within 1.5 points of the strongest baseline arm.

**Findings worth reusing.** A floor-only block was dirty in every cell on open-weight models (dozens of failures), the full text was nearly clean: the floor block is a safety net, the full text is load-bearing. One repair round, fed with the checker's findings, cleared every mechanical failure in one arm, and what remained was the targeted tells (italic word in a head, tag beside a heading, off-scale spacing). On the vision probe every model, including a text-only one, declined rather than invent a diagnosis.

**The judge.** Show the desktop first screen (1280 x 800) and the full phone page (375 wide). Score six axes 1-5 (philosophy, hierarchy, execution, specificity, restraint, variety), then a pass, fail or unclear verdict on each judged gate (centred-everything hero, undifferentiated rhythm, default nav, default footer, empty or drawn picture), an overall 1-10 and a one-sentence rationale, as JSON only. The operator (the person or agent running the eval) can score the screenshots by the rubric at no API cost; an automated vision judge is the alternative. Judge blind, in a fresh context, and keep the isolation rules of `skill-creation-workflow` (pinned model, blind judge, release gate).
