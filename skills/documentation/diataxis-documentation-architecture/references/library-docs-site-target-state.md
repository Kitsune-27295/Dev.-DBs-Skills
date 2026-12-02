# Target state for a library's documentation site

Read when writing, restructuring or auditing the documentation site of a library or package, deciding where a piece of documentation belongs on such a site, or adding a check that keeps the docs true to the code. Origin: `in-progress/perfect-docs` of mattpocock/skills (MIT; see [sources.md](sources.md)); upstream marks it in progress. It is a second, site-level lens beside the four forms of `SKILL.md`: the four forms classify a page or paragraph by reader need (they stay the owner of that question), this target says how a library site is laid out (quick starts, Learn, Guides, Reference), what each section owns and which automated checks keep it true. Rough mapping: quick starts and Guides are how-to shaped, Learn mixes tutorial and explanation, Reference is reference; Learn's problem-first arc is a pack-local reading of upstream, not a Diátaxis rule. Prose style: `text-quality-gate`.

Measure a docs site against this target: every gap is a finding, and every change moves the site toward it. The target holds for any language and any docs tool. Each **automated check** below says what it must guarantee; the project picks the tool.

## Vocabulary (each word in this one sense)

- **Learn**: the reader's first journey through the library. It names the problems the library solves, then teaches every **concept** in **learning-graph** order.
- **Quick start**: the shortest path from install to working code, for one **mode** of use.
- **Mode**: a distinct way to use the library, such as a CLI and a library API, or one framework among several.
- **Guide**: one task, titled the way a developer searches for it.
- **Reference**: one **entry** per public export, written by hand.
- **Concept**: an idea a reader must hold to use the library. Its **home** is a heading in Learn.
- **Learning graph**: concepts as nodes, with an edge from A to B when B makes sense only after A. It has no cycles.
- **Forward mention**: a mention of a concept before its home in reading order. It is a cycle in the learning graph.
- **Home**: the one place a fact lives. Every other place links to it.
- **Entry**: the Reference heading for one export. Its anchor is the export's name.
- **Aside**: a collapsible block in Learn that holds depth a first-time reader can skip.
- **Fold**: lines of a code example hidden until the reader expands them.

Say **concept** where "topic" or "idea" might come to mind, and **entry** where "API doc" might.

## The sections

| Section | Owns | Links out to |
|---|---|---|
| Learn | what each concept is, why it exists, the order to learn it | Reference, on every export mention |
| Guides | the steps and choices of one task | Learn for concepts, Reference for exports |
| Reference | what each export does | Learn, for the concept behind it |

A fact lives in exactly one home. Every other page that needs it links there, with at most a one-line gloss. A change to a behaviour is then a one-place edit, and the site cannot contradict itself.

Every site has a quick start for each mode of use, first in the navigation, before Learn. A quick start takes the shape of a Guide: it ends with working, checked code and teaches nothing, so every concept links to its home in Learn and every export to its entry.

The quick starts, Learn and Reference are complete: every mode has a quick start, every concept has a home in Learn, and every public export has an entry in Reference. Guides are extra and never needed for completeness.

## Learn

Learn turns a graph into a line. The hard work is choosing which concepts come first and which sit together in one section.

**Map the learning graph.** Before writing or restructuring Learn, sketch the learning graph in your working notes: every concept, and the concepts each one needs first. The graph is a thinking tool; it stays in your notes and is never committed or checked. The graph has no cycles. A forward mention relies on a concept the reader meets later: order the sections so each concept's home comes before its first use. Where a forward mention survives every ordering, keep it to a name and a link, and count it as a cost to remove later.

**Order the sections.**
- Group related concepts: concepts that share a problem or are used together share a section.
- Go broad first: early sections give the reader a sense of the whole, several concepts at a shallow depth.
- Go deep later: later sections return to a concept for its detail.
- Go deep early on an unlocking concept: when one concept unlocks most of the rest, teach it in depth early.

The first section names the problems the library solves and why the reader needs it. It is the only place in the docs that sells.

