# Performance fixes

## LCP

Split it first: server response, delay before the resource is requested, download, render delay. Fix the largest part.

- TTFB above about 800ms: caching, CDN, slow backend or redirects.
- Late discovery: put the image in the HTML (`img`, not CSS background or script), `fetchpriority="high"`, never `loading="lazy"`. Preload only what the trace shows as late, with matching `crossorigin` for fonts and `imagesrcset` for responsive images.
- Download: modern format (AVIF, WebP with fallback), `srcset` and `sizes` matching the displayed width.
- Render delay: blocking CSS and scripts (`defer`, `type="module"`), client-only rendering, font wait (`font-display: swap` or `optional`).

## INP

Find the slow interaction first (field attribution or a recorded click). Break long tasks and yield, give visual feedback before heavy work, move computation to a worker, render fewer nodes (virtualise, `content-visibility`), avoid read-write-read layout loops, trim third-party code on that path.

## CLS

`width` and `height` or `aspect-ratio` on media, reserved space for ads, embeds and banners, no content inserted above what is being read, font fallback with adjusted metrics.

## Weight and caching

- Keep the project's budget; if none, set one from a measured baseline rather than a generic table.
- Hashed assets: `Cache-Control: public, max-age=31536000, immutable`. HTML: `no-cache`. Personalised responses: `private`, or `no-store` for sensitive data; a shared cache must never serve one user's page to another.
- A cache-first service worker without versioning serves stale files indefinitely; do not cache errors.
- Speculation rules (prerender) spend bandwidth and run page code early: exclude logout, cart and other side-effect URLs, and gate analytics.
- Third parties: remove, then defer, then load on interaction (a facade), each with a measured before and after.

## Real-user monitoring

Only when asked: it collects data about people. Reuse the existing pipeline and consent rules; a new vendor or endpoint needs approval.

```js
import { onCLS, onINP, onLCP } from "web-vitals";
const send = (m) => navigator.sendBeacon("/rum", JSON.stringify({
  name: m.name, value: m.value, id: m.id, path: "/route/:template", release: "v1" }));
onCLS(send); onINP(send); onLCP(send);
```

Send route templates, no query strings or typed text. Report p75 with sample count and window; averages hide the slow tail. Record the sampling rate.
