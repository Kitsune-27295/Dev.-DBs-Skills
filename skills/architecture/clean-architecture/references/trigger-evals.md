# Trigger Evals

Last verified 2026-11-27. Starting points for a description check, not a measured result.

## Should trigger (this skill)
1. "Our use case class imports DbContext and returns EF entities to the controller. How do I untangle it?"
2. "Is it worth splitting this ASP.NET Core app into Domain, Application, Infrastructure and Web projects, and what references what?"
3. "Add a test that fails CI when the domain layer imports anything from infrastructure."

## Near-misses (other skill)
1. "Add a driven adapter and port for an MCP tool in this hexagon." -> `hexagonal-architecture`
2. "Constructor vs setter injection, and where should the container live?" -> `solid-principles`
3. "Rename top-level folders so the repo shows it is a payroll system." -> `package-by-feature-component`

---

## Merged from `hexagonal-architecture` (2026-12-03)

# Trigger evals: hexagonal-architecture

Last verified 2026-11-27 (mental test of the description against these six prompts).

## Should trigger

1. "Add a CLI command that publishes a note; our use cases must not know about the terminal." Expected: hexagonal-architecture.
2. "Our service class opens a SQLite connection directly. How do I move that behind a port and test it with a fake?" Expected: hexagonal-architecture.
3. "Is it worth adding ports and adapters to this small admin app with one database?" Expected: hexagonal-architecture.

## Near misses

1. "Explain the Dependency Rule across entities, use cases and frameworks circles." Expected: clean-architecture.
2. "Constructor vs setter injection, and where should the container be built?" Expected: solid-principles.
3. "Should I organize folders by feature slice instead of by layer?" Expected: vertical-slice-architecture.

---

## Merged from `layered-n-tier-architecture` (2026-12-03)

# Trigger Evals

Last verified 2026-11-27. Starting-point set (3 + 3), not a scored run.

| Prompt | Expected skill |
|---|---|
| "Review our Spring app: controllers call repositories directly and the service layer just forwards calls. Should we add a layer rule?" | `layered-n-tier-architecture` |
| "Do web, business and data access each need their own VMs, or can they share one deployment?" | `layered-n-tier-architecture` |
| "When is a relaxed (open) layer acceptable, and how do I document it?" | `layered-n-tier-architecture` |
| "Make the domain independent of the database with ports and adapters." | `hexagonal-architecture` or `clean-architecture` |
| "checkout.tsx is 1,800 lines mixing UI, pricing and Stripe calls; split it safely." | `layered-refactor` |
| "Explain how MVC differs from a three-tier web app's controller." | `mvc-architecture` |

---

## Merged from `mvc-architecture` (2026-12-03)

# Trigger evals: mvc-architecture

Last verified 2026-11-27. Starting-point prompts, not a measured trigger rate.

## Should trigger

1. "My Rails controller actions are 300 lines of validation and pricing math. How do I clean this up?"
2. "Our Jinja templates run ORM queries and compute discounts. Where should that go?"
3. "How do I make this desktop form testable without launching the UI? Presenter or view model?"

## Near misses (expected skill)

1. "Structure the backend so the domain doesn't depend on Express or the DB." -> `hexagonal-architecture`
2. "Reorganize src/ into feature folders instead of controllers/ and services/." -> `package-by-feature-component`
3. "Split the UI into independently deployed micro frontends." -> `micro-frontends-architecture`
