# Type, colour and shape: defaults to question, and locks

Read when choosing type or palette for a marketing page or portfolio, when a page feels like the model's default (serif "because creative", beige and brass "because premium", purple glow), or when sections drift apart (a stray accent, a flipped theme, mixed radii). All values are **taste defaults** unless marked; a pinned brief or brand overrides them, recorded as a brief override ([floor-and-gates.md](floor-and-gates.md) tiers). The pack's face lists and spent-look rules are in [genres-and-themes.md](genres-and-themes.md) sections 3 and 4; this file adds only what they lack.

## 1. Type

| Element | Default (Tailwind-style shorthand, translate to your stack) | Note |
|---|---|---|
| Display or headline | `text-4xl md:text-6xl`, tight tracking, leading near 1 | hierarchy through weight and colour, not raw size; a screaming oversized H1 is a tell |
| Body | base size, muted but contrast-passing colour, relaxed leading, `max-w-[65ch]` | pack floor item 17 owns the numbers |
| Sans choice | pick a brand-appropriate face before Inter (candidates named in the source: Geist, Outfit, Cabinet Grotesk, Satoshi) | Inter is fine when the brief asks for neutral or Linear-like, or for a public-sector or accessibility-first site |
| Pairings worth knowing | Geist with Geist Mono; Satoshi with JetBrains Mono; Cabinet Grotesk with Inter Tight; GT America with IBM Plex Mono | taste suggestions, check licences (pack: free faces unless the owner confirmed a licence) |

**Serif discipline.** "Creative, premium, editorial" is not a reason to reach for a serif; the model's reflex "creative brief means serif" is among the most repeated generated-page tells. A serif is acceptable only when (a) the brief literally names one, or (b) the register is genuinely editorial, luxury, publication, manuscript, heritage or vintage **and** you can say why this serif fits this brand. Otherwise use a sans display face; sans is the default the way black is in fashion. Treat Fraunces and Instrument Serif as spent defaults (the pack lists them as "saturated"). If a serif is justified, rotate: do not reuse the previous project's serif. The source's rotation pool, for reference only: PP Editorial New, GT Sectra Display, Reckless Neue, Tiempos Headline, Recoleta, Cormorant Garamond, Playfair Display, EB Garamond, Canela, Domaine Display, Saol Display, ITC Galliard (check licences and whether the pack's "saturated" list already flags them).

**Emphasis stays in one family.** To stress a word inside a headline, use italic or bold of the same face. Injecting a serif word into a sans headline (or the reverse) is the amateur move. (Pack floor item 15 goes further: no lone styled word in a heading unless the brief pins it.)

**Italic descender clearance (mandatory when italic display is used).** A line height of exactly 1 clips the descenders of `y g j p q` in italic display words. Use at least 1.1 and reserve a little bottom padding on the wrapper. Audit every italic word in a display headline before shipping.

## 2. Colour

- One accent, below about 80% saturation by default, on a neutral base (zinc, slate or stone families, tinted toward the anchor hue per floor item 13). Singular high-contrast accents beat gradients: emerald, electric blue, deep rose, burnt orange are the source's examples.
- **Purple is allowed when the brand or brief asks for it**: execute with intent (a harmonised palette, restrained gradients). The failure is the automatic purple glow, not purple.
- **One palette per project:** do not drift between warm and cool greys.
- **Colour consistency lock (mandatory).** Once an accent is chosen it is used on the whole page. A warm-grey site does not get a blue CTA in section seven; a rose site does not get a teal status badge in the footer. Pick one, then audit every component for strays before shipping.

### 2.1 The premium-consumer palette trap

For cookware, wellness, artisan, luxury, heritage and direct-to-consumer home goods, the model's default is warm paper plus brass, clay, oxblood or ochre plus espresso text. Concretely flagged families (starting points for a literal search, not a closed list):

| Role | Flagged hex values |
|---|---|
| Backgrounds (cream, bone, chalk, warm paper) | `#f5f1ea`, `#f7f5f1`, `#fbf8f1`, `#efeae0`, `#ece6db`, `#faf7f1`, `#e8dfcb` |
| Accents (brass, clay, oxblood, ochre) | `#b08947`, `#b6553a`, `#9a2436`, `#9c6e2a`, `#bc7c3a`, `#7d5621` |
| Text (espresso, warm near-black) | `#1a1714`, `#1a1814`, `#1b1814` |

Alternatives to rotate through (taste suggestions): cold luxury (silver-grey, chrome, smoke); forest (deep green, bone, amber); true off-black with warm tan and sharp contrast; cobalt with one cream neutral; terracotta against slate; olive with brick and paper; monochrome off-white and off-black with one saturated pop. **Rotation rule:** if the previous premium-consumer build used the beige-and-brass family, this one uses another. **Override:** the family is fine when the brand brief names those colours, or the identity is truly vintage or warm-craft and you can explain the fit. Reaching for it because the category is cookware is the failure. This sharpens the pack's "cream paper, serif, clay accent" spent-look entry, which carries no hex list.

## 3. Shape and surface locks

- **Shape consistency lock (mandatory).** One corner-radius system per page: all sharp, all soft (about 12-16 px) or pill for interactive. A mixed system is legal only with a written rule followed everywhere ("buttons are pills, cards 16 px, inputs 8 px"). Round buttons in a square layout, or square cards on a pill-button page, are broken. Pack rule "one radius per nesting level" is the stricter local form ([SKILL.md](../SKILL.md) section 5).
- **Cards only when elevation carries hierarchy.** Otherwise group with a top rule, row dividers or negative space. Above density 7 generic cards are out; metrics breathe in plain layout ([taste-dials-and-presets.md](taste-dials-and-presets.md)).
- **Shadows tinted to the background hue**, never pure-black drop shadows on a light ground (pack floor item 21 owns the offset and blur rules).
- **Page theme lock.** The page has one theme. If it is dark, every section is dark: no warm-paper section sandwiched between dark ones. The one exception: a deliberate "colour block story" or one full theme switch on scroll with a strong transition, once per page. Tints inside one theme family (`zinc-950` beside `zinc-900`) are fine; flipping to `amber-50` mid-page is broken. With a themed system (Radix Themes, shadcn), set the theme once at the layout root and let no section override it.

## 4. Quick checks

- [ ] A serif, if present, is justified and different from the last project's; Fraunces and Instrument Serif not used unless the brand names them.
- [ ] Italic display words with descenders have clearance.
- [ ] Palette is not the beige-brass-espresso family for a premium-consumer brief (or the override is recorded).
- [ ] One accent used identically across all sections; no stray hue in a footer badge.
- [ ] One radius system; one theme for the whole page.
