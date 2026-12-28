# Companion server: screens, events and behavior

Read after the user accepts the companion, before starting it, and again when changing its scripts.

## Writing screens

- A file starting with a doctype or `<html` is served as is; anything else is wrapped in the frame. Write fragments; write full documents only when you need full control.
- Choices: `<div class="options">` of `<div class="option" data-choice="a" onclick="toggleSelect(this)">` holding `.letter` and `.content`. Visual designs: `.cards` > `.card` > `.card-image` and `.card-body`.
- Single select by default; add `data-multiselect` on the container for several.
- Other classes: `.mockup` (`.mockup-header`, `.mockup-body`), `.split` (stacks under 700px), `.pros-cons` (`.pros`, `.cons`), `.placeholder`, `.mock-nav`, `.mock-sidebar`, `.mock-content`, `.mock-button`, `.mock-input`, `.subtitle`, `.section`, `.label`.
- `.card-image` stacks mock parts vertically so they do not clip and centers a direct `img` or `svg`.
- The frame has a fixed header with connection status, a scrolling content area, light or dark by OS setting and a visible focus outline.
- Full documents get the helper too: `window.companion.send(event)` and `window.companion.choice(value)`.

## Events

- `state_dir/events` holds one JSON object per line (`type`, `choice`, `text`, `id`, `timestamp`), cleared when a new screen appears.
- The last choice is the likely selection; the click sequence may show hesitation worth asking about. No file means no browser interaction.

## Behavior to preserve

- Zero dependencies; own WebSocket framing: unmasked client frames rejected, payload capped at 10 MB before allocation, connection closed on a decode error.
- Loopback bind; a new key each start, compared in constant time, accepted as `?key=` or cookie, and a wrong query key is refused even with a valid cookie.
- `Host` must name loopback, a sent `Origin` must match, the WebSocket requires one. Headers: no-referrer, no-store, frame denial, same-origin resources.
- The first keyed load stores the key in sessionStorage and redirects to `/`; the cookie is HttpOnly, SameSite=Strict, named per port. A refused request gets a 403 page asking for the full URL.
- Serves the newest non-dot `.html` by modification time; `/files/<basename>` only, typed by extension; symlinks, hard links, dotfiles and non-regular files are refused.
- Fragments are inserted by a replacer function, so `$` sequences stay literal.
- Only events with a choice are saved; unparseable messages are ignored.
- Port: `COMPANION_PORT`, else the project's last port (1024-65535), else random; busy means one random fallback, not recorded.
- `--open` opens once, on the first screen, when no client is connected, through `execFile` with arguments (no shell; `rundll32` on Windows and WSL), skipped when headless.
- New and updated screens are told apart by a known-files set, debounced 100 ms, and reload the page.
- Exits after 4 h without authorized activity (`--idle-timeout-minutes`, a positive integer) or when the owning process dies; an owner already dead at start disables that watch. The owner is the grandparent of the start script; on Windows shells none is watched, because Node cannot see their process ids.
- Shutdown writes `server-stopped` with a reason, removes `server-info` and destroys sockets. Session files are owner-only (umask 077, `server-info` mode 600).
- The page reconnects with backoff from 500 ms to 30 s, shows its status, queues clicks while offline and after 15 s shows a paused overlay. The overlay asks for a restart and the new link, because the key is per run.
- Non-native choices get `role=button`, `tabindex`, `aria-pressed` and Enter or Space activation, which ignores key repeat, Alt, Ctrl or Meta, and keys typed inside native controls or editable content.
- Start reports errors as JSON and rejects unknown arguments or missing values; in background mode it waits 5 s for startup and checks the process is still alive about 2 s later, else suggests foreground. Each start has its own folder and random instance id.
- Stop signals only a process carrying that instance id, waits about 2 s, then forces it, exits 1 if it is still alive, and deletes the pid, id and log files (the log holds the key).
