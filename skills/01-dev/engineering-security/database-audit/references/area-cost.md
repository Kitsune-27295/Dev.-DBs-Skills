# Area 3: Database cost guard

A usage-priced database is a taxi meter: it does not know your code entered a loop. The lesson's case is a startup billed a little short of US$72,000 on Firestore and Cloud Run against a US$7 budget alert (The Register, December 2020; Google waived it once as a one-time gesture). A **budget alert is not a cap**: Firebase's billing guide says alerts-only budgets do not pause services, and spend-cap budgets exist only for four named services (Firestore is not one), so check what your provider offers for the service you use. Sources: [sources.md](sources.md).

## 1. Steps (list and plan first, change nothing yet)

1. **Billing model.** Which database and how it charges: a fixed price per instance, or per read, write and traffic. If the code does not say, ask.
2. **Find the heavy spots:** every real-time listener or subscription, plus the read patterns owned by the database-audit area (N+1 loops, offset pagination, queries without a row limit; detection and rewrites live in [area-query-performance.md](area-query-performance.md), not repeated here). Done when each has `file:line`.
3. **Cost each one:** estimate the **reads per user per day** it produces and what that costs with **10 times** the users, showing the arithmetic and citing the provider's current pricing page.
4. **Simplest fix for each:** a listener restricted to what the screen shows; for loops, offset and unbounded queries apply the database-audit fixes (join or `IN`, cursor, row limit) and count the reads they save.
5. **A limit that really cuts.** Show how to configure one at the provider, beyond the budget alert. If the provider has no automatic cut-off for the service, say so plainly and propose an alternative (a quota, a budget notification wired to a controlled billing shutdown, lower provider defaults such as maximum instances).

## 2. Rules

- Show the list and the plan before changing any file.
- Does not switch database or provider, and does not change business rules.
- Read patterns also matter on a per-instance database: the index side is [area-query-performance.md](area-query-performance.md); this area is about the meter.
- A figure from a post-mortem or a pricing page is a claim until read at its source; prices change.
