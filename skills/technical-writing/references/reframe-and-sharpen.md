# Reframe and sharpen

Read when the user asks for the expert terms for what they are building, or for a deeper version of a task prompt. Both end in a rewrite of the user's own words.

## Reframe: teach the expert terms

Start from the user's own files, code and description, not from a summary of them.

If the description could mean several problems, first list two or three of them, each with the one term that names it and the sign that tells it apart from the others. Then teach the terms of the likeliest one and say why you picked it.

1. Give 8 to 12 terms, ranked by how much each would change what gets built. For each:
   - its meaning in one plain sentence;
   - the part of the user's description it names;
   - one real project, paper or system that uses it that way, with a link;
   - what it now lets the user ask an agent for.
2. Pick two or three neighboring fields that solved the same shape of problem under other names. For each, say what carries over, where the analogy breaks and which terms come back.
3. Name what the user did not mention but should care about.
4. Rewrite the user's description with the new terms. End there, with no padding.

Before sending, open every link and confirm that it uses the term that way. Cut any citation you cannot confirm. If you cannot open links, say so and mark each citation unverified or leave it out.

## Sharpen: deeper, not bigger

Answer four questions about the task, then rewrite the user's prompt. Do not widen the scope.

1. What would a top professional in this field do here that the user is not asking for?
2. What is the rawest material they would start from, instead of what has already been digested?
3. Which specific methods and tools would they use?
4. What, other than the user or the agent, would show that the result is right?

The output is the rewritten prompt, asking for exactly those four things. It also tells the agent to prototype every choice an experiment can settle and to recommend an option from what it observed. Product and preference choices that no experiment settles stay with the user.
