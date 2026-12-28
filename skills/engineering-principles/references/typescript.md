# TypeScript

Read whenever you read or edit a `.ts` or `.tsx` file. These are the TypeScript form of the data-shape and boundary steps.

## Contents

- Model the types
- Parse at the boundary
- Narrow without lying
- Shape code, tests and logs

## Model the types

- **Variants are a discriminated union.** One discriminant name (`kind`, `type` or `tag`) used everywhere, a unique literal per variant. No bag of optional fields and booleans.
- **Brand** a primitive as `string & { readonly __brand: "X" }`, one convention per codebase, only when a raw value could be passed where that meaning is expected, not by reflex.
- A brand is produced only by a verifying type guard (`input is X`), never by `as`.

```ts
type AgentId = string & { readonly __brand: "AgentId" };
const isAgentId = (input: string): input is AgentId => /^[0-9a-f-]{36}$/.test(input);
```

- **Build values that cannot be wrong:** non-empty is `[T, ...T[]]`, even length is `[T, T][]`, a range is a start plus a duration, not a start and an end.
- **Keep the simplest total type.** `T[]` stays while every operation on it is total. Strengthen to a non-empty type only when the loose one forces `!`, a cast or a "should never happen" throw; the other total choice is returning `T | undefined`.
- **Derive before declaring:** `Pick`, `Omit`, `Parameters`, `ReturnType`, `Awaited` and `typeof` come before a new interface, and generated types before a hand copy.

## Parse at the boundary

- External data (JSON, RPC, IPC, environment, files, database results) is typed `unknown`, never `any`, and narrowed before use.
- Before hand-writing a property-by-property guard, use the repository's runtime schema library and infer the type from the schema. Never keep a schema, an interface and a guard in parallel. Do not add a schema dependency for one guard.
- Use the non-throwing parse (`safeParse` or the library's equivalent) when invalid input is an expected branch.
- When the type exists first, annotate the validator with it (`z.ZodType<T>` in Zod), so a validator that proves less than the type fails to compile.
- Parse wire formats ignoring unknown fields, so a forward-compatible change does not break old clients.
- Persisted JSON is a versioned blob, with error handling around the parse.

## Narrow without lying

- No `as` casts on unproven data. Cast only after the claim was validated.
- Prefer, in this order: a `switch` on the discriminant, `in`, `typeof` or `instanceof`, a user-defined guard, `as`.
- A type guard must verify what it claims; a lying guard is worse than `as`, because the name says it is safe. Name it `isX` or `hasX`.
- Use `satisfies`, not `as`, to validate a value without widening its literal types.
- Removing an existing `as`: find why inference fails. A missing discriminant gets one; a too-wide source type is narrowed; an untyped boundary is parsed with the schema that owns the shape; only what stays inexpressible gets a brand or `satisfies`.
- Make variants exhaustive: in the default arm assign the value to a `never` local, so a new variant fails the compile. `return` it in a value switch, `void` it in a statement switch.

```ts
default: {
  const unreachable: never = shape;
  return unreachable;
}
```

## Shape code, tests and logs

- Pass one object instead of several positional arguments, so order documents itself and cannot be swapped. Skip this on hot paths (per-frame render, tokenizers, parsers, tight loops).
- Do not mock what you can run. Test with the framework's real primitives, including its checks for leaked resources and undisposed objects.
- Log through the project's structured logger, with the ids needed to debug from an id.
- No `console.log` in shipped code.
