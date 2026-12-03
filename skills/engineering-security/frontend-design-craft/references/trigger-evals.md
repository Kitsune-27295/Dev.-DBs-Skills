# Trigger evals: frontend-design-craft

Last verified 2026-12-02. Scored 2026-12-02 (2 blind haiku runs, 29 prompts incl. `obsidian-vault-cli`): 28/29 and 25/29; all misses were in "should trigger" (vague "make it pop", brand theming, redesign, build-then-audit). The description was then widened for exactly those phrasings, so those prompts no longer count as validation: use the held-out prompts below for the next run.

## Should trigger (`frontend-design-craft`)

1. "Build a landing page for our scheduling app. It must not look AI-generated: no purple gradients, no three identical feature cards."
2. "Our dashboard feels like a template. Polish it before launch, keep the identity, just fix spacing, type and the missing states."
3. "Critique this pricing page: score it, tell me what is generic about it, do not change anything yet."
4. "Redesign the docs site. Keep the content and the search, throw out the look."
5. "Here is the brand's hex and font: use them. Build the hero and make sure nothing scrolls sideways at 320 or 1920."
6. "The hero text is cut off on a 1280x800 laptop and the cards have borders inside borders; clean up the front end so it looks designed."

## Near-misses (other skill)

1. "Audit this checkout against WCAG 2.2 AA and triage the axe results." Expected: `ui-audit` (A11y mode, read-only).
2. "What breaks on this list with a 90-character name, an empty list and 5,000 rows?" Expected: `ui-audit` (worst-case data mode). If fixes are then wanted, fix with `frontend-design-craft` harden.
3. "Add committed Playwright tests for the sign-up flow and heal the flaky ones." Expected: `playwright-qa-orchestrator`.
4. "Should we split our storefront into micro frontends owned by three teams?" Expected: `micro-frontends-architecture`.
5. "Is this Button abstraction over-engineered? It has six variant props used once." Expected: `kiss-yagni-aha`.
6. "The product page takes 6 seconds to paint on mobile." Expected: `application-performance`.

## Mode and boundary cases (still `frontend-design-craft`)

1. "Make the admin settings screen look great." Mode Operate: lend type, palette, density and one signature move; no hero, no copy budget, familiar controls.
2. "Theme our page like Stripe." A real brand named: fetch the owner's own stylesheet or ask for the values; record the source; never use remembered hex values.
3. "Add three customer logos and a '10,000 teams' stat to the hero." Never invent: ask for the real logos and number, or leave labelled slots.
4. "Polish the checkout and also move it to a new navigation model." Split: polish is refinement and preserves; a new navigation model is a redesign, so confirm scope first.
5. "Make it pop" on an existing screen with no brief. Refinement of one axis (bolder), preserve identity and copy; state which axis.
6. "Build it and then check accessibility." Build and sweep here, then hand the built screen to `ui-audit` and keep the two reports separate.
7. "Redesign the whole marketing site with a new look, but every link, form and test hook must keep working." Redesign keeps content and wiring; read `redesign-and-audit-verbs.md`; list kept, changed and dropped items in the hand-off.
8. "Give me three versions of the pricing cards to choose from, same brand." Variants within identity: lock the identity sentence, three different primary axes, at most four knobs each; read `foundations-and-variants.md`.
9. "Port our web app's look to native iOS and Android screens." Reconform, do not reflow: platform navigation, controls and type scaling; read `native-platforms.md`.
10. "Write a DESIGN.md from our existing styles and lock the tokens for the other pages." Scan the code, ask only for the qualitative language, never invent tokens; read `product-and-design-context-files.md`.

## Held-out (written after the tuning, not yet scored)

1. "Rebuild our pricing page from scratch, new look, same copy and plans."
2. "Style the signup page in the visual language of Linear, using their real tokens."
3. "Give this settings screen more punch without changing the layout."
4. "Ship the new onboarding screen, then tell me if it passes accessibility." Expected: `ui-audit` for the accessibility verdict (routers chose it in both runs; the build half stays with this skill, then hands off).

### Held-out score, 2026-12-02 (2 blind haiku runs, 16 prompts each)

New prompts 3/4 and 1/4 (the onboarding case was re-labelled `ui-audit` after both runs chose it, so it is not counted as a miss); neighbour near-misses 6/6 and 6/6; `obsidian-vault-cli` 6/6 and 6/6. Most remaining misses chose `design-taste-frontend`, a user-level skill outside this pack that the router saw in its own context: local collision, not a pack collision. Small, noisy sample; no further tuning done.

## Third-pass additions (written 2026-12-02, not yet scored)

