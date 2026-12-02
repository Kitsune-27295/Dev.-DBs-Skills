# Obsidian CLI command map

Restated from the Obsidian CLI help page as clipped 2026-12-02 (installer 1.12.7+). Version-sensitive: confirm with `obsidian help` and `obsidian help <command>` on the user's machine. Risk tiers are this skill's classification (R read, A additive, M modifying, X execute or irreversible; see [safety-and-multi-agent.md](safety-and-multi-agent.md)), not Obsidian's. "Active" = the command falls back to the active file when `file=`/`path=` is absent; never rely on it.

## Syntax

- Form: `obsidian [vault=<name|id>] <command> [key=value ...] [flag ...]`. `vault=` must come first.
- Parameter: `key=value`, quote values with spaces. Flag: bare word, boolean (`open`, `overwrite`, `total`, `permanent`).
- `content=` accepts `\n` (newline) and `\t` (tab).
- `file=<name>`: wikilink-style resolution (name only, no extension). `path=<path>`: exact path from vault root, e.g. `folder/note.md`.
- `--copy` on any command copies output to the clipboard.
- `obsidian` alone opens a TUI (autocomplete, history, `Ctrl+R` reverse search; the Help page lists all shortcuts). In the TUI, drop the `obsidian` prefix; `vault:open` works only there.
- Common output switches: `format=json|tsv|csv` (tsv default on many list commands), `total` (count only), `counts`, `verbose`.

## General, vault

| Command | Key parameters | Active | Tier |
|:---|:---|:---|:---|
| `help` | `<command>` | | R |
| `version` | | | R |
| `reload` | reload app window | | M |
| `restart` | restart app | | M |
| `vault` | `info=name\|path\|files\|folders\|size` | | R |
| `vaults` | `total`, `verbose` (paths) | | R |
| `vault:open` | `name=` (TUI only) | | M |

## Files and folders

| Command | Key parameters | Active | Tier |
|:---|:---|:---|:---|
| `file` | `file`/`path`; shows path, name, extension, size, created, modified | yes | R |
| `files` | `folder=`, `ext=`, `total` | | R |
| `folder` | `path=` (required), `info=files\|folders\|size` | | R |
| `folders` | `folder=`, `total` | | R |
| `open` | `file`/`path`, `newtab` | | A |
| `read` | `file`/`path` | yes | R |
| `create` | `name=`, `path=`, `content=`, `template=`, flags `overwrite`, `open`, `newtab`; no args makes "Untitled" | | A (M with `overwrite`) |
| `append` | `file`/`path`, `content=` (required), `heading=`, flag `inline` | yes | A |
| `prepend` | same as `append`; inserts after frontmatter | yes | A |
| `move` | `file`/`path`, `to=` (required: folder or path) | yes | M |
| `rename` | `file`/`path`, `name=` (required; extension kept if omitted) | yes | M |
| `delete` | `file`/`path`, flag `permanent` (skip trash) | yes | M (X with `permanent`) |

`move` and `rename` update internal links only if the vault setting "Automatically update internal links" is on.

## Daily notes, unique notes

| Command | Key parameters | Active | Tier |
|:---|:---|:---|:---|
| `daily` | `paneType=tab\|split\|window` (opens it) | | A |
| `daily:path` | expected path even if not created yet | | R |
| `daily:read` | | | R |
| `daily:append` | `content=` (required), `heading=`, `paneType=`, flags `inline`, `open` | | A |
| `daily:prepend` | same as `daily:append` | | A |
| `unique` | `name=`, `content=`, `paneType=`, flag `open` | | A |

## Search, links, outline

