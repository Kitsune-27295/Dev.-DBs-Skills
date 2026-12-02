# Brief to official design system

Read when the brief names or implies a recognised system (Microsoft, Google, IBM, Shopify, Atlassian, GitHub, a government service, a generic component kit) or asks for a style that has no owner (glass, bento, brutalism, editorial). It decides: install the official package, or build an honest approximation. Package names and install commands were taken from a user-level skill and **not re-verified online** (2026-12-02): check the registry and the system's own docs before installing. The rule about inheriting an existing project's system still wins ([modes-and-direction.md](modes-and-direction.md) authority order).

## 1. When an official package exists

| The brief reads as | Reach for | Why |
|---|---|---|
| Microsoft-style, enterprise SaaS, dashboards | `@fluentui/react-components`, or `@fluentui/web-components` for framework-free | official tokens and accessibility work done |
| Google-like, Material-flavoured product | `@material/web` with Material 3 theming | official, theme-able |
| IBM-style B2B, enterprise analytics, dense data | `@carbon/react` with `@carbon/styles` | mature data-dense patterns |
| Shopify app surface | Polaris web components (a script tag) or Polaris React | expected for the Shopify admin |
| Atlassian or Jira-style product | `@atlaskit/*` with `@atlaskit/tokens` | official Atlassian system |
| GitHub-like devtool or community page | `@primer/css`, or `@primer/react-brand` for marketing | official; the brand variant is for marketing pages |
| UK public-sector service | `govuk-frontend` | expected, often required |
| US public-sector, trust-first | `uswds` | expected, often required |
| Fast local-business or agency MVP | Bootstrap 5.3 | boring, quick, works |
| Accessible React foundation | `@radix-ui/themes` | primitives plus a finished theme |
| Modern SaaS where the team owns the components | shadcn/ui via its CLI | owned code, easy to customise; never ship the default look |
| Tailwind-based indie or AI-marketing site | Tailwind v4 utilities with the `dark:` variant | common default for small teams |

**Honesty rule.** If the brief reads as one of these systems, install and use the official package. Do not recreate its CSS by hand, and do not import its tokens and then override most of them: that is an imitation wearing the name.

**One system per project.** Never mix two component systems in one tree (Fluent with Carbon, shadcn components inside a Material app). Pick at the root and set its theme once at the layout or page root; sections do not override it.

**Out of scope for marketing-page taste, hand to the owning tool:** dashboards and admin panels (use the dashboard-capable systems above), data tables (a dedicated grid library), multi-step wizards, code editors (the editor's own skinning), native mobile (platform guidelines, see [native-platforms.md](native-platforms.md)), real-time collaborative UIs. Say so, name the better tool, and apply taste rules only to the marketing, about and landing surfaces.

## 2. Install commands (reality anchors)

```bash
npm install @material/web                                  # Material Web (M3)
npm install @fluentui/react-components                      # Fluent UI React v9
npm install @fluentui/web-components @fluentui/tokens       # Fluent, framework-free
npm install @carbon/react @carbon/styles                    # IBM Carbon
npm install @radix-ui/themes                                # Radix Themes
npx shadcn@latest init && npx shadcn@latest add button card badge separator input
npm install --save @primer/css                              # Primer, product UI
npm install @primer/react-brand                             # Primer, marketing UI
npm install govuk-frontend                                  # GOV.UK
npm install uswds                                           # US Web Design System
yarn add @atlaskit/css-reset @atlaskit/tokens @atlaskit/button @atlaskit/badge @atlaskit/section-message @atlaskit/card
npm install bootstrap                                       # Bootstrap 5.3
# Shopify Polaris web components, Shopify apps only: a meta tag with the app key in the head
# plus the Polaris script from the Shopify CDN (read the current Shopify app-home docs for the exact tag).
```

Before importing any third-party package in generated code, open `package.json` (or the lockfile). If the package is missing, print the install command first; never assume a library is present. See [taste-stack-and-conventions.md](taste-stack-and-conventions.md).

## 3. When the brief is an aesthetic, not a system

No official package owns these. Build with native CSS, a utility framework and a maintained component library, and say in code comments what is borrowed inspiration.

| Aesthetic | Honest build |
|---|---|
| Glassmorphism, frosted glass | `backdrop-filter`, layered borders, highlight overlays; a solid fill for reduced transparency. Detail and a CSS skeleton: [taste-liquid-glass-and-honest-aesthetics.md](taste-liquid-glass-and-honest-aesthetics.md) |
| Bento | CSS Grid with mixed cell spans; no library owns it; rules in [taste-layout-and-cta-rules.md](taste-layout-and-cta-rules.md) |
| Brutalism | native CSS, monospace, raw borders |
| Editorial, magazine | serif only when justified ([taste-type-color-shape-locks.md](taste-type-color-shape-locks.md)), asymmetric grid, generous space |
| Dark tech, hacker | mono plus one neon accent, terminal motifs (a costume risk: see the reflex list in [floor-and-gates.md](floor-and-gates.md)) |
| Aurora, mesh gradients | layered radial gradients or SVG; the pack floor item 21 bans blurred orbs behind text |
| Kinetic typography | CSS animation, scroll-driven animation, GSAP only for scroll hijacks |
| Apple Liquid Glass | exists for Apple platforms only; web versions are approximations and must be labelled so |

## 4. Canonical documentation to read before reinventing

Entry points only (the deep paths changed over time; re-find them from these): Material Web (`material-components/material-web`, `m3.material.io/develop/web`), Fluent 2 (`fluent2.microsoft.design`, `microsoft/fluentui`), Carbon (`carbondesignsystem.com`, `carbon-design-system/carbon`), Shopify Polaris (`shopify.dev` app-home web components, `Shopify/polaris-react`), Atlassian (`atlassian.design`), Primer (`primer.style`, `primer/css`, `primer/brand`), GOV.UK (`design-system.service.gov.uk`, `alphagov/govuk-frontend`), USWDS (`designsystem.digital.gov`, `uswds/uswds`), Bootstrap (`getbootstrap.com/docs/5.3`), Tailwind (`tailwindcss.com/docs/dark-mode`, the v4 announcement), Radix (`radix-ui.com/themes`), shadcn/ui (`ui.shadcn.com/docs`), MDN for `backdrop-filter`, `prefers-color-scheme`, `prefers-reduced-motion`, grid layout and scroll-driven animations, Apple Human Interface Guidelines (Materials) and the Liquid Glass developer pages for Apple platforms.

## 5. Decision in four lines

1. Does the project already have a system? Inherit it; stop here.
2. Does the brief name or clearly imply one of section 1? Official package, one per project, theme at the root.
3. Is it an aesthetic (section 3)? Honest native build, labelled approximation where it borrows.
4. Neither: derive a direction with [genres-and-themes.md](genres-and-themes.md) section 3.
