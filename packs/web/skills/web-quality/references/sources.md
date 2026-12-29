# Sources

Rewritten by task; no paragraph was copied. Read on 2026-12-28.

| Source | Contributed | Licence |
|---|---|---|
| `archive/skills/01-dev/web-quality/best-practices` (SKILL.md, SECURITY.md, UPSTREAM.md, LICENSE.txt) | headers, CSP, SRI, sanitising, basics. Corrected: Permissions-Policy in `meta`, `structuredClone` dropping functions | MIT |
| `archive/.../web-quality/performance` (SKILL.md, MEASUREMENT.md, RUM.md, UPSTREAM.md, LICENSE.txt) | field versus lab, repeatable runs, fixes, RUM privacy. Not adopted: generic budget table, support percentages | MIT |
| `archive/.../web-quality/seo` (SKILL.md, STRUCTURED-DATA.md, UPSTREAM.md, LICENSE.txt) | crawl and index checks, crawler controls. Corrected: paginated canonical to page 1, FAQ rich results | MIT |
| `upstream/chrome-devtools-mcp/skills/chrome-devtools-cli` (SKILL.md, four references) | CLI commands, timeouts, emulation reset | BSD-3-Clause |
| `upstream/chrome-devtools-mcp/skills/cookie-debugging` | HttpOnly, isolated context, consent flow | BSD-3-Clause |
| `upstream/chrome-devtools-mcp/skills/inspect-in-devtools` | DevTools comment behaviour. Not adopted: automatic background watcher | BSD-3-Clause |
| `upstream/chrome-devtools-mcp/skills/memory-leak-debugging` (SKILL.md, common-leaks.md) | snapshot method, leak causes | BSD-3-Clause |
| `upstream/chrome-devtools-mcp/skills/troubleshooting` | connection diagnosis | BSD-3-Clause |
| `upstream/ecc/skills/seo` | one intent per URL, audit output shape | MIT |

Checked against: https://web.dev/articles/vitals, Google Search Central (sitemaps, noindex, localized versions, documentation updates for FAQ), the `ChromeDevTools/chrome-devtools-mcp` README and tool reference, https://privacysandbox.com (third-party cookie plans). Snippets and commands were run later (below).

## Executed 2026-12-29

`mcr.microsoft.com/playwright:v1.58.2-noble`: the CSP header in Chromium (nonce script ran, other blocked),
`curl -sSI`, `web-vitals` 6.2.3 (LCP, INP, CLS beacons), and each `chrome-devtools` command of the CLI block
(chrome-devtools-mcp 1.17.0, Chrome 159). Page ids and the `--memoryDebugging` default were corrected.
Not run: `npm audit fix`, DevTools comments, auto-connect.
