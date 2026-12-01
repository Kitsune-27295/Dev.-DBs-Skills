# Cloud Infrastructure Checklist

Sources: own synthesis from the ECC fichas (`security-review`); no external page read · Last verified 2026-12-01

Read when the repository carries infrastructure files (Terraform, Helm, compose, CI workflows, cloud console exports). Read-only review of the files; never apply or plan against a live account.

- **Identity:** least-privilege roles, no wildcard actions or resources, no long-lived static keys where short-lived or federated credentials fit, CI identity scoped per pipeline.
- **Network:** nothing open to the whole internet that does not need to be (databases, admin ports, dashboards), private subnets for data stores, egress limited where it matters.
- **Storage:** buckets and volumes private by default, encryption on, public access blocks, versioning or backups for data that matters.
- **Secrets:** held in a secret manager or CI secret store, injected at runtime, never in templates, state files, images or logs; state files treated as sensitive.
- **Logging and detection:** audit trails on, retention set, alerts on identity and permission changes.
- **Pipeline:** third-party actions and base images pinned, workflow permissions minimal, no secrets exposed to untrusted pull requests.
- **Defaults:** defaults that become real credentials or open access when a variable is not overridden count as findings (see class 4 in `SKILL.md`).

Database exposure is `database-audit`; supply-chain depth is `dependency-supply-chain`.
