# Product lens for a grilling session

Use after the `grilling` rounds when the open question is "should we build this?", not "how". The decision tree still comes from `grilling`; this adds three outputs. Engineering design trade-offs stay with `architecture-decision-trees-tradeoffs`.

## 1. Time to first value

Walk the path of a brand-new user from landing to the first moment they get the benefit the product promises. List each step, what the user must do or know, and where people would plausibly drop out. Name the shortest path and the steps that could be removed, deferred or pre-filled. A long path before any value is a finding even if every step is polished.

## 2. Rank the options by impact, confidence and ease

Score each candidate 1-10 on **impact** (how much it moves the goal), **confidence** (how much evidence backs that impact, not hope) and **ease** (effort and risk to ship). Multiply or average, but show all three: a high score driven by low confidence is a call for a cheap test, not for building. Ask the user to confirm scores they own (impact, confidence); estimate ease yourself from the code.

## 3. Go / no-go brief

End with one page, written down, that the user can sign off:

- **Verdict:** go, no-go, or go-after-a-test (name the test and its pass bar).
- **Why:** the two or three facts that decided it; mark assumptions as assumptions.
- **First value:** the shortest path and its current length.
- **Ranking:** the table from step 2.
- **Risks and what would change the verdict.**

As with all grilling, the verdict is the user's: recommend, then wait for confirmation.