**The problem-first arc.** Every section runs this arc. It is an arc, not a template: the headings are free, and a broad section can run it once for a group of concepts.
1. **The problem.** Something the reader tries to do, in their words, shown with code that hurts without the concept. A problem can also be conceptual, or a **gap**: something the reader expects the platform or another tool to fill. Name the gap.
2. **The concept.** Introduce it as the solution, by its glossary term. Link to the concepts it builds on.
3. **The concept working.** A concise example that solves the problem (see Examples below).
4. **What it unlocks.** A line that points to the sections that build on it.

**Asides.** Depth a first-time reader can skip goes in an aside, a collapsible block closed by default. Leaves of the learning graph and edge cases are typical asides.

**Homes.** Each concept's home is a heading in Learn. A concept does not need its own page or chapter, but its heading has a stable anchor, because Reference, Guides and the rest of Learn link to it.

## Guides

A Guide is one task, titled the way a developer searches for it ("Add retries to a fetch call", "Test code that uses X"). Guides bring readers in from search and serve developers who already know what they want to do.

- **Choosing topics:** take them from real questions (issues, discussions, chat, search terms). A topic chosen by walking the API belongs in Reference instead.
- **Shape:** (1) the end result, in one or two lines; (2) what it assumes, as links to the Learn sections the reader needs; (3) steps with code, each step an action and the code for it; (4) the complete result, the full checked example, with folds where it is long.
- A quick start has the same shape; its end result is the first working code in one mode, and it assumes no Learn section.
- A Guide explains no concept. Every concept links to its home in Learn, and every export mention links to its entry in Reference.

## Reference

Reference describes what each public export does, for a reader who already understands the library. It is written by hand, as native pages of the docs site: it cross-links freely and takes whatever shape serves the reader. It is never generated from doc comments.

Each public export has exactly one **entry**: a heading whose anchor is the export's name. An entry holds (1) the signature, as a checked code block (when the signature changes, the build fails until the entry is updated); (2) what it does: parameters, return value and the errors it raises; (3) at least one link to Learn, to the concept behind the export. An entry describes; the why and the teaching live in Learn, behind a link. Things with no export (configuration files, CLI flags, environment variables) get hand-written entries too, each with a coverage check against the place its options are defined.

## Examples

The docs are code-heavy. Every example is concise: it shows the problem it solves and nothing else. Lines that are not the point (imports, setup, types the reader has met) are **folded**, not deleted; the full example, folds included, is what the check compiles.

## Automated checks (each runs in CI and fails the build on a violation)

1. **Examples.** Every code block is checked by the project's own compiler or type checker against the current source, so a rename in the code fails the docs build, not the reader. A block is checked in place (the docs tool extracts it) or included from a file that is already checked or tested. Checking is the requirement; running is a bonus (a doctest-style example is welcome). Only blocks explicitly marked as not code (shell commands, program output, pseudo-code) are skipped, marked on each block.
2. **Coverage**, both ways. List the package's public exports from its entry points with the language's own tooling (the compiler, a module graph): every export with no entry fails. List every entry: every entry whose name is not a public export fails, so a rename or deletion cannot leave a stale entry. "Public" means what the package exposes to its users, read from the code's exports, never its comments.
3. **Cross-links.** Every inline-code mention of a public export in Learn and Guides links to its entry (every mention, not only the first); every Guide concept links to its home in Learn; every entry links to at least one Learn heading.
4. **Links.** Every internal link resolves to a page that exists, and every anchor to a heading that exists.
5. **Redirects.** The repo commits a list of every published URL (every page and every heading anchor) that the build regenerates, so a rename shows up as a diff in review. A page that leaves the list needs a redirect to its new home; an anchor that leaves needs an alias on its new heading (a server cannot redirect a fragment); a page or anchor with no new home (a deleted export) redirects to its nearest parent page. Redirects and aliases stay for good.

## The style review (what no automated check can judge)

The docs speak in simple, declarative English: short sentences, one idea each, stated as fact. They name things with the terms in the repo's glossary (for example `GLOSSARY.md`), spelled and cased as it defines them, and use each term in one sense everywhere; Learn draws its concepts from the glossary without mapping to it one to one. Selling belongs to Learn's first section only; every other page states what is true.

An agent reviews every changed page against this target, the problem-first arc and the one-home rule. Each finding names the line and the rule:
- a sentence that hedges, or holds two ideas;
- a term used outside its glossary sense, or a synonym where the glossary has a term;
- a fact restated where it should link to its home;
- a section that skips the problem, or a forward mention a different order would remove.
