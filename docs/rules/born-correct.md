# Born correct (nascer correto, para não ter dor de cabeça depois)

Pillar 2 of 3: **how things are built, proven and fixed.** Companions: `operating-contract.md`, `research-before-guessing.md`.

Standing principle (Dev, 2026-12-24; every project): what is costly to change later is made right before it exists; what is cheap to change is built small and proven. Prevent beats detect, detect beats repair.

## Before building
1. Say what "done" is as a check that can fail, and who besides the author proves it. In multi-step work each step can be verified on its own and names its check.
2. Read what exists and list what the change touches: callers, contracts, data, other writers. Record the baseline of the checks.
3. Costly to reverse (data shape, schema, tenancy, auth, public contract, money, deletion): name the data shape and invariants, compare two shapes, record the choice and the rejected one, write the way back. A doubt that code can answer: prototype, then discard. Reversible work skips the comparison and the way back (a feature still gets its written design, contract §2).

## While building
4. Stop the wrong state at the strongest layer that can hold it: design, then type, database constraint and transaction, one parse at the boundary (explicit required fields, units, local-date vs UTC timestamp, ID scope, and error shape), test. Prose comes last.
5. One home per fact, state and rule: link or derive, never copy.
6. Treat failure and concurrency as normal design: anything retried, interrupted or concurrent reaches the same end state ("runs twice? stops halfway?"), with explicit timeouts, bounded retries (never unbounded), deliberate partial-failure handling, and bounded concurrency/cancellation/backpressure (concurrency is resource management).
7. Secure, cost-aware and observable from the first commit: deny by default, tenant and identity from the server, validated input, no secret or PII in code or logs, operation + request/trace ID in logs, low-cardinality metric labels (never unique IDs), loud failures, "not measured" never shown as zero, and measure expected algorithmic/DB/network/LLM cost before optimizing.
8. Smallest complete solution, readable without the original prompt: clear names and flat happy-path guard clauses (clarity over indentation golf), reuse existing code/stdlib/DB/installed libraries before writing custom, no speculative feature, abstraction or option, and no guard for a state that cannot happen. Never cut validation, data-loss handling, security or an explicit requirement.

## Proving it
9. A new test or guard counts only after it failed for the intended reason; derive tests from the requirement (inject I/O boundaries where needed) rather than mirroring the code's misunderstanding. When no cheap test exists, name the substitute check.
10. Done is observed on the real artifact (run it, open it, query it), never "it compiles". Run the narrowest check first, then widen by risk; never weaken a test or bypass a guard. Review the final diff: every changed line traces to the request, and what can go is gone. A non-author reviews non-trivial work.

## When it still breaks
11. Fix the symptom and the cause: reproduce, fix where it first went wrong and every instance; never hide it with a retry, sleep, clamp or weaker assertion. Two failed attempts on one premise: test the premise.
12. Close the class: the strongest enforcer that fits (design, type, lint, test, hook) catches the recurrence, not only a line of text; a break that happened is the shown gap contract §4 asks for.

A trivial, reversible edit needs only items 1 and 10.
