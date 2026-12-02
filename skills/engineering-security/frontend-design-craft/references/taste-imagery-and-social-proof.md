# Visual assets, logo walls and placeholders: what the taste skill adds and where the pack disagrees

Read when a landing page or portfolio needs pictures, a "trusted by" row, a product preview or placeholder imagery, and you hold advice from the user-level taste skill that conflicts with this pack. The pack's source order, slots, licensing and never-list in [imagery-and-material.md](imagery-and-material.md) are the owner. This file lists only the extra rules and, explicitly, the points where the taste skill's advice is **not adopted** and why.

## 1. Extra rules worth keeping

- **Visual products need pictures.** A landing page or portfolio that is all type plus a fake screenshot is incomplete, not minimal. Even a restrained editorial page wants a few real images (a hero, one product or lifestyle shot, one supporting image); a low density dial lowers the amount, not to zero. (Compatible with the pack: type at full scale is legitimate only "when the page is about words".)
- **When no real image exists, say so.** Leave clearly named empty slots (a comment such as a TODO with the intended aspect ratio) and finish the response with a list of the placements that need real images. Do not fill the gap with hand-drawn SVG scenes or div-built mock UIs. The pack's slot rules say the same and add that a slot always shows something, never only its wash; reconcile by following the pack's slot definition.
- **Logo wall is logos and nothing else.** No industry or category label under each logo ("hosting", "payments", "infra"): the logo carries the credibility, the label adds nothing. Alt text may carry the brand name for screen readers; a link to the brand is optional. The wall sits under the hero (see [taste-layout-and-cta-rules.md](taste-layout-and-cta-rules.md)).
- **Logos in both colour schemes.** A single-colour logo set follows a theme variable (light-on-dark, dark-on-light), so no logo vanishes in one mode.
- **Hero visual priority.** Text over a gradient blob is a placeholder; real photography, a real product screenshot or a real component preview comes first.
- **Hand-drawn decorative SVG** (illustrations, marks) is a last resort: only when the brief asks for it, or for a simple geometric mark in display type, and only when the result is genuinely good. The pack's never-list is stricter (no drawn illustration past icon size).
- **Div-built fake product UI is banned** (fake task lists, fake terminals, fake dashboards in a hero). Use a real capture, a real mini component, or editorial photography ([imagery-and-material.md](imagery-and-material.md) section 3).

## 2. Not adopted from the taste skill (pack wins)

| Taste advice | Pack position | Verdict |
|---|---|---|
| If any image-generation tool is available, you must use it for every section asset, and generate black-and-white minimalist photography for restrained briefs | generated stills only when the owner asked or the subject cannot be photographed; never auto-generate; record the source ([imagery-and-material.md](imagery-and-material.md) section 6) | dropped as a default. Offer generated stills as an option; use on request |
| Real web images second: use seeded placeholder-photo URLs (a "picsum" style service) with descriptive seeds | never write an image URL from memory; licensed or owner-supplied only; stand-ins are marked as stand-ins in the hand-off | a seeded placeholder URL is acceptable only as a clearly marked draft stand-in in a slot, never in production output, and recorded in the hand-off |
| For a "trusted by" row use brand logos from an open icon set (Simple Icons CDN, devicon) | the owner's own logos only; a brand-icon set only for a platform the page names; never an invented wall | adopt only the second half: a brand-icon set is fine for "built on / integrates with" rows that name real platforms; it is not a customer wall |
| For an invented brand name, invent a monogram SVG mark so the row does not look like plain text | never invent logos or customers | dropped: an invented customer row is the invented-proof defect (floor item 10) |
| Unsplash direct URLs flagged as "broken", use picsum instead | use sources with a readable licence; credit attributed photos | covered by the pack's licensing rules |

## 3. Short decision

1. Owner's images, then real product captures, then licensed photographs (pack order).
2. Nothing available: named slots plus a hand-off list; a marked seeded placeholder only for a draft.
3. Logos: the owner's customers' logos if supplied; otherwise no wall, or an "integrates with" row using brand icons for real platforms.
4. Never a made-up customer name, mark, testimonial or number.
