# watch-pr

- Source: `upstream/pstack/skills/poteto-mode/scripts/watch-pr/` (MIT).
- Copied: `cli.ts`, `github.ts`, `policy.ts`, `render.ts`, `types.ts`.
- Changed: `commander` replaced by `node:util` `parseArgs` (usage messages differ); the Bun launcher and the
  self-installing `bootstrap.ts` replaced by `watch-pr.mjs`, so nothing is downloaded. Tests and fixtures not copied.
- Needs Node 22.18 or newer (type stripping) and an authenticated `gh`; `git remote get-url origin` is the only git
  call. Every forge call is a read: no merge, push, comment or resolve.

## Licence

MIT License

Copyright (c) 2026 Lauren Tan

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
