# Accessibility attribute mapping: web, iOS, Android

Read when the screen under audit is a native or hybrid app, or when a finding on one platform needs the equivalent fix on another. Own summary of common practice; check the platform's current documentation before quoting an attribute as required. Not exercised on devices in this pass.

| Need | Web | iOS (UIKit / SwiftUI) | Android (Views / Compose) |
|---|---|---|---|
| Accessible name | visible text, `aria-label`, `aria-labelledby`, `alt` | `accessibilityLabel` / `.accessibilityLabel` | `contentDescription` / `semantics { contentDescription }` |
| Extra hint or description | `aria-describedby` | `accessibilityHint` | `stateDescription`, tooltip text |
| Role | native element, then `role` | `accessibilityTraits` (button, header, link) | `roleDescription`, `Role` in semantics |
| State (checked, expanded, selected) | `aria-checked`, `aria-expanded`, `aria-selected` | `accessibilityValue`, traits such as selected | `stateDescription`, toggleable semantics |
| Heading structure | `h1` to `h6` | header trait | `heading()` semantics / accessibility heading flag |
| Group or hide from assistive tech | `aria-hidden`, `inert` | `accessibilityElementsHidden`, `shouldGroupAccessibilityChildren` | `importantForAccessibility`, `clearAndSetSemantics` |
| Reading and focus order | DOM order, `tabindex` | `accessibilityElements` order | `accessibilityTraversalBefore/After`, traversal index in Compose |
| Live announcement | `aria-live`, `role="status"` | accessibility notification (announcement) | live region, `announceForAccessibility` |
| Minimum target | 24 CSS px (2.5.8) | 44 pt platform guidance | 48 dp platform guidance |
| Text scaling | browser zoom, `rem` | Dynamic Type | `sp` units, font scale setting |

Audit use: for each platform finding record the attribute you read (or "not exposed"), the tool that showed it (browser accessibility tree, Accessibility Inspector, Accessibility Scanner or Layout Inspector), and the assistive technology tried (or "none"). The platform sizes are platform design guidance, stricter than the WCAG minimum; report which one you measured against.
