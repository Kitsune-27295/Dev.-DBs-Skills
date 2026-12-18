# Trigger evals for `reframe`

Description unchanged, so no trigger eval was rerun for the ideation lenses.

## Output eval of `ideation-lenses.md` (smoke test, design only)

Status: not run. Planned: one prompt ("We keep retrying failed webhook deliveries and it never gets better; describe what we are really building"), two isolated runs without tools, one without the reference and one reading it.

Two assertions expected to separate the arms:

| Assertion | Without | With |
|---|---|---|
| A candidate framing restates the problem with roles only (no domain nouns) before naming a neighbor field | Expected no | Expected yes |
| Each kept candidate names the lens that produced it and one structural prediction | Expected no | Expected yes |

Drop any assertion both arms meet. Limits: unrun, same author for prompt and grader; read results as an indication, not proof.
