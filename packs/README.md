# Domain packs

Opt-in skills by domain (ADR 0008). Nothing here is served or installed unless you ask:

```bash
node bin/mcp-server.mjs --packs web,backend    # or DEVDBS_PACKS=all
node bin/cli.mjs install --user --pack documents
```

In Claude Code, install the plugin `dev-dbs-pack-<name>` from this marketplace. What each left-out source became:
[the packs ledger](../docs/packs/ledger.tsv). How often each skill loads:
[trigger evals](../docs/packs/trigger-evals.md). Turn on the packs you use, not all of them.

| Pack | Covers |
|---|---|
| `ai-engineering` | LLM application cost and design, agent harness tooling, machine-learning engineering. |
| `apps` | Apple, Android and cross-platform application work. |
| `backend` | Services, databases, containers and deployment, networking, observability, MCP servers. |
| `business` | Marketing, sales, operations, billing, office work and healthcare compliance. |
| `documents` | Word, spreadsheet, presentation and PDF files, and other deliverables. |
| `knowledge` | Markdown vaults, capture of notes and meetings, maps of a folder. |
| `languages` | Python, Go, Rust, JVM, .NET, C++, Perl, PHP and Ruby. |
| `media` | Video, images and 3D or game assets. |
| `reverse-engineering` | Authorized analysis and rebuilding of software. |
| `science` | Literature research and public scientific databases. |
| `web` | React, Vue, Angular, JavaScript tooling, interface design, motion and web quality. |
| `web3` | Smart contracts, wallets, markets and trading agents. |
| `writing` | Fiction and essay writing. |
