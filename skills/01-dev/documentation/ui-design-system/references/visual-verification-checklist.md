# Live Browser Visual Verification Checklist

Read when inspecting rendered web UIs via browser screenshots or DOM probes (`web-design-reviewer` synthesis, own words).

- **Responsive viewports:** check desktop (`1440px`), tablet (`768px`), and mobile (`375px`); assert `document.documentElement.scrollWidth <= window.innerWidth` (zero unintended horizontal overflow).
- **Text & layout clipping:** inspect wrapped navbars, truncated headings, overlapping sticky headers, and z-index occlusion over clickable controls.
- **Media & font loading:** verify images load (`img.complete && img.naturalWidth > 0`), aspect ratios do not distort, and intended webfonts rendered instead of fallback system fonts.
- **Interactive & focus states:** confirm keyboard tab order, visible `:focus-visible` outlines (`>= 3:1` contrast), touch target minimums (`>= 44x44px`), and error/empty-state readability before reporting UI parity.
