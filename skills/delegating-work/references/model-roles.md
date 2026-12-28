# Models and effort by role

Read when setting reasoning effort, keeping per-role choices, or reaching for the costliest model.

## Choosing

- Mid tier is the floor for reviewers and for implementers working from prose. A scoped re-review of a small fix diff
  takes a cheap-to-mid model.
- The most expensive model runs outside a comparison panel only if the user named it, or two runs of the same brief on
  the default top model failed its check. Say which.
- Set reasoning effort per job, not only the model: raise one step for the hardest work (up to the cap), lower one for
  judgment, two or more for routine work. Panel seats keep their listed level.

## Keeping per-role choices

- Detect the models actually available to dispatch (tool enum, API or CLI). If none can be detected, ask the user.
  Never record a model id that was not confirmed.
- "Inherit parent" or "auto" is always a valid value: dispatch without a model so the worker runs on the session model.
- Keep the choices in one overridable config. On a rerun read it as the current choices; a deleted line falls back to
  the skill default.
- Offer a reasoning budget (large, medium, small) that shifts every role's effort by 0, 1 or 2 steps down, with a cap,
  keeping the user's overrides of model family or list.
- If a budgeted variant is unavailable, take the same family's highest effort at or below the target; otherwise mark
  the role as needing a choice.
- For a panel role the list length is the number of workers. A single cross-judge is taken in list order from a vendor
  other than the parent's, and an "inherit" entry never judges.
- Show every role with its model, flag unavailable ones and dropped lines, and get confirmation before writing.
- Validate every configured model against the available set; if one is unavailable, stop and ask again.
