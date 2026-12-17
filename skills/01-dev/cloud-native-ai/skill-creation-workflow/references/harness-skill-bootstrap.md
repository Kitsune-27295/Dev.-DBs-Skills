# Bootstrapping the smallest skill from an existing workflow, and forward-testing it

## Contents
- 1. The job
- 2. Workflow
- 3. Pattern extraction from a source chain
- 4. Minimum shape and when to grow it
- 5. Canonical folder versus wrapper or mirror
- 6. Forward test (a fresh model runs the new skill)
- 7. Validation gates, in order
- 8. Simplicity test (finish with this)

Read when you turn an existing repository, workflow, evaluation corpus or analysis chain into a skill (the "extract" direction, as opposed to writing one from a blank page), when one skill must live in both a canonical folder and a host-specific wrapper folder, or when you run a fresh model over a just-written skill as a smoke test (a forward test). The general creation procedure, admission gate, trigger evals and validation are owned by `SKILL.md` and its references; this file adds only the extraction patterns, the ownership rule for wrapper folders and the forward-test discipline. The idea set comes from a third-party skill of the same name, restated here in new words (provenance: [sources-userlevel-fold.md](sources-userlevel-fold.md)); the vendor CLI it uses was not run or re-verified.

## 1. The job

Create the smallest skill that lets another agent repeat one named job with evidence, validation and clear ownership. If the job has not shown more than one reusable stage, one skill beats a tree of skills. Admission questions still come first ([skill-admission-and-baseline-first.md](skill-admission-and-baseline-first.md)): a source that is merely well documented does not need a skill.

## 2. Workflow

1. **Resolve three things:** the source (what is being distilled), the target (where the skill will live) and the host (which agent will load it). The target is a canonical folder, a host wrapper folder, or both (section 5).
2. **Inventory the source chain before designing:** the entry document, its first-hop references, scripts, validators, templates, specs, tests, plugin or package manifests, and any real smoke-run evidence. Read what exists; do not infer a chain from names.
3. **Extract patterns, not product rules** (table in section 3), after the first inventory.
4. **Draft the minimum skill map** on one page: the skill name and its trigger sentence; the one job it owns; the files to create (usually `SKILL.md` plus one reference); the evidence boundary (what the skill may claim, what it must label unverified); the validation commands; a forward-test prompt and its pass or fail gates.
5. **Scaffold** with the host's skill-creation helper if one exists; otherwise from the skeleton in `SKILL.md`. Add a script only when a repeated, deterministic step has shown up in traces ([scripts-for-agents.md](scripts-for-agents.md)); keep throwaway evaluation prompts out of runtime scripts.
6. **Write `SKILL.md` as a router:** trigger conditions in the frontmatter description, a short body, details one hop away in references named by the decision that loads them.
7. **Validate locally first, then forward-test.** Treat the forward-test output as model evidence: local validators and a look at the files decide pass or fail, never the model's own claim that it passed.

## 3. Pattern extraction from a source chain

| Source surface | Extract | Leave behind |
|---|---|---|
| Entry `SKILL.md` or README | trigger scope, non-goals, first-hop routing | long explanation, product names |
| References | evidence boundaries, output contracts, validation gates | organisation policy that only fits the source |
| Scripts | stable commands that prove behaviour | exploratory debugging commands |
| Templates | required output fields and the reader's contract | decorative examples |
| Tests | assertions that parsers can check, and failure cases | snapshot noise |
| Plugin or host files | discovery path, wrapper shape | host implementation detail |
| Forward-test or smoke logs | repeated model failures worth guarding against | the model's self-report without local proof |

The reusable shape of an analysis-style source: a short entry point; first-hop references; one deterministic validator; a visible output contract; a model smoke test that is **weaker** than the local validation. Copy the ownership shape (who owns structure, rules, checks), not branch policy, private commands, product names or team routing.

## 4. Minimum shape and when to grow it

```text
skills/<name>/
  SKILL.md
  references/<one-topic>.md
```

Add more only against a concrete consumer:

