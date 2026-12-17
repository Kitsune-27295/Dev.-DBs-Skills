# Pack synthesis for `make-bot-ui`

Pack portability note on top of the pstack `make-bot-ui` foundation; `SKILL.md` keeps the core webhook-UI rule. Sources: `NOTICE.md`.

## Host portability

`SKILL.md` targets Cursor Automations (`api2.cursor.sh/automations/webhook/<id>`, `Cmd+Shift+I`, `update_state`, `SendToUser` secret card). On other hosts (Antigravity, Claude Code, Codex), keep the same core security invariant (server-side webhook relay + secret never sent to the browser or chat) and map secret prompts and endpoint URLs to the active host's environment/tool primitives.
