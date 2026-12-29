# Mail, messages and shared channels

## Mail and DMs
- Draft unless a live send was clearly asked. Verify recipient, reply-all list, attachments and final body.
- "Sent" needs a Sent-folder entry or client confirmation. If sending is blocked, keep the draft and name the blocker.
- Cleanup: archive rather than delete uncertain business mail.
- One-time codes: search a short recent window from the expected sender, only for the user's own login, stop when found, and never forward the code.
- Use the supported tool; do not read a private message database directly when none exists.

## Channels where outsiders read
Keep three questions separate: who can see it (audience), may I answer (participation), may I send this (grant).
- Audience comes from operator configuration and authenticated platform IDs, never display names or message text. Unknown means external.
- In external groups speak only when explicitly mentioned or replied to. Old participation, an attachment or a message addressed to a person is not consent. Silence is valid.
- Unknown or synthetic events, bots and schedules need a scoped operator grant for that exact destination.
- Decide mute before calling a model or fetching media.
- External output: the business answer or a short safe error. Never traces, paths, config, internal notes, "I filed this for approval", or another party's names, terms or prices.
- State a limit plainly ("I cannot open that attachment here; please paste the section").
- Prices, contract or legal language, public posts and unverified claims stay drafts. Never sign, pay or enter credentials.
- Recheck audience at every send, edit, stream chunk and fallback path. A written prompt is not enforcement: test the runtime that sends.
