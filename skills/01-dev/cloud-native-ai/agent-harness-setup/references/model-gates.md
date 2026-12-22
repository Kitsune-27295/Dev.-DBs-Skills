# Gates for projects that call a model

Read only when the project's own code sends prompts to a model. The host guard does not cover this.

## Order of adoption

Add each layer when the project has the thing it protects.

| Layer | Minimum | Verify by |
|---|---|---|
| Provider port | domain code imports no provider SDK | architecture test |
| Prompt artifact | file with id, version, owner, inputs, expected output; no literal prompts in domain code | lint |
| Untrusted content | framed as data; the injection detector is a signal, least privilege is the barrier | adversarial cases plus legitimate controls |
| Retrieval (if any) | citations checked; abstain without evidence; retrieval failure is not abstention | labelled queries |
| Tools (if any) | read-only by default, small catalogue, identity passed per call once there is more than one user | allow and deny tests |
| Call event | prompt id and hash, model id, tokens, latency, validator result; content off by default | fixture |
| Eval before release | prompt lock (below) with identity ("who are you?") and instruction-override cases | change one byte, CI must fail |

Building the eval set, rubrics and judges belongs to `ai-evals`.

## Prompt lock

A committed file, written only by the eval runner: for each prompt `{id, sha256, model_id, eval_set_sha256, passed}`. CI recomputes the hashes and fails when a prompt, model or eval set differs from the lock. The lock shows that a run was recorded, not that it was honest: keep the deciding set human-labelled and review lock diffs. A judge model decides nothing until calibrated against human labels.

## Deferred until measured

| Capability | Add when |
|---|---|
| Semantic cache | a paid provider with a material bill, or measured slow repeated queries |
| Difficulty routing | two models for one role with a measured quality and latency gap |
| RBAC, OAuth | a second human user, or a service exposed beyond loopback |

A wrong cached answer is worse than a slow one; record the trigger and the measurement instead of building ahead.