| Command | Key parameters | Active | Tier |
|:---|:---|:---|:---|
| `search` | `query=` (required), `path=<folder>`, `limit=`, `format=text\|json`, flags `total`, `case`; returns file paths | | R |
| `search:context` | same but grep-style `path:line: text` | | R |
| `search:open` | `query=` (opens UI) | | A |
| `backlinks` | `file`/`path`, `counts`, `total`, `format=` | yes | R |
| `links` | `file`/`path`, `total` (outgoing) | yes | R |
| `unresolved` | `total`, `counts`, `verbose` (sources), `format=` | | R |
| `orphans` | `total` (no incoming links) | | R |
| `deadends` | `total` (no outgoing links) | | R |
| `outline` | `file`/`path`, `format=tree\|md\|json`, `total` | yes | R |
| `wordcount` | `file`/`path`, `words`, `characters` | yes | R |

## Properties, tags, aliases, tasks

| Command | Key parameters | Active | Tier |
|:---|:---|:---|:---|
| `properties` | `file`/`path`, `name=`, `sort=count`, `format=yaml\|json\|tsv`, `total`, `counts`, `active` | opt-in | R |
| `property:read` | `name=` (required), `file`/`path` | yes | R |
| `property:set` | `name=`, `value=` (required), `type=text\|list\|number\|checkbox\|date\|datetime`, `file`/`path` | yes | A |
| `property:remove` | `name=` (required), `file`/`path` | yes | M |
| `aliases` | `file`/`path`, `total`, `verbose`, `active` | opt-in | R |
| `tags` | `file`/`path`, `sort=count`, `total`, `counts`, `format=`, `active` | opt-in | R |
| `tag` | `name=` (required), `total`, `verbose` | | R |
| `tasks` | `file`/`path`, `status="<char>"`, flags `total`, `done`, `todo`, `verbose`, `format=`, `active`, `daily` | opt-in | R |
| `task` | `ref=<path:line>` or `file`/`path` + `line=`, `status="<char>"`, flags `toggle`, `done`, `todo`, `daily` | | A |

Quote special status characters, e.g. `tasks 'status=?'`.

## Templates, Bases, bookmarks

| Command | Key parameters | Active | Tier |
|:---|:---|:---|:---|
| `templates` | `total` | | R |
| `template:read` | `name=` (required), `title=`, flag `resolve` (fills date/time/title variables) | | R |
| `template:insert` | `name=` (required); inserts into the active file | yes | M |
| `bases` | list `.base` files | | R |
| `base:views` | views of the current base | yes | R |
| `base:query` | `file`/`path`, `view=`, `format=json\|csv\|tsv\|md\|paths` (default json) | | R |
| `base:create` | `file`/`path`, `view=`, `name=`, `content=`, flags `open`, `newtab`; defaults to the active base view | yes | A |
| `bookmarks` | `total`, `verbose`, `format=` | | R |
| `bookmark` | `file=`, `subpath=`, `folder=`, `search=`, `url=`, `title=` | | A |

## History and Sync (undo path)

| Command | Key parameters | Active | Tier |
|:---|:---|:---|:---|
| `diff` | `file`/`path`, `from=`, `to=` (versions numbered newest to oldest), `filter=local\|sync`; no args lists versions | yes | R |
| `history` | `file`/`path`; File recovery versions only | yes | R |
| `history:list` | files that have local history | | R |
| `history:read` | `file`/`path`, `version=` (default 1) | | R |
| `history:restore` | `file`/`path`, `version=` (required) | | M |
| `history:open` | `file`/`path` | | A |
| `sync` | flag `on` (resume) or `off` (pause) | | M |
| `sync:status` | status and usage | | R |
| `sync:history` | `file`/`path`, `total` | yes | R |
| `sync:read` | `file`/`path`, `version=` (required) | yes | R |
| `sync:restore` | `file`/`path`, `version=` (required) | yes | M |
| `sync:open` | `file`/`path` | yes | A |
| `sync:deleted` | `total` | | R |

These control Sync inside the running app. Syncing without the desktop app is Obsidian Headless, a different tool.

## Plugins, themes, snippets, palette

