# Trigger evals for `codebase-migration-protocol`

## Should trigger
1. "Port this legacy C++ simulation engine into TypeScript/WebAssembly with differential output parity."
2. "We want to migrate a 30k-line Python 2 CLI to Go step by step without breaking behavior."
3. "Design a verifiable methodology to rewrite our Java batch processor in Rust or C# and prove output equivalence."
4. "Run A/B differential parity checks between our legacy Fortran solver and the new ported binary."

## Should NOT trigger (near-miss)
1. "Review this new Rust struct to decide between borrowing and Cow." -> `rust-best-practices`
2. "Rename a single TypeScript internal interface across callers in one PR." -> `principle-migrate-callers-then-delete-legacy-apis`
3. "Audit this codebase to make shallow modules deeper." -> `architect`
4. "Vet this benchmark speedup number before publishing." -> `benchmark-checklist`
