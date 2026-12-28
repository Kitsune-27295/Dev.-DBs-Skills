# Visual companion: when and how to run it

Read when seeing would help the user decide more than reading. A local browser page shows mockups, diagrams and options they can click. Run the scripts in `scripts/`.

## Offer

- Offer it only when the look is the user's to decide: screens and printouts, layouts, flows, visibly different options, diagrams, timelines, maps.
- Offer just in time, at the first visual moment, never upfront. The offer is its own message with nothing else in it: "This might be easier if I show you. Want me to open a browser tab with some mockups?"
- When a playback chunk concerns a look that is theirs to decide and no offer was made yet, send the offer and hold the chunk; once accepted, show the mockup beside its description.
- If declined, stay in text and do not offer again unless they raise it.
- It is a tool, not a mode: decide per question whether seeing beats reading.
- Browser: mockups, architecture diagrams, side-by-side visuals, look and feel, spatial relationships (state machines, entity relations, flowcharts), clickable throwaway prototypes.
- Text: requirements, scope, concepts, trade-off tables, technical decisions. A question about a UI topic is not automatically visual.

## Start

Only after they accept, read [companion-server.md](companion-server.md), then run:

```bash
bash scripts/start-server.sh --project-dir <project-root> --open
```

- `--open` opens the browser on the first screen. `--project-dir` keeps mockups under `.design-companion/`; without it files go to a temporary folder that stop removes. Remind the user to add `.design-companion/` to `.gitignore`.
- Save `url`, `screen_dir` and `state_dir` from the startup JSON; if stdout was not captured, read `<state_dir>/server-info`.
- Share the complete URL including `?key=` even with `--open` (headless and remote setups do not open); never a bare host and port.
- The server must survive across turns. Where the host reaps detached processes, run it in the foreground (`--foreground`) under the host's background execution. It also switches to the foreground under `CODEX_CI`, and `--foreground` or `--background` overrides it. On Windows shells the script does this itself: launch it in the background and read `server-info` afterwards.
- Unreachable because it is remote or in a container: forward the port with a tunnel (SSH or the host's forwarding). The server binds loopback only.

## Loop

1. Before mentioning the URL or writing a screen, confirm `server-info` exists and `server-stopped` does not. If it stopped, restart with the same `--project-dir` and send the new URL: the port is reused but the key is new.
2. Write a new file in `screen_dir` with the file-writing tool, not a heredoc. Semantic names (`layout.html`), never reused; iterations get `-v2`.
3. Give the URL every time, summarise what is on screen, ask them to answer in chat (clicking is optional) and end your turn.
4. Next turn read `state_dir/events` if present and merge it with the reply; the typed reply is primary.
5. If feedback changes the screen, write a new version; move on only when the current step is validated.
6. Going back to text, push a waiting screen ("Continuing in chat") so they do not stare at a settled choice.
7. When done: `bash scripts/stop-server.sh <session-dir>` (the parent of `state_dir`). Project mockups are kept; temporary sessions are deleted.

## Screens

- State the question being decided on each screen.
- Offer 2 to 4 options, with fidelity matched to the question: wireframe for layout, polish for polish.
- Use real content (real images) where placeholders would hide a design problem. Keep mockups about layout and structure, not pixel perfection.
