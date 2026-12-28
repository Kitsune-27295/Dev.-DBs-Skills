# Comment pass

Read before review when a diff adds or keeps code comments. A fresh reviewer, not the author, flags comments to remove;
defer to that reader over the author's attachment to them.

## Scope and brief

The files or diff given, otherwise the diff against the base including the working tree. The comment reviewer edits
comments only. Exempt: licence and legal text, tool directives and generated-code markers, public API documentation,
and facts about things outside your control. Everything that narrates the code or excuses it goes.

## Check the report before accepting

- Reject edits to application code and anything outside the scope.
- Reject deletions of exempt comments, removals with a wrong reason, and flags that treat kept intentional code as
  guilty.
- A comment explaining a surprise in our own code stays removed; reshape the code instead.
- A keep survives only with proof that it concerns something we cannot change. Restore a deleted comment only with an
  exact exemption and scoped proof; an ambiguous or refuted keep is deleted.
- Before accepting a removal or keep of a thin "important" or "do not remove" comment, trace its symbol or its history.
- Audit lint and type suppressions in scope. One affecting correctness or safety is removed together with a fix.
- After one rejected report, rerun once with the failure named; a second rejection is reported open.

## Act

- Fix trivial accepted flags by deleting the dead path, dropping the parameter or using the real API.
- Remove every workaround the comments named, with the smallest root-cause fix in scope; report what is out of scope.
- A comment that states a constraint nothing enforces: `principle-fix-root-causes` turns it into a type, test or lint
  (offer it; adding one needs approval when it widens the task).

Report counts of deletions, restores, reruns, design sketches, fixes, encoding offers and encodings, unenforced
constraints, and open work.
