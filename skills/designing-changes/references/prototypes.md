# Throwaway prototypes

A prototype answers one named question (which layout, which interaction, which behavior, which timing). Without a question there is nothing to prototype: go to the real build.

1. Write the question and what observation would settle it.
2. When the look or direction is wide open, gather prior art first and let the user pick a direction.
3. Build in a scratch folder outside production source, with the lightest stack that shows the thing: a static page for a visual question, the smallest script for a behavioral one. Skip tests, framework and abstractions; code quality does not matter here, speed of learning does.
4. To compare alternatives, put them behind one switcher, each labeled. Offer variations the user did not ask for and discard freely.
5. Observe the thing you are deciding: capture and operate each visual variant, or log the output or timing. The observation replaces an assertion.
6. Report the variants, the evidence, the trade-offs, your recommendation and the scratch path, and say plainly that the code is throwaway.

The result is a decision. The real build starts again from the design, because keeping prototype code carries shortcuts into production. A throwaway prototype is the one thing that may be built before the design is approved.
