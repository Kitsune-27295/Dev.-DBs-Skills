# Trigger evals: Teach (`teach`)

## Should trigger

1. "Teach me Rust over the next few weeks, using this folder as the workspace." Expected: `teach`.
2. "I want to learn music theory step by step; make lessons and a cheat sheet." Expected: `teach`.
3. "Continue my course: what is the next lesson given my learning records?" Expected: `teach`.

## Near-miss (should not trigger)

1. "Interview me about my own plan until we agree on it." Expected neighbour: `grilling`.
2. "Explain again what you just said, in plain words." Expected neighbour: `wait-what`.
3. "Write a questionnaire I can send to the client." Expected neighbour: `to-questionnaire`.
