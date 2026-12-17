# Trigger evals: fundamentals audit (restored 2026-12-10, not re-scored)

Last verified 2026-11-27

Should trigger `interrogate` (fundamentals audit):

1. "I built my SaaS with an AI tool. Before I change anything, tell me what is wrong with it."
2. "I have five fix prompts from a course. Which should I run first on this repo?"
3. "What safety rules should I follow before letting an agent run these fix prompts?"
4. "Our CI is green, but what would actually break in production? Local review only, no external services." (production lens)
5. "I inherited this app with no docs; reconstruct why it is built this way and log the gaps." (inherited-codebase lens)

Near misses (expected owner in parentheses):

1. "Two requests buy the last item at once and stock goes negative. Fix it." (`principle-make-operations-idempotent`)
2. "Check my Postgres for public tables, missing backups and slow queries." (`database-audit`)
3. "Do a full security review of this API against the OWASP list." (`interrogate` (security audit method))

Added 2026-12-02 (foundations checklist):

Should trigger `interrogate` (fundamentals audit):

6. "Is this project ready to ship? Check the basics: CI running tests, secrets out of the repo, a 404 page, error tracking." Expected: `interrogate`, then `references/project-foundations-checklist.md`.
7. "The agent files in this repo came from an older tool version; report and repair the drift without redesigning anything." Expected: `interrogate`, block B of `references/project-foundations-checklist.md`.

Near miss:

4. "Review this web app for IDOR and leaked keys before launch." Expected: `interrogate` (security audit method), not the shipping-basics roadmap.