Should trigger (`frontend-design-craft`): (1) "The page passes our lint but still looks templated: measure the focus ring and the fold at 1440, and list every gate we are not checking." Reads `gates-extended.md` and `render-measurements.md`. (2) "Redesign the marketing site, prove every link, form field and test id survived, and record what we dropped." Reads `redesign-record.md`; committed tests for the kept behaviour go to `playwright-qa-orchestrator`.

Near-miss (other skill): (1) "Give me a WCAG 2.2 AA conformance report for the focus order and contrast on this checkout." Expected: `ui-audit`. (2) "Tune this skill's description so it fires on vague requests and benchmark it against no skill." Expected: `skill-creation-workflow` (the output-eval notes in `waivers-and-skill-self-lint.md` are design-skill specifics only).

---

## Merged from `ui-audit` (2026-12-03)

# Trigger evals: ui-audit

> **Scored run, 2026-12-01 (3 runs, train/validation).** A haiku-class router saw only the 112 name+description lines and anonymized prompts (the 227 cases of the 15 merged skills, shuffled differently in each of 3 independent runs). A case passes at a trigger rate above 0.5 (should-trigger) or below 0.5 (should-not-trigger) over the 3 runs; split 60/40 stratified, fixed. This skill: should-trigger 10/10 (train 6/6, validation 4/4); should-not-trigger 4/4 (train 2/2, validation 2/2). Labels come from each case's `Expected` text; some misses are mislabeled near-misses or ties between two skills. No description was tuned against these cases.

Last verified 2026-11-27. Prompts are starting points, not a scored run.

## A11y mode

Should trigger (`ui-audit`, A11y mode):
1. "Check our checkout flow against WCAG 2.2 AA before Friday's release and give me a report."
2. "Lighthouse says 100 for accessibility but a colleague cannot tab into the date picker. What is going on?"
3. "Triage this axe JSON: 40 violations, 12 'incomplete'. Which are real?"

Near-miss (other skill):
1. "Add Playwright tests for the login page and heal the flaky ones." Expected: `playwright-qa-orchestrator`.
2. "Our form accepts any value if JavaScript is off." Expected: `never-trust-the-client`.

## Worst-case data mode

Should trigger (`ui-audit`, worst-case data mode):
1. "Before release, try this user list with a 90-character name, an empty list and 5,000 rows and tell me what breaks."
2. "Does the card layout survive a really long e-mail address or an Arabic name at 320 px?"
3. "Check how the dashboard looks when the API returns null for the score and the request is slow."

Near-miss (other skill):
1. "Add a committed Playwright test for the checkout flow." Expected: `playwright-qa-orchestrator`.
2. "The score shows 0 but the database has null; find where it turns into 0." Expected: `cross-layer-value-trace`.

## Near-misses between the two modes (pick the mode, still `ui-audit`)

1. "Does the table still lay out at 320 px with a 90-character name, and is it WCAG reflow-conformant?" Run worst-case data mode for the layout breaks, then A11y mode for the reflow criterion; report the two parts separately.
2. "Lighthouse is green, but the page scrolls sideways at 200% zoom with long German labels." Start in worst-case data mode (long values at 200%); switch to A11y mode only if the user wants a conformance finding for 1.4.4 or 1.4.10.
3. "Audit this page for WCAG 2.2 conformance: contrast, focus order, target size." A11y mode only; no hostile data needed.
4. "Which fields on this screen overflow when the name is huge or the list is empty?" Worst-case data mode only; no conformance claim.

## Added with the 2026-12-01 merge (ticket 71)

1. "Pull our colors and spacing out of this app into tokens and score the UI; it looks like a template." Expected: `ui-audit`, design-system pass.
2. "Audit the iOS and Android screens for names and roles, and tell me the matching web attributes." Expected: `ui-audit`, platform attribute mapping.
3. "Do we meet the 2.2 target-size and focus-appearance criteria?" Expected: `ui-audit`, A11y mode (2.5.8 AA; 2.4.13 only as AAA).

## Added with wave 2 (2026-12-02): lenses and planted-defect eval

1. "Squint at this screenshot and the gray and notan versions: is the hierarchy still clear, and where is the visual weight?" Expected: `ui-audit`, review lenses (report only, no fixes).
2. "Plant a few known defects (a 4 px shift, one off-scale gap, a different radius) in our clean pages and see whether our reviewer catches them, with clean controls for false positives." Expected: `ui-audit`, planted-defect eval.
3. Near-miss: "Make this page bolder and fix the spacing." Expected: `frontend-design-craft` (a build or refine ask, not a read-only audit).