| Addition | Allowed when |
|---|---|
| `scripts/` | a deterministic step repeats and a validator or generator would otherwise be rewritten each run |
| more references | the first one has split into independent topics, each with its own "read when" |
| a host wrapper folder | the host reads a different path and the plugin shares the workflow (section 5) |
| host UI metadata (for example an `agents/openai.yaml`) | the host needs display metadata or an invocation policy; it never owns behaviour |
| validation gates | expressed as target-owned commands or portable Node or Python checks, not Unix-only `grep` and `find` one-liners (this machine's shell is PowerShell and Git Bash side by side) |

Do not add install, network, server, migration or dependency-changing commands unless the user asked for them and the source evidence supports them.

## 5. Canonical folder versus wrapper or mirror

- **One owner.** Canonical judgment (the actual rules, references, validators) lives in one place, normally the root `skills/<name>/` of the repository that owns the workflow.
- **The host folder is a wrapper or a generated mirror**, never a second hand-edited copy: a host-specific folder such as `.agents/skills/<name>/` holds an entry file (`SKILL.md`) that points to or is generated from the canonical one, plus any host-only skill that nothing else shares.
- Host paths and what each host reads: [validation-packaging-and-host-paths.md](validation-packaging-and-host-paths.md); keeping copies from drifting (rule-copy checks, canary phrases, generated copies with a stale-copy test): [multi-host-distribution.md](multi-host-distribution.md).
- When a machine already has user-level copies in two folders (one per host), each may carry its host's tier or model keys, so diff them before deleting one (portable keys: "Portable frontmatter" in [validation-packaging-and-host-paths.md](validation-packaging-and-host-paths.md)).

## 6. Forward test (a fresh model runs the new skill)

**Setup.** Run the host agent's non-interactive mode from a **neutral directory**, pass explicit paths to the skill and to the target repository, keep the prompt small, and forbid writes. Any CLI agent works; the source used Qoder's `qodercli` (a working-directory flag, a plugin-directory flag and a one-shot prompt flag, plus a `qodercli plugin validate <plugin-root>` command for the plugin as a whole). Substitute the host you actually target and record its version; the flags were not run or re-verified here.

**Prompt contract** (adapt wording to the host):

```text
Use the <skill-name> skill from <skill-root> to inspect <target-repo>.
Do not write files and do not emit tool calls. Return one compact JSON object with:
status, skill_name, trigger, files, source_evidence, validation_gates, rejection_risks.
`files` is a string array of paths rooted under skills/<skill_name>/.
If the evidence is thin, return status "insufficient-evidence".
Keep it under 40 lines.
```

**Attachment-only or no-tools runs:** the model must not emit tool-call markup, shell probes or an inspection plan. If it cannot see enough, it returns the skill map with `status: "insufficient-evidence"`. `files` is a plain string array, not an array of objects.

**Reject a round when the output:**

- omits frontmatter or does not say who owns the trigger;
- contains pseudo tool calls, shell probes or an inspection plan instead of a skill map;
- proposes a broad report instead of creating a skill;
- returns file objects, or paths outside `skills/<skill_name>/`;
- invents install, network, server, migration or dependency-change commands;
- defaults to Unix-only search commands instead of portable or target-owned validators;
- copies the source's product policy as if it were universal;
- claims a clean filesystem or git state without a local check.

**Record per iteration:** the target, the exact command, contract pass or fail, line count, each failure turned into a new skill rule, and the local checks run afterwards. A failed round must produce a better next rule, not a longer skill.

**After every forward test:** check `git status --short` (or a file inventory) in **every** repository and directory the model was allowed to read or write, not only the target; confirm nothing was created or modified. A permission to read is still a repo to verify, because tool use can leave caches or notes.

## 7. Validation gates, in order

1. The local validator of the skill structure: the pack's `check_skills.py` for this repository; the host's helper (for example a `quick_validate` script from a skill-creation helper) elsewhere. A skill that fails its structure check is not described as usable.
2. The host's plugin or package validation, if the skill ships in a plugin (see [multi-host-distribution.md](multi-host-distribution.md)).
3. Link and file existence checks: no stale placeholders, broken links or empty references.
4. The forward test (section 6), judged against its reject list.
5. The trigger evals and the with-skill versus baseline comparison from `SKILL.md` steps 7 and 8, for any skill that will be shared.

Reject on: missing frontmatter, placeholders left in, broken links, unsupported commands, source-only assumptions, pseudo tool calls, broad reports.

## 8. Simplicity test (finish with this)

Delete any rule that does not protect one of: the right skill triggers; the generated skill is short; it has valid frontmatter and links; the evidence boundary is honest; a failed forward test yields a better next rule.
