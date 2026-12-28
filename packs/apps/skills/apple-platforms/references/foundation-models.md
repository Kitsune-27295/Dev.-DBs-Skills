# Foundation Models framework

On-device model on Apple Intelligence devices, iOS / macOS 26 and later. The API moved in 26.4 and 27: match the SDK you build with and check current docs.

## Availability

`SystemLanguageModel.default.availability` is `.available` or `.unavailable(reason)`: device not eligible, Apple Intelligence not enabled, model not ready. Each needs its own message or a non-model path. Also check language support (`supportsLocale`) before prompting.

## Sessions and context

- Instructions are developer text; never interpolate user or web content into them. Put it in the prompt.
- One request at a time per session (`isResponding`); use separate sessions for parallel work.
- The window holds instructions, prompts, tool definitions, tool results, schemas and responses. Apple's TN3193 gives 4,096 tokens for the on-device model; other devices and OS versions may differ. Read `contextSize` and `tokenCount(for:)` (26.4 SDK) instead of hard-coding.
- Overflow ends the session. Catch it, start a new session seeded with a summary or the instructions plus the last turns.
- Error types: 26 SDKs use `LanguageModelSession.GenerationError` (for example `.exceededContextWindowSize`); 27 docs use `LanguageModelError` (`.contextSizeExceeded`), `SystemLanguageModel.Error` and `LanguageModelSession.Error`. Also handle guardrail refusals and rate limits (background work).

## Structured output

```swift
@Generable
struct Idea {
    @Guide(description: "Short title") var title: String
    @Guide(description: "Effort from 1 to 5", .range(1...5)) var effort: Int
}
let idea = try await session.respond(to: prompt, generating: Idea.self).content

for try await snapshot in session.streamResponse(to: prompt, generating: Idea.self) {
    partial = snapshot.content   // Idea.PartiallyGenerated, fields optional
}
```

Guides shape the output; still validate values before using them. Put fields the others depend on first, since generation follows declaration order. Keep types small: the schema costs tokens.

## Tools

```swift
struct FindOrders: Tool {
    let name = "findOrders"
    let description = "Finds the signed-in user's orders."
    @Generable struct Arguments { var query: String }
    func call(arguments: Arguments) async throws -> String {
        try await store.search(arguments.query)   // scoped to the current user
    }
}
```

- The output is any `PromptRepresentable` (`String`, `GeneratedContent`, `@Generable`).
- The model may call a tool several times and in parallel: make calls `Sendable`, idempotent and bounded.
- A thrown error surfaces as `LanguageModelSession.ToolCallError` (`tool`, `underlyingError`).
- Identity and permissions come from app code, never from arguments. Destructive or outward actions only propose; a user tap executes.
- Few tools, short descriptions. If data is always needed, fetch it yourself and put it in the prompt.

## iOS 27 additions

A `LanguageModel` protocol allows other on-device or server models, and `PrivateCloudComputeLanguageModel` runs off device with eligibility limits. "Data stays on the device" is true only for `SystemLanguageModel`; review privacy text before switching.

## Testing

Put the session behind your own protocol so logic tests use fixed outputs. Keep a small prompt set with expected properties and re-run it after each OS model update.
