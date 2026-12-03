# Sweep and evidence

Read before handing back any build, redesign or refinement. The sweep turns "I wrote it" into "I looked at it". It is bounded on purpose: unbounded verification loops cost more than the defects they find.

## 0. Pre-emit check (before the sweep, cheap)

Score the planned design 1-5 on five axes in your head or one line; anything under 3 is revised before building:

| Axis | 3 means | 5 means |
|---|---|---|
| Point of view | has a tone | has an argument a reader could disagree with |
| Hierarchy | needs a second look | survives the squint test |
| Execution | a few loose details | would pass the floor first time |
| Specificity | fits the category | could belong to no other product |
| Restraint | keeps one decoration too many | lost something you liked |

Name the weakest axis and the fix taken. Straight 5s name what was cut to earn them. Never invent a weakness to fill the field.

## 1. The sweep

1. **Mechanical pass.** Run the project's own linters and the greps from [floor-and-gates.md](floor-and-gates.md) on the files that ship. If the project has a design linter or hook, use it and do not add a second detector. Fix every hard hit; for **D** hits, fix or record a brief override.
2. **One batched look at the render.** Use any available means: a browser on the dev server, a headless screenshot, the user's running app. Capture all of these in the same trip, not one trip per check:
   - widths: 320-390 (phone), about 768, 1280 x 800 (the fold), 1440, 1920;
   - states: default, hover and focus on the main controls, loading, empty, error, long content, with the real copy;
   - both colour schemes if the product ships both;
   - one pass with the keyboard (Tab through, see the ring, nothing hidden under a sticky bar).
   The checks share the render; read them together: horizontal scroll, hero fit, wrapping labels, container cap at 1920, text under another element, contrast of text on images, crowded or cramped boxes (text closer than about 8 px to a filled box's edge), heading spacing (more above than below), nothing blank with scripting off.
3. **Judged items.** Walk the **[J]** and **[M+J]** floor items and the reflex list against what you saw. Confirm or dismiss every suspected hit with a one-line reason.
4. **One fix batch.** Fix everything the single look showed, then look again once. A second confirming round is the cap: if defects remain, report them rather than looping. A review pass (critique, a reviewer in fresh context) earns one more fix batch and its recapture, no more.
5. **Material ask.** Close with every slot, its size and what belongs there, then the one piece of material that would most improve the page.

When no browser is reachable, say so and downgrade: run the mechanical pass, read the code against the floor, mark every render item "not verified" and list which render checks the owner should run.

## 2. Hand-offs

- **Accessibility conformance, worst-case data, token extraction and scoring:** `frontend-design-craft` (read-only). Pass it the built screen and the states list; keep its report separate from this one.
- **Committed browser tests:** `playwright-qa-orchestrator`. Pass it the sizes and states you checked so the tests can assert them.
- **"Is it done" with falsifiable acceptance criteria:** `verification-loop`.
- **Performance beyond the first paint hygiene in floor item 24:** `application-performance`.

## 3. Evidence table

Report what was observed, not what was intended. One row per check class:

| Check | Method | Result | Evidence |
|---|---|---|---|
| Floor 2 and 3 (transitions) | grep | 0 hits | the pattern and file set |
| Floor 6 (overflow) | render at 320, 768, 1280, 1920, compare `scrollWidth` and `clientWidth` | no horizontal scroll | the widths and the method |
| Floor 9 (hero fit) | render at 1280 x 800 | headline, sentence, action visible | screenshot reference |
| Floor 18 (contrast) | computed from tokens and sampled over images | worst pair 4.7:1 | the pair and its values |
| Floor 15 (eyebrow) | judged | none | what was read |

Label each result with how it was found (grep, measured, looked, inferred). "Inferred, not seen" is a legitimate label; a clean-looking row without a method is not.

## 4. The closing report

```
Mode / scope / refine or redesign
Direction: one line (world, signature)
Floor: N hard hits fixed; N D items overridden (item, pin source, reason); N judged items answered
Verified (with method and sizes): ...
Not verified (and why): e.g. no browser, fonts not loaded, no real photos or data, no screen reader, dark mode not built, one confirming round used
Open decisions for the owner: ...
Material still needed: ...
```

Rules for the closing report:

- Never write "passes", "pixel perfect" or "accessible" from a sample; say "findings on N screens, M states" and list what was not checked.
- Never claim a floor item passed that no check covered.
- Overrides are reported, not hidden: a floor default overridden by a pinned brief is a decision the owner can reverse.
- If a mechanical result and a look disagree, report both and say which you trust and why.
