# Recipes from source, validation and repair

Read in steps 4 and 6 of `SKILL.md`: when a diagram is built from code, a schema, infrastructure files or manifests, and when you must validate or repair a block.

## Contents
- 1. Recipes by source
- 2. Validation ladder
- 3. Repair loop
- 4. Two-pass improvement

## 1. Recipes by source

Read the actual files first, then map. Every node must trace to a file, a config key or a documented fact.

| Request | Read | Draw |
|---|---|---|
| Diagram from code | entry points, imports, public API | a flowchart of modules and calls, or a class diagram for object-oriented code |
| An execution sequence | the call path of one scenario | a sequence diagram, one scenario per diagram |
| Entity relations from a schema | migrations, models, DDL | an ER diagram with keys and exact cardinalities |
| Cloud or CI/CD | infrastructure as code, workflow files | an architecture diagram or a flowchart with a subgraph per environment |
| Containers | Dockerfiles, compose files | services, networks, volumes and ports as an architecture diagram or flowchart |
| System context top-down | repository layout, deployment config | a context diagram, then a container diagram; one level per diagram |
| Dependencies | lockfiles, manifests | a left-to-right flowchart of direct dependencies; mark risky or outdated ones |
| Ownership | owners file, history | a flowchart grouping paths by owner |

Mark an inference in a `%%` comment. If a source is missing, say so instead of filling the gap. Grep every table, route, module and job name before keeping it.

## 2. Validation ladder

Run the strongest available check and report which one ran.

1. **A real parser or renderer.** With Node available, a Mermaid CLI renders a `.mmd` file to an image and exits non-zero with the parse error; use the project's own linter or preview tool if it has one. Installing a renderer is a dependency decision: ask first, or use a throwaway folder. A **parse-only** check needs no browser: in a throwaway folder install `mermaid` and `jsdom`, define `window`, `document` and `navigator` from a jsdom instance as globals, import `mermaid`, and call `await mermaid.parse(text)`; it throws the parser error and returns on success. It is what the official editor extension's validator does too, and it does not draw, so it cannot catch render-time failures (older engines, `<br/>` handling, label markdown).
2. **The live editor or the target viewer** (a Markdown preview, the Obsidian preview) for a block that will live there.
3. **The manual checklist**, stated as "not rendered", never as a parse:
   - the fence is `mermaid` (or a `.mmd` file) and frontmatter comes first;
   - the first keyword is a valid type;
   - brackets, quotes and `subgraph`, `alt`, `loop` blocks are balanced and closed;
   - labels with special characters are quoted; no HTML; no id named `end`;
   - arrow syntax fits the type (`-->` in a flowchart, `->>` in a sequence);
   - no label starts with a number and a period;
   - every inventoried entity and relationship appears;
   - within the size limit of the profile.

For an HTML page, the fence alone draws nothing: load the Mermaid script and render the page in a headless browser to check it.

## 3. Repair loop

Reproduce the parser error, fix the smallest cause, validate again, repeat. The usual suspects: an unquoted label, the reserved `end`, an arrow that does not fit the type, an unbalanced block, frontmatter not first, a beta keyword the renderer does not know, a label read as a Markdown list. A viewer may also report "No diagram type detected" (the first keyword is wrong or frontmatter is not first) or a size or edge limit (see the size limits in the syntax reference). Stop after three attempts.

## 4. Two-pass improvement

Improve in two independent passes with disjoint toolsets (layout never touches class, style or theme; styling never touches structure) and review each against the preservation rules in `SKILL.md`. The official extension asks a model for exactly these two variants and forbids the other pass's tools in each:

- **Layout:** group related nodes in named subgraphs, use semantic shapes for databases, decisions and terminals, set the direction deliberately, and use a layout engine for dense graphs only where it is available.
- **Styling:** keep the same flat structure and add class roles or theme variables by domain.

After each pass, compare node and edge counts with the original; they must match.
