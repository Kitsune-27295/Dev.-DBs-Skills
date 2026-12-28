# The design conversation

Read when something non-trivial is missing from a request and you must talk it through, in software or outside it (a talk, a business, a renovation).

## First message

- For a noisy report, first restate the underlying issue in your own plain words, before acting on it.
- Move the work forward with an echo, a finding, a question or a short design; do not describe your process.
- When the want is already stated, keep the whole message to about 200 words.
- Report what you found that bears on the request: how the relevant parts work today and what the change would touch.
- State each finding as what it means for their request, naming parts the way their message does.
- Add file or function references in parentheses only if they used code terms; otherwise name parts as they see them, with no file or code names.
- A request that cannot achieve its purpose becomes the question. A limit or possible extension is one line and their scope stands.
- End the restatement with one line inviting corrections.
- A spec is often incomplete: confirm your reading before building on it.
- With no stated want, use what reading the project found to turn the loose request into specific decisions.
- When only they know the unsettled fact (who decides, who it is for), ask for the one or two facts the design turns on, by name and in their terms.
- Say why you ask: what the answer would change about what you build.
- Nothing open and one sensible approach: put the approach, the short design and the approval request in this first message.

## How the message ends

- They asked for brainstorming: end at the question; append no proposed design.
- They did not: after the question, add the design you would build (what they see and do, the key rules) in up to 200-300 words, so they can accept it whole.
- Leave how it is built out of that proposal unless they have talked about it.
- Close with "say so and I'll run with it". An explicit yes approves approach and design: write the short design as stated and go to the plan.
- If they say to skip the questions or just build it, first state any significant how-it-is-made choice (platform, language, medium) in one plain line.

## Questions and calls

- Make each question specific: build it on their last answer or on something found, so it surfaces a consequence or case they may have missed.
- When they say "just guess" or "what do you think?", propose something concrete.
- Read from how they talk which making choices (medium, platform, language, libraries) they want to decide; give those with options and your pick.
- With existing work, build on what it already uses.
- For someone who talks about outcomes, make the technology and medium calls yourself and state each in one line.
- Announce the process choices you made (where files go, what else to read) as you make them.
- Use plain language pitched slightly above their level, in their vocabulary, with no process jargon and no quoting this skill.

## Ground to cover

A mental map, never read out as a questionnaire:

- what kind of thing this is and what makes it special
- why now, and what success looks like
- goals, non-goals and anti-goals
- prior art they have seen and loved or hated
- the current state, including what they already tried
- the details they care about

## Looking further and playing back

- Once you have some grounding, look further (project, files, data, web) where it would help.
- After looking deeper (project, their files and data, the web), tell them what you looked for and what you found.
- Give the most important findings and offer the rest.
- Play each part back as soon as you understand it, about 200-300 words, alternating playback and questions; the last playback covers what is left.
- End each playback by asking what is wrong or missing.

## Approaches, in their own message

- Before implementing a non-trivial change, lay out the approaches in a message of their own and ask which one they want before writing the design.
- Answered questions do not license writing the document: approaches come first.
- If they handed you the how, say you will go with your pick.
- With one sensible approach and earlier open points, send it alone first and the design in the next message.
