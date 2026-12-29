# Chrome DevTools MCP and CLI

`chrome-devtools-mcp` as of 2026-12; tool names and flags change, so check `--help` or current docs. Page tools take a `pageId` from `list_pages` or `new_page`.

## Privacy defaults

- Usage statistics are on by default: `--no-usage-statistics` to opt out.
- Performance tools may send trace URLs to the CrUX API: `--no-performance-crux`, especially for private or internal URLs.

## Flags that unlock tools

| Flag | Tools |
|---|---|
| `--memoryDebugging` | heap snapshot analysis (capture alone works without) |
| `--categoryNetworkMocks` | `mock_network`, `remove_network_mock` |
| `--categoryExtensions`, `--categoryPwa` | extension and installed-app tools |
| `--experimentalVision` | `click_at` |

The `chrome-devtools` CLI has `--memoryDebugging` on by default; the MCP server does not.

`--slim` leaves only navigation, script evaluation and screenshots. A client in read-only or plan mode hides state-changing tools.

## CLI

With the user's agreement: `npm i -g chrome-devtools-mcp`, which provides `chrome-devtools`. A background daemon starts on first use; `chrome-devtools stop` ends it.

```bash
chrome-devtools new_page "https://example.com"
chrome-devtools take_snapshot 2                  # 2 = the id new_page printed; lists element uids
chrome-devtools click 2 "2_1"                    # a uid from that snapshot
chrome-devtools list_console_messages 2 --types error
chrome-devtools list_network_requests 2 --resourceTypes fetch
chrome-devtools performance_start_trace 2 --reload true --autoStop true
chrome-devtools performance_analyze_insight 2 "NAVIGATION_0" "LCPBreakdown"
chrome-devtools lighthouse_audit 2 --mode snapshot --outputDirPath ./out
```

- Calls time out after 180s; `--rpc-timeout=5m` raises it.
- `emulate` replaces all earlier emulation settings: pass viewport, network and CPU together.
- Save large traces and reports to files and read only the failing parts.
- Network mocks disable the HTTP cache and intercept every request (they distort measurements) and service workers can bypass them. Remove them afterwards.

## Connection failures

1. Read the MCP client's config (flag typos, missing env).
2. `Could not find DevToolsActivePort` (auto-connect): confirm that Chrome channel is running and remote debugging is enabled at `chrome://inspect/#remote-debugging`, then retry `list_pages` only. Auto-connect needs a recent Chrome (144 or later).
3. Sandboxed client: run Chrome separately and connect with `--browserUrl`. A debugging port gives full control of that browser to any local process, so use a separate profile and close it.
4. Add `--logFile` and read the project's troubleshooting page.

## DevTools comments

Newer Chrome (159 or later) lets the user leave comments on elements or requests in an opened DevTools window (`open_devtools`, `reveal_in_devtools`, `get_devtools_comments`, `resolve_devtools_comment`), in headed mode. Each thread is returned once, and resolving also replies: resolve only when answered.
