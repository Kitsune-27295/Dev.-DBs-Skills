# Slides as a web page

Default: one self-contained HTML file with inline CSS and script; an `assets/` folder only for supplied images.
Web fonts and CDNs make it depend on a network: say so, or embed permitted files.

## Every slide fits one screen

```css
.slide { width: 100vw; height: 100vh; height: 100dvh; overflow: hidden; }
h1     { font-size: clamp(1.5rem, 5vw, 4rem); }
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after { animation-duration: 0.01ms !important; transition-duration: 0.01ms !important; }
}
```

- Scale type and spacing with `clamp()`; add short-height breakpoints; split a crowded slide instead of
  scrolling inside it or shrinking text.
- A negated function such as `-clamp(1rem, 2vw, 3rem)` is invalid and silently dropped; write
  `calc(-1 * clamp(1rem, 2vw, 3rem))`.
- Navigation by keyboard, touch and wheel, with a position indicator. Reveal effects must not leave content
  invisible without script or when printing.
- If the page has in-browser editing and saving, strip `contenteditable` and edit-mode classes before saving.
- Check at 1920x1080, 1280x720, 768x1024, 375x667 and 667x375.
- When the user cannot name a style, show two or three one-slide previews, then delete the unused ones.

## Converting a .pptx

Extract in slide order: titles, text, tables, images, notes. Grouped shapes, charts and SmartArt are easily lost;
list anything not carried over.

## Export to PDF

Screenshot each slide with a headless browser, or print with `@page { size: 1920px 1080px; margin: 0 }`. Force
reveal elements visible first; animations do not survive. If a local server is needed, bind it to `127.0.0.1`
and refuse paths that resolve outside the deck folder. Installing a browser or package needs permission.
