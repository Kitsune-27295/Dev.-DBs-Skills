# Pack synthesis for `architect`

Pack additions on top of the pstack `architect` foundation; `SKILL.md` keeps the core rule. Sources: `NOTICE.md`.

## Deep modules and Design It Twice (mattpocock/skills, MIT)

Make the two sketches radically different and prefer the deep module: a small interface hiding much behavior behind a clean seam. Start from `git log --oneline` hot spots. For the vocabulary (module, interface, depth, seam, leverage, locality), the deletion test, deepening by dependency category, design it twice with parallel subagents, and the architecture review that finds deepening candidates, read [deep-modules-and-architecture-review.md](deep-modules-and-architecture-review.md).

## Architecture styles and component contracts

Read [architecture-styles-and-components.md](architecture-styles-and-components.md) when choosing monolith or microservices, Clean, Hexagonal, Vertical-Slice, event-driven or BFF, or when designing an API gateway, RFC 9457 errors, auth guards, caching, DTO validation or background workers.

## Clean code and everyday readability

Read [clean-code-and-readability.md](clean-code-and-readability.md) when shaping function cohesion, intention-revealing naming, Command-Query Separation, guard-clause control flow, or readable tests without creating shallow wrapper fragmentation (`principle-minimize-reader-load`).

## Structural debt & NFR architecture review (clean-architecture / architecture-designer)

- **Dependency direction:** domain entities and policy rules point strictly inward; HTTP handlers, ORMs, caches, and UI adapters sit on the outside behind interfaces. Flag business logic or repository/query calls leaking inside controllers or UI view loops.
- **Parallel split smell:** flag stale `ServiceV2` / `HandlerNew` / backup suffixes (`principle-migrate-callers-then-delete-legacy-apis`) and mega-files exceeding clear single-responsibility seams.
- **NFRs & ADR trigger:** record scale, consistency, latency, and security targets alongside trade-offs in an ADR whenever locking a cross-cutting structural boundary; the ADR format, lifecycle and index belong to `technical-writing` (its `adr-and-living-docs.md` reference).

## Additional Guides
- [`architecture-styles-and-components.md`](architecture-styles-and-components.md)
- [`clean-code-and-readability.md`](clean-code-and-readability.md)
- [`deep-modules-and-architecture-review.md`](deep-modules-and-architecture-review.md)