| Command | Key parameters | Tier |
|:---|:---|:---|
| `plugins`, `plugins:enabled` | `filter=core\|community`, `versions`, `format=` | R |
| `plugin` | `id=` (required) info | R |
| `plugins:restrict` | flags `on`/`off` (restricted mode); bare form checks | R to read, X to turn off |
| `plugin:enable`, `plugin:disable` | `id=` (required), `filter=core\|community` | M |
| `plugin:install` | `id=` (required), flag `enable` | X (third-party code) |
| `plugin:uninstall` | `id=` (required) | X |
| `plugin:reload` | `id=` (required; for developers) | M |
| `themes`, `theme`, `snippets`, `snippets:enabled` | `versions`, `name=` | R |
| `theme:set` | `name=` (required; empty = default) | M |
| `theme:install` | `name=` (required), flag `enable` | X |
| `theme:uninstall` | `name=` | M |
| `snippet:enable`, `snippet:disable` | `name=` (required) | M |
| `commands` | `filter=<id prefix>` (list command IDs, includes plugin commands) | R |
| `command` | `id=` (required; executes any registered command) | X |
| `hotkeys`, `hotkey` | `id=`, `total`, `verbose`, `format=` | R |

## Publish

| Command | Key parameters | Active | Tier |
|:---|:---|:---|:---|
| `publish:site` | slug and URL | | R |
| `publish:list` | `total` | | R |
| `publish:status` | `total`, `new`, `changed`, `deleted` | | R |
| `publish:add` | `file`/`path`, flag `changed` (all changed) | yes | M (makes content public) |
| `publish:remove` | `file`/`path` | yes | M |
| `publish:open` | `file`/`path` | yes | A |

## Workspace, misc

| Command | Key parameters | Tier |
|:---|:---|:---|
| `workspace` | `ids` | R |
| `workspaces` | `total` | R |
| `workspace:save` | `name=` | A |
| `workspace:load` | `name=` (required) | M |
| `workspace:delete` | `name=` (required) | M |
| `tabs`, `recents` | `ids`, `total` | R |
| `tab:open` | `group=`, `file=`, `view=` | A |
| `random`, `random:read` | `folder=`, `newtab` (read returns path too) | A / R |
| `web` | `url=` (required), `newtab`; opens a URL in the in-app web viewer | X (untrusted URL) |

## Developer commands

Meant for plugin and theme development. `eval` and `dev:cdp` execute arbitrary code in the app; the rest inspect app state but can reveal note text on screen or in the DOM.

| Command | Key parameters | Tier |
|:---|:---|:---|
| `devtools` | toggle Electron dev tools | X |
| `dev:debug` | `on`/`off` attach or detach Chrome DevTools Protocol debugger | X |
| `dev:cdp` | `method=` (required), `params=<json>` | X |
| `eval` | `code=` (required JavaScript); returns result | X |
| `dev:errors` | flag `clear` | R (clear: A) |
| `dev:console` | `limit=` (default 50), `level=log\|warn\|error\|info\|debug`, `clear` | R |
| `dev:screenshot` | `path=<filename>`; returns base64 PNG | R (may capture note content) |
| `dev:css` | `selector=` (required), `prop=` | R |
| `dev:dom` | `selector=` (required), `attr=`, `css=`, flags `total`, `text`, `inner`, `all` | R |
| `dev:mobile` | `on`/`off` mobile emulation | A |

## Install and troubleshooting facts

- Needs installer 1.12.7+. Enable **Command line interface** in the app settings and accept the PATH registration; after an app update from an older version, switch the setting off and on again. Restart the terminal after registering.
- The app must be running; the first command launches it.
- Windows: an `Obsidian.com` redirector (in the folder holding `Obsidian.exe`) wires stdin/stdout because Obsidian is a GUI app. macOS: registration symlinks `/usr/local/bin/obsidian` (asks for admin rights). Linux: registration copies the binary to `~/.local/bin/obsidian`; that folder must be on `PATH`.
