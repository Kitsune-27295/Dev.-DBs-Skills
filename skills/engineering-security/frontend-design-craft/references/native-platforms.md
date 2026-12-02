# Native platforms: iOS, Android and adapting between contexts

Read when the surface is a native app (SwiftUI, UIKit, Jetpack Compose, Android Views, or a cross-platform framework shipping to a phone or tablet), when a web design is being ported to native, or when a native design must move to another device class or platform. The web floor in [floor-and-gates.md](floor-and-gates.md) does **not** apply to native code (it reads markup and CSS); on native the platform's own guidelines are the floor. Sizes below are platform minimums (standards) unless marked as a taste default. The platform rules restate widely published Apple Human Interface Guidelines and Material Design 3 conventions; check the current official guidance when a rule matters.

## 1. How native changes the modes

HIG or Material conformance governs **structure, navigation and interaction in every mode**. Brand expresses only through the layer the platform leaves open: tint and colour roles, type, motion personality, content. A fluent user of the platform must trust the app at once; the tell of failure is "ported from a website" or "an iOS app wearing Android's skin".

## 2. iOS and iPadOS

**Slop test:** would a fluent iPhone user trust this app, or pause at off-spec controls? Default to the platform's components; depart only for a reason the user would thank you for.

- **Layout:** work inside the safe-area insets (nothing under the notch, Dynamic Island, home indicator or rounded corners). System navigation: a tab bar for 2-5 top-level **sections** (never actions), a navigation stack for hierarchy, a sheet for a self-contained task; no custom global nav, no mixed metaphors. **The left-edge swipe back stays alive**: never disable or overlay it. Large titles on top-level screens collapsing to inline on scroll; deep detail screens stay inline.
- **Touch:** 44 x 44 pt minimum for every tappable control with breathing room between targets.
- **Type:** the system text styles (Large Title through Caption) so text follows the user's reading size (Dynamic Type); no hard-coded point sizes; the system face carries UI (body, labels, controls) and a brand face may appear in display moments; 11 pt floor, 17 pt body.
- **Colour and material:** semantic system colours (label, secondary label, background, separator, tint) that adapt to dark mode and increased contrast (raw hex breaks there); dark appearance is first-class and tested; **one tint colour** drives interactive elements and is not decoration; system materials for blur behind bars and sheets, no hand-rolled glass.
- **Components:** use platform controls (switch, segmented control, stepper, pickers, action sheets, alerts, context menus, swipe actions); reinventing them for flavour is the commonest native slop. System symbol icons, baseline-aligned and size-aware; never mix a web icon set. Deliberate modality (a sheet for a focused dismissible task, a full-screen cover for immersion, clear Cancel and Done, swipe-to-dismiss honoured unless data loss needs a guard). Grouped or inset lists for settings-shaped content, not bespoke card stacks.
- **Motion:** system transitions (push slides, sheets rise, dismiss reverses the entrance); custom transitions that fight the navigation model disorient; honour Reduce Motion with a crossfade instead of parallax and large slides.

## 3. Android

**Slop test:** would a fluent Android user trust this app, or trip on off-spec components? Material 3 is the rulebook; theme the brand through it. A Material-everywhere cross-platform app that also ships to iPhone still owes iOS its guarantees on that hardware: safe-area insets, Reduce Motion, edge-swipe back.

- **Layout:** a navigation bar (bottom, 3-5 destinations) on compact width, a navigation rail or drawer on expanded width (never ship a phone bottom bar untouched on a tablet). **System Back always works**: honour the predictive back gesture and the button; never trap or hijack. Edge-to-edge with window insets for status bar, navigation bar, display cutout and keyboard. A top app bar for context; one FAB when the screen has a single primary action (never stack FABs or spend one on a secondary task).
- **Touch:** 48 x 48 dp minimum with at least 8 dp between targets.
- **Type:** the Material type scale roles (display, headline, title, body, label; large, medium, small each); map text to roles, never hand-pick sizes per screen; theme a brand face through the scale; scalable units (sp), never fixed px.
- **Colour:** Material colour roles (primary, on-primary, surface, surface-variant, secondary-container, outline, error) that resolve light, dark and contrast variants (raw hex breaks); dynamic colour from the wallpaper on Android 12+ where it fits, with a static fallback scheme; dark is a first-class scheme, never a quick invert; tonal elevation through surface levels, no arbitrary drop shadows.
- **Components and motion:** use Material components (filled, tonal, outlined and text buttons, FAB, switches, chips, snackbars, bottom sheets, dialogs, bar, rail, drawer); never port iOS controls. Snackbars for transient feedback (actionable when useful), dialogs only for decisions that must interrupt. Motion patterns: container transform, shared axis, fade-through, with standard easing and durations; honour the system's remove-animations setting with a crossfade or instant cut.

