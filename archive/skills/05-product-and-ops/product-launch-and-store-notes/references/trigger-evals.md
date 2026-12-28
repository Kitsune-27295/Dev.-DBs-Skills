# Trigger evals for `product-launch-and-store-notes`

## Should trigger
1. "Generate App Store (<=4000 chars) and Google Play (<=500 chars) release notes from git log v1.4..HEAD."
2. "Plan a 3-phase SaaS launch strategy covering owned, rented, and borrowed channels."
3. "Check whether our unit pricing, fixed costs, and capacity support a profitable Year 1 business plan."

## Should NOT trigger (near-miss)
1. "Write a Conventional Commit message and GitHub PR body." -> `git-branch-and-pull-requests`
2. "Summarize internal standup meeting notes." -> `meeting-minutes`
3. "Write API reference documentation for our TypeScript SDK." -> `technical-writing`
