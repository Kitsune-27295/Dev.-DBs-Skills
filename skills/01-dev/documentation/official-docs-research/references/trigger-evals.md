# Trigger evals for `official-docs-research`

## Should trigger
1. "Look up the latest official Remotion `Sequence` and `useVideoConfig` API parameters before implementing."
2. "Check the official Stripe / Next.js / Pydantic v2 docs for our installed version in `pyproject.toml` before writing the adapter."
3. "Fetch the up-to-date official documentation for this CLI flag so we don't rely on outdated examples."
4. "Verify whether this library method is deprecated in version 5.x using primary documentation."

## Should NOT trigger (near-miss)
1. "Write a README and Diátaxis tutorial for our repository." -> `technical-writing`
2. "Why was commit `abc123` written this way in our git history?" -> `why`
3. "Draw an architecture flowchart from these source files." -> `mermaid-diagram`
4. "Audit this repository's dependencies for CVEs." -> `interrogate`
