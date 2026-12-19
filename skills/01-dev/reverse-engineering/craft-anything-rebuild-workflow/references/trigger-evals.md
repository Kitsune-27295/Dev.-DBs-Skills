# Trigger evals: `craft-anything-rebuild-workflow`

Read when editing the description. Not yet scored: the scored run and the paired output eval are described in the build folder's EVALS file and have not been run (no clean-context router run was available while writing).

## Should trigger
1. "Start a Craft Anything rebuild of https://example.com in Clean room mode and keep it to two refinement rounds."
2. "Our Craft Anything run stopped with 'the build still isn't working after 10 checks in a row'. What does that mean and what should I do?"
3. "Why does the Craft Anything UI default to 6 rounds but the rebuild_start MCP tool uses 2?"
4. "What does the 93% in 'Check 3: 93% alike' measure, and why does it say two comparisons are not verified?"
5. "The rebuild of my Unity game keeps failing at the build check. Which toolchain and headless command does Craft Anything use?"
6. "How much can a Craft Anything build cost me on an API key and how does the spend limit reserve money before each request?"
7. "Continue the Craft Anything project in this folder after the app was closed mid-run."
8. "Is the Craft Anything loop actually converging, or is the builder just repeating itself? Which files do I read?"

## Should NOT trigger (near misses)
1. "Install Craft Anything, register its MCP server in Cursor and Codex, and run doctor." -> `craft-anything-setup-and-operation`
2. "Decompile this Windows binary and explain the licensing check." -> a reverse-engineering skill (`reverse-engineer-anything`), not a rebuild loop
3. "Port our Python codebase to Rust and prove the outputs match." -> `codebase-migration-protocol`
4. "Write a Dockerfile for my Next.js site." -> `docker-and-podman`
5. "Set a cost budget and eval loop for our LLM app." -> `ai-evals`
6. "Pixel-compare two screenshots of my own app and fix the CSS differences." -> a visual-parity playbook of `poteto-mode`, not the product loop
7. "Explain how the Claude Code CLI streams JSON and how to drive it headless." -> a headless-agent skill, not this one
