# Token exports: names, files, stacks

Read when tokens must land in a real project or another tool: Tailwind (v4 or v3), a design-token pipeline, shadcn-style variables, or a page that must not disturb the project around it. The principle ("the token stylesheet is the source of truth; every other format is a translation; only when asked") and the short prose live in [product-and-design-context-files.md](product-and-design-context-files.md) section 7. This file holds the vocabulary with values and the literal files, so an export is not improvised.

## 1. The vocabulary

Name tokens by role, never by value (`--color-ink`, not `--color-black`). Nothing downstream may use a name the token file does not declare; a page that needs another token declares it first, by role. A reference to an undeclared or invented name (`--page-gutter`, `--dur-fast`, `--font-mono`) is a defect, not a convention: it silently resolves to nothing.

| Family | Names and values |
|---|---|
| Colour (10-12 roles) | `--color-paper`, `-paper-2`, `-paper-3`, `-ink`, `-ink-2`, `-muted`, `-rule` (and `-rule-2` if a second hairline exists), `-accent`, `-accent-ink`, `-focus`, `-error`, `-success`; `-field` under a committed posture; `-accent-2` where a second ink is named |
| Type | `--font-display`, `--font-body`, `--font-outlier`; `--text-xs` to `--text-3xl` on a 1.25 ratio from a 16px body; `--text-display-s`, `--text-display`; roles `--text-section` (`h2`), `--text-title` (`h3`), `--text-lead`; `--tracking-display`. An app screen uses a fixed 1.125-1.2 ratio and small fixed steps |
| Space | `--space-3xs` 2px, `-2xs` 4, `-xs` 8, `-sm` 12, `-md` 16, `-lg` 24, `-xl` 40, `-2xl` 64, `-3xl` 96, `-4xl` 144; `--container`, `--gutter`, `--gap-columns`, `--section-gap-s`, `--section-gap`, `--section-gap-l` |
| Shape | `--radius-card`, `--radius-pill`, `--rule-hair`, `--shadow-card` |
| Motion | `--ease-out`, `--ease-in`, `--ease-in-out`; `--dur-micro` 120ms, `--dur-short` 220ms, `--dur-long` 420ms |
| Layers | `--z-base` 1, `-raised` 10, `-dropdown` 100, `-sticky` 200, `-sticky-nav` 300, `-modal` 400, `-toast` 500, `-tooltip` 600 |

The values here are the source author's taste defaults; a project's own scale wins when it exists. Colour values are OKLCH; convert to hex only when a pipeline cannot read OKLCH, and say the conversion is lossy.

## 2. Placement in a project

Write `tokens.css` and any base element rules beside the entry stylesheet (`src/index.css`, `app/globals.css`, or the folder the owner names). Import them **right after the last `@import`** of that file: CSS drops an `@import` that follows any rule, and the tokens vanish without an error. Where the project already names its tokens (`--background`, a `@theme` block), map the roles onto those names instead of adding a parallel set. Replace an existing token file only when the owner asks for a full takeover.

## 3. Tailwind v4

```css
@import "tailwindcss";
@import "./tokens.css";
@import "./base.css" layer(base);
```

```css
/* tokens.css */
@theme static {
  --color-paper: oklch(96.5% 0.008 50);
  --font-display: "Fraunces", serif;
  --text-lg: 1.25rem;
  --radius-card: 4px;
}
:root { --space-lg: 24px; --dur-short: 220ms; --z-modal: 400; --section-gap: 144px; }
```

