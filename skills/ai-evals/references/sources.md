# Sources: ai-evals

Dates are when the material was really read. Nothing here was copied; ideas are restated in this pack's own words and the code in `scripts/eval_stats.py` was written from the textbook formulas.

| Source | Read | Contributed | Not adopted |
|---|---|---|---|
| "AI Evals Full Course" (video by Marina Wyss, published 2026-12-08, https://www.youtube.com/watch?v=yeigEJPhag0); full transcript captured by the owner and read 2026-12-10 | 2026-12-10 | The 8-step loop (kinds of eval, traces, open and axial coding, rubric and kappa, eval suite, component evals, judges, production and CI, improvement), thresholds quoted as the author's conventions (kappa 0.6 and 0.8, 100 to 200 labeled traces, about 100 cases, 3 to 5 runs, 1 to 10 percent sampling) | Course promotion, community and coaching offers; the author's own repo exercises and prose |
| `MarinaWyss/evaluating-ai-systems` (companion repo, a zip given by the owner, no git metadata) | 2026-12-10, by a subagent that read the code, tests, rubric template and notebook cells | Artifact shapes (trace row, rubric entry, judge verdict contract, three-way split, CI gate over per-check rates), metric list, caveats about the data | **No LICENSE file and no licence field in `pyproject.toml`**: all rights reserved by default, so no code or text was copied; the six Beefcake failure modes, prompts, fake store and data are product-specific |
| affaan-m/ECC v2.2.3 `skills/agent-architecture-audit` (MIT, Copyright (c) 2026 Affaan Mustafa; mirror `upstream/ecc/`, commit `c05b2d6`; its frontmatter names `oh-my-agent-check` as origin, not read and licence not checked) | 2026-12-22, read in full | `agent-stack-layer-audit.md`: the layer table, five failure patterns, audit and fix order, severity scale, quick questions, restated in own words | The JSON report schema, the ripgrep patterns, ECC skill cross-links, and "mandatory before release" wording |
| Standard statistics (Cohen's kappa 1960, exact McNemar test, Wilson interval, Rogan-Gladen correction, unbiased pass@k estimator) | formulas | `scripts/eval_stats.py`, checked by `--selftest` against hand-computed values | None |

## Second reading, 2026-12-28

`MarinaWyss/evaluating-ai-systems` at 6fb332e (submodule `upstream/evaluating-ai-systems`, still no licence: ideas only,
own words, no code, text or data copied). Four read-only subagents read the library and tests, all notebooks and
scripts, every data file, the docs, rubric and images. Added: rulings and mode precedence in the rubric, splits by
scenario and hard-case type, an abstain class, judge domain facts and injection, parser traps, forced-choice ties, three
separate agent scores with a permissive resettable fake, stale retrieval labels, absence-only gates.
Not adopted: its heuristic code checks, several of which a probe showed to misfire, and its same-provider judge default.
The code was not run.

## Claims to treat with caution

- The repo's traces, the production log and the judge example runs are hand-made or recorded from one judge: its rates (for example 8 of 25 failures falling to 4, exact McNemar p = 0.125) illustrate the method and say nothing about real model behavior.
- `pass@k`, `pass^k` and repeated runs are in the video but not in the repo's code; the script implements the standard estimators.
- The video cites outside work (a book on AI engineering for the four evaluation areas, a study of multi-agent failures from 2025, a study of position bias in pairwise judging, a nondeterminism experiment from a lab post, a model-layer fix order credited to a practitioner whose name the transcript spells inconsistently). None of those primary sources was opened; treat their numbers as the video's reporting, and check the primary source before quoting one.
- The repo's own comments name specific model versions and a library pin; these were not verified here.

## Reading limits

The video's visuals were not seen, only the transcript. The subagent that read the repo did not run any of its code and did not read the Phoenix exporter in depth.

## Full read of upstream and archive (2026-12-28)

Mechanisms restated in own words.

- `archive/skills/01-dev/cloud-native-ai/agent-harness-setup/references/model-gates.md` (MIT (repository `LICENSE`))
