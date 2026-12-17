# Trigger evals for `rust-best-practices`

## Should trigger
1. "Refactor this Rust parser to stop cloning strings in loops and switch errors to thiserror."
2. "How should we design compile-time connection state transitions in Rust using PhantomData?"
3. "Run clippy and clean up large enum variants and unwrap calls across this Rust crate."
4. "Profile-guide optimize this Safe Rust binary with LLVM PGO without breaking correctness."

## Should NOT trigger (near-miss)
1. "Plan a step-by-step C++ to TypeScript migration methodology with A/B seed parity." -> `codebase-migration-protocol`
2. "Tighten discriminated unions and Zod boundary validation in this TypeScript module." -> `typescript-best-practices`
3. "Audit this repository for SQL injection and IDOR endpoints." -> `interrogate`
