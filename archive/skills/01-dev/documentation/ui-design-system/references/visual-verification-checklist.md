# Live Browser Visual Verification Checklist

Read when inspecting rendered web UIs via browser screenshots or DOM probes (`web-design-reviewer` synthesis, own words).

- **Responsive viewports:** check desktop (`1440px`), tablet (`768px`), and mobile (`375px`); assert `document.documentElement.scrollWidth <= window.innerWidth` (zero unintended horizontal overflow).
- **Text & layout clipping:** inspect wrapped navbars, truncated headings, overlapping sticky headers, and z-index occlusion over clickable controls.
- **Media & font loading:** verify images load (`img.complete && img.naturalWidth > 0`), aspect ratios do not distort, and intended webfonts rendered instead of fallback system fonts.
- **Interactive & focus states:** confirm keyboard tab order, visible `:focus-visible` outlines (`>= 3:1` contrast), touch target minimums (`>= 44x44px`), and error/empty-state readability before reporting UI parity.

## Before calling a page clean

- **Valid page first.** Confirm the screenshot shows the page under test: an error page, a login or
  consent wall, or a blank render has no findings and is not a pass. Report it as not checked.
- **Two levels.** Cheap mechanical checks on each edit; the full rendered pass once, at the end.
  Stay silent when clean.
- **Waivers.** Silence one rule in the narrowest scope, with a written reason.
