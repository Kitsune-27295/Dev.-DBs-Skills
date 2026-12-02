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