- `@theme static` holds every `--color-*`, `--font-*`, `--text-*`, `--tracking-*`, `--radius-*`, `--shadow-*` and `--ease-*` token. Each becomes a utility (`bg-paper`, `text-ink`, `font-display`, `rounded-card`) and, because it is static, stays a plain variable for hand-written CSS. Everything else (space, durations, layers, section gaps) stays in `:root`.
- **Never `--spacing-<name>`.** Tailwind sizes `w-`, `max-w-`, `p-`, `gap-` from that namespace, so `--spacing-xl: 40px` turns `max-w-xl` into 40px. The scale needs no mapping: every step except 2px is a multiple of Tailwind's 4px unit (`--space-lg` is `p-6`, `--space-xl` is `p-10`, `--space-2xl` is `p-16`).
- **Nine names are Tailwind's own:** `--text-xs`, `-sm`, `-lg`, `-xl`, `-2xl`, `-3xl` and the three `--ease-*`. The new values replace Tailwind's, so `text-lg` and `ease-out` change wherever the project uses them.
- **Base rules go in the base layer.** Unlayered, element rules (`a { color: inherit }`, `h1 { max-width: 20ch }`) outrank every utility, because utilities live in a layer.

## 4. Tailwind v3

Keep `tokens.css` as one `:root` block. Put the imports **above** the `@tailwind` directives (below them they are dropped) and import the base rules with `layer(base)` so they land after Preflight and under the utilities. Expose utilities on request through `theme.extend` in the config, each value a `var()` of the token (`colors: { paper: "var(--color-paper)" }`), so the token file stays the one place a value changes.

## 5. Collisions: what to do

| Situation | Action |
|---|---|
| New project, restyle or full redesign | the nine colliding names arrive as the system; say so in the hand-off |
| One new page in a project whose other pages must not move | remove the nine from `@theme`; declare them on that page's root element |
| shadcn-style project (its `accent` is a hover surface, its `muted` a quiet background) | keep your `--color-accent` and `--color-muted` out of its theme block and reach them through `var()`, or rename them there (`--color-signal`, `--color-ink-3`) and say so |
| A project token already holds the role | map to it; do not add a second token for the same role |
| A name used in docs or components is not in section 1 | declare it by role first, or use the existing role |

## 6. DTCG `tokens.json`

For Style Dictionary or Tokens Studio pipelines. Path-based, a `$type` on every token, OKLCH kept as a string. A fluid size exports its maximum; the `clamp()` stays in CSS.

```json
{
  "color": {
    "paper": { "$value": "oklch(96.5% 0.008 50)", "$type": "color" },
    "accent": { "$value": "oklch(62% 0.17 28)", "$type": "color" }
  },
  "font": { "display": { "$value": "General Sans, ui-sans-serif, sans-serif", "$type": "fontFamily" } },
  "space": { "lg": { "$value": "24px", "$type": "dimension" } },
  "duration": { "short": { "$value": "220ms", "$type": "duration" } }
}
```

## 7. shadcn-style variables

shadcn keeps full colour values in its own variables and maps them in `@theme inline`. Point them at the role tokens:

```css
:root {
  --background: var(--color-paper);      --foreground: var(--color-ink);
  --card: var(--color-paper-2);          --card-foreground: var(--color-ink);
  --popover: var(--color-paper-2);       --popover-foreground: var(--color-ink);
  --primary: var(--color-accent);        --primary-foreground: var(--color-accent-ink);
  --secondary: var(--color-paper-3);     --secondary-foreground: var(--color-ink-2);
  --muted: var(--color-paper-2);         --muted-foreground: var(--color-muted);
  --accent: var(--color-paper-3);        --accent-foreground: var(--color-ink);
  --destructive: var(--color-error);
  --border: var(--color-rule);           --input: var(--color-rule);
  --ring: var(--color-focus);            --radius: var(--radius-card);
}
```

## 8. After an export

- The build compiles and a utility resolves (`bg-paper` paints, `max-w-xl` is still 36rem, `text-lg` moved only if section 5 says it should).
- No colour or `font-family` literal remains outside the token block (floor item 1), and contrast is measured on the mapped pairs, not assumed ([render-measurements.md](render-measurements.md) section 2).
- A second colour scheme re-derives the tokens that move ([responsive-dark-and-dataviz.md](responsive-dark-and-dataviz.md) section 2).
- The hand-off names every collision decision, every renamed token and any lossy conversion.
