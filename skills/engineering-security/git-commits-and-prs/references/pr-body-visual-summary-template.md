# PR body with a visual summary, evidence and merge danger

Read when the reader should see the change before reading the diff: write the PR body as a short, picture-first template. Origin: `engineering/pr` of mattpocock/skills (MIT), whose visual menu comes from Dex Horthy's `show-me` skill (Humanlayer); credit and licence in [sources.md](sources.md). This is a compact alternative to the section layout in [pr-description-guide.md](pr-description-guide.md) and [description-anatomy-and-title.md](description-anatomy-and-title.md): the project's own PR template and the rules in `SKILL.md` (blocks 10-13) win on conflict. The three sections map onto the guide: Summary is the opening and Changes, Evidence is Testing ([evidence-risk-and-interface-vs-behavior.md](evidence-risk-and-interface-vs-behavior.md)), Merge Danger is Risk and rollback.

## Template

````markdown
## Summary

<diagram, diff-sketch, or tree>

## Evidence

- **Before:** <screenshot/output/failing test run>
  **After:** <screenshot/output/passing test run>

## Merge Danger

**Door:** <one-way or two-way>

<optional: description>

**Blast Radius:** <one-word description>

<optional: potential ramifications of merge>
````

Skip preambles and keep prose brief. Use the user's domain language (the project glossary, for example `GLOSSARY.md`, when one exists).

## Summary: pick the smallest view that makes the key point clear

- Logic or an algorithm: pseudocode.

```text
on(save)
  if content is unchanged
    return cached result
  write new content
  return fresh result
```

- Runtime control flow: a call tree.

```text
submitForm
  createSession
    persistPrompt
    launchAgent
  navigateToSession
```

- UI structure: a component tree, with the state and module boundaries that matter.

```text
<SessionPage> (apps/example/src/routes/session.tsx)
  useSessionEvents()
  <SessionToolbar>
    <RunSkillButton> (packages/ui)
```

- File responsibility or a broad refactor: a shallow file tree.

```text
src/
├── commands/       # parses user actions
├── sessions/       # owns session state
└── transport/      # sends API requests
```

- Component interaction, control flow or data flow: Mermaid.

```mermaid
sequenceDiagram
    participant User
    participant UI
    participant Daemon
    User->>UI: choose command
    UI->>Daemon: send expanded prompt
    Daemon-->>UI: stream result
```

- A `diff` view when the point is what changes and the surrounding shape already exists. Match the diff shape to the topic:

```diff
 <SessionPage>
   useSessionEvents()
   <SessionToolbar>
+    <RunSkillButton />
   <SessionTimeline>
+    <SkillResultCard />
```

```diff
 src/
 ├── commands/
+│   └── show-me.ts       # expands the slash command
 ├── sessions/
-└── transport.ts
+└── transport/
+    ├── client.ts
+    └── stream.ts
```

```diff
 submitForm
   createSession
     persistPrompt
+    expandSkillMention
     launchAgent
-  navigateToSession
+  navigateToSession
+    subscribeToEvents
```

```diff
 on(save)
-  write content
+  if content is unchanged
+    return cached result
+  write new content
+  invalidate cache
```

- The whole block, when most of it is new, when omitted context would hide ownership or order, or when the reader needs a copyable target shape.

```ts
function expandSkill(command: string): string {
  const skillName = command.slice(1);
  return `use the ${skillName} skill`;
}
```

Placement: put each visual next to the short text it supports. Keep only the calls, files, props, states and boundaries needed to answer the reader's current question. Use one of these, perhaps several, rarely all; do not overwhelm the reader.

## Evidence

Concrete evidence that the change works, as a before and after. Screenshots are the strongest, when the environment allows it and the change is visual. Execution-based evidence is next: test results and console output. Show the exact test that now fails and passes, in pseudocode. List only checks that ran this session (`verification-loop`).

## Merge Danger

- **Door.** A two-way door can be walked back; a one-way door cannot. A PR that is cheap to roll back is lower risk. Destructive actions and hard-to-reverse decisions are one-way doors.
- **Blast radius.** The potential impact or scope of the PR. Consider all possibilities: layout shift, breakage for consumers, mobile responsiveness and similar.
