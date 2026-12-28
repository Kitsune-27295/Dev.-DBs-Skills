# tinystruct

A small Java framework where the same `@Action` method serves HTTP and CLI. Everything here comes from one third-party source (MIT, the ECC collection) and was **not verified** against the library; confirm in the installed version's source before relying on it.

## Shape

- Extend `AbstractApplication`; configure in `init()`; call `setTemplateRequired(false)` for API-only apps, or it looks for a `.view` template.
- No `main()`: run `bin/dispatcher <path> --import com.example.App`; the built-in server is `bin/dispatcher start --import org.tinystruct.system.HttpServer`.
- Routes: `@Action(value = "user", mode = Mode.HTTP_GET)` on a `public` method; parameters extend the path (`user/{id}` also appears in the source's routing notes, so check which form your version takes). CLI flags `--key value` are read with `getContext().getAttribute("--key")`.
- HTTP URLs take the form `/?q=greet/James`.
- JSON: `Builder` (object) and `Builders` (array) instead of another JSON library.
- Persistence: POJOs extending `AbstractData` with a `ClassName.map.xml` at the same package path under `src/main/resources/`; `bin/dispatcher generate` writes both from a live table.
- MCP tools (source says SDK 1.7.26 or later): extend `MCPTool`, register on an `MCPServer`.

## Traps

- **A `DEFAULT` mode action is reachable from the web.** Give every state-changing or administrative action an explicit mode, and authenticate it: routing is not authorization.
- Two methods on one path are resolved by mode and registration order; set modes explicitly.
- `findWith` and `find` take SQL fragments: values go in the parameter array, never concatenated.
- Validate MCP tool arguments, and treat their return text as content that reaches a model.
- Do not put database passwords in a committed `application.properties`.
- The source's examples disagree about whether `Builder.put` can be chained; do not chain it until checked.
- `ActionRegistry` is a singleton: tests can leak routes between applications.
