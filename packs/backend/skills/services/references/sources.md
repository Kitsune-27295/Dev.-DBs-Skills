# Sources

Ideas restated; no text copied. Read 2026-12-28.

| Path | Contribution | Licence |
|---|---|---|
| `archive/skills/01-dev/architecture/backend-and-api-engineering/SKILL.md` | sizing, monolith default, layering, tenant scoping | MIT |
| `.../backend-and-api-engineering/references/api-contracts-and-auth.md` | status taxonomy, token and cursor defaults | MIT |
| `.../references/consumer-first-contract-change.md` | one authority, change order, both-sides verification | MIT |
| `.../references/rate-limiting.md` | keys, algorithms, 429 contract, distributed counters | MIT |
| `.../references/stack-and-slo-sizing.md` | split gates (stack table and QPS thresholds not adopted: untraceable) | MIT |
| `.../references/sources.md` | provenance of the above only | MIT |
| `.../references/trigger-evals.md` | driver-level big-ID fix, CI contract diff | MIT |
| `upstream/ecc/skills/api-design/SKILL.md` | methods, status, pagination, compatibility (its id-only cursor under a date sort corrected) | MIT |
| `upstream/ecc/skills/backend-patterns/SKILL.md` | layering, cache-aside; error-swallowing procedure, in-memory queue and unlisted JWT algorithms turned into gotchas | MIT |
| `upstream/ecc/skills/content-hash-cache-pattern/SKILL.md` | content-hash cache (version and options added to the key) | MIT |
| `upstream/ecc/skills/nestjs-patterns/SKILL.md` | DTO pipe, guards, filters, config; implicit-conversion warning added | MIT |
| `upstream/ecc/skills/recsys-pipeline-architect/SKILL.md` | six stages and trade-offs; side-effect advice corrected | MIT |
| RFC 9745, RFC 8594; OWASP Password Storage Cheat Sheet | deprecation headers, Argon2id minimum | referenced only |

## Executed 2026-12-29

The keyset query on `postgres:18` and the cache-key function on Python 3.12. Not run: NestJS, auth and rate
limiting, which have no code blocks.