## 4. Adapting a native design

The trap is scaling. Rethink the experience for the new context inside the platform conventions above.

1. **Source context:** what was it designed for and what did it assume (phone only, portrait only, one platform's idioms, a website)?
2. **Target context:** which device class (phone, tablet, foldable), orientation, platform and usage posture (one-handed on the go versus two-handed at rest)?
3. **What breaks:** navigation that does not fit, layouts that stretch instead of restructure, gestures or controls that do not exist there.

**Phone to tablet:** restructure, do not stretch. Drive structure from **size classes or window size classes**, never device-model checks. The tab bar stays or becomes a sidebar; the Android bar becomes a rail or drawer. Use the width: split view or master-detail, multi-column grids, popovers where phones used sheets. Multitasking is a size, not an edge case: Split View and multi-window can hand a phone-width window to a tablet, and size-class-driven layout covers both.

**Orientation and foldables:** landscape restructures (side-by-side panes, repositioned controls), never clips or letterboxes; lock orientation only when the task truly demands it, never to dodge a layout bug. Foldables react to posture and hinge through window size classes; test folded, unfolded and tabletop.

**Platform to platform:** translate idioms, never transplant them, and carry only the brand's expressive layer (palette intent, type accent, motion personality) through the target's theming system.

| iOS | Android |
|---|---|
| tab bar | navigation bar, rail or drawer |
| edge-swipe back, back chevron | predictive back gesture and button |
| switch, segmented control, system pickers | Material switch, chips, Material pickers |
| action sheet | bottom sheet or Material dialog |
| system symbols, system face, Dynamic Type | Material symbols, Roboto, sp scaling |
| semantic system colours, materials | Material colour roles, tonal elevation |
| system push and sheet transitions | container transform, shared axis, fade-through |

**Web to native (porting):** reconform, do not reflow. Replace web navigation with the platform's model, HTML-shaped controls with platform controls, hover affordances with touch-first ones, and px type with Dynamic Type or sp. Then hold the result to the full platform section above; the slop test is the acceptance bar.

**Avoid:** a stretched phone layout on a tablet, porting one platform's controls onto the other, hiding core function on smaller devices, locking orientation to dodge a bug, trusting simulators alone.

## 5. Verifying a native build

- **Screenshots come from a simulator, emulator or device, never a browser.** Capture every device class the app ships to (at least one phone and, if tablets are targets, one tablet), per platform on an adaptive app. Say which source produced the evidence.
- **Dark appearance and large text belong in the pass:** flip the appearance and check a large text-size setting (Dynamic Type or system font scale), which catches truncation a fixed layout hides; restore any system setting you changed.
- **Simulators give breadth; gestures, posture, refresh rates and performance need hardware.** Report what stayed untested instead of claiming it.
- **No web detector applies** to native source; an empty web scan is not a clean result. Judge conformance by reading the code and the captures against the platform sections here, and say so.

## 6. Native audit shape

Report-only, from source and captures. Five dimensions scored 0-4 and summed to 20 with the same bands as the web audit in [redesign-and-audit-verbs.md](redesign-and-audit-verbs.md): **accessibility** (missing labels, traits and state announcements; reading and focus order; text scaling defeated by fixed sizes; targets under 44 pt or 48 dp; Reduce Motion ignored; contrast in both appearances); **performance** (slow startup, unvirtualised long lists, main-thread jank in scroll or gesture paths, wasted rendering or recomposition, full-size images decoded for thumbnails, app weight); **appearance and theming** (raw hex instead of semantic or role colours, broken dark appearance, no static fallback for dynamic colour, hand-rolled materials); **platform conformance** (the critical dimension: broken system gestures, inset violations, off-platform navigation, web-shaped controls, mixed icon sets, repeated shortcuts that conflict with the platform; **the verdict comes first: native app or ported website**); **adaptivity** (stretched phone layouts on tablets, orientation breakage, inputs hidden behind the keyboard, multitasking, foldables). Findings carry P0-P3 severity, location, impact, the guideline violated and a recommendation.

## 7. Where native links to the rest of the skill

Native work still needs the mode decision, the brief-wins rule, brand truth and the invented-facts rule ([modes-and-direction.md](modes-and-direction.md)), a sweep with an honest not-verified list ([sweep-and-evidence.md](sweep-and-evidence.md)), and refinement discipline ([refinement-passes.md](refinement-passes.md); motion follows the platform's own reduced-motion behaviour, not the web tooling). In a monorepo, a workspace with native build files inherits no web guidance: give it its own platform record ([product-and-design-context-files.md](product-and-design-context-files.md)).
