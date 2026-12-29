# Sources

All repository sources are from `upstream/ecc` (MIT, Copyright (c) 2026 Affaan Mustafa). Text was rewritten.

| Source | Contributed, or why nothing | Licence |
|---|---|---|
| `upstream/ecc/skills/foundation-models-on-device/SKILL.md` | availability, sessions, guided generation, tools, streaming; `ToolOutput` return and stream shape corrected | MIT |
| `upstream/ecc/skills/ios-icon-gen/SKILL.md` | two icon sources, match existing style; PNG ladder replaced by vector imageset | MIT |
| `upstream/ecc/skills/ios-icon-gen/scripts/generate_icons.swift` | nothing copied: in-app SF Symbols need no export | MIT |
| `upstream/ecc/skills/ios-icon-gen/scripts/iconify_gen.sh` | Iconify SVG endpoint and size parameter; script replaced | MIT |
| `upstream/ecc/skills/liquid-glass-design/SKILL.md` | container, morphing, UIKit and widget rules | MIT |
| `upstream/ecc/skills/swift-actor-persistence/SKILL.md` | actor-owned storage, atomic writes; silent-empty load treated as a defect | MIT |
| `upstream/ecc/skills/swift-concurrency-6-2/SKILL.md` | `@concurrent`, isolated conformances; default behavior corrected to depend on feature flags | MIT |
| `upstream/ecc/skills/swift-protocol-di-testing/SKILL.md` | narrow boundary protocols, error-injecting fakes | MIT |
| `upstream/ecc/skills/swiftui-patterns/SKILL.md` | state wrapper choice, stable identity, async in `.task` | MIT |

## Facts checked on 2026-12-28 (no text reused)

- Apple documentation JSON: Foundation Models updates, context window, tool calling, `streamResponse`, `ResponseStream.Snapshot`; technote TN3211.
- swift-evolution SE-0461.
- Web search, secondary only: SF Symbols restrictions, per-set Iconify licences, iOS 27 opt-out removal (developer forums), Icon Composer.

## Not verified

No Xcode or Apple SDK here (see the run below). SwiftPM setting names, `supportsLocale`, UIKit shape APIs, widget behavior and the asset-catalog build of the SVG imageset come from general knowledge. The Python snippet was run.

## Executed 2026-12-29

Image `swift:latest` (Swift 6.4.4, Linux); local Python 3.12 on Windows.

- Ran: the actor block built under default `MainActor` isolation and the two upcoming features, with a Swift Testing case and `swift test`; the icon script, including its refusal to overwrite.
- Parsed only (`swiftc -parse`): the two Foundation Models blocks and the Liquid Glass block.
- Not run: anything needing Apple SDKs or Xcode (FoundationModels, SwiftUI, UIKit, widgets, asset catalog build, `xcodebuild`).
