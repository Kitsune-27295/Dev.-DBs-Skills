# Trigger evals: Ask Matt (`ask-matt`)

## Should trigger

1. "Which skill should I use to take this idea to a shipped feature?" Expected: `ask-matt`.
2. "What is the order of grilling, spec, tickets, implement and review in this pack?" Expected: `ask-matt`.
3. "I finished the grilling phase: should I compact, clear or hand off before implementing?" Expected: `ask-matt`.
4. "I have a pile of bug reports and a foggy greenfield project; which flows apply?" Expected: `ask-matt`.

## Near-miss (should not trigger)

1. "Interview me about this plan until it is solid." Expected neighbour: `grilling`.
2. "Pick the best 2 or 3 skills for this refactor task and explain the order." Expected neighbour: `skill-orchestrator`.
3. "Implement ticket 12 from the tracker." Expected neighbour: `implement`.
