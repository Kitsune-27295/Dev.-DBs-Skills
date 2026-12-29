# SwiftUI and Liquid Glass

iOS 26 / 27 era, checked 2026-12-28. Check current docs.

## State ownership

| Need | Use |
|---|---|
| view-owned value or `@Observable` model | `@State private` |
| write access to a parent's value | `@Binding` |
| bindings into a passed-in `@Observable` | `@Bindable` |
| shared dependency | `.environment(obj)` and `@Environment(Type.self)` |

- A passed-in model stored in `@State` keeps the first instance; later values from the parent are ignored. Pass it as a plain property, or change the view's `.id` when a new identity is wanted.
- A default argument such as `init(model: Model = Model())` builds a throwaway object on each parent update.
- `.task(id:)` restarts work when the input changes and cancels it on disappear; handle `CancellationError` quietly and show other errors. `try?` turns a failure into an empty list.
- `ForEach` needs stable model ids, not indices or `UUID()` created in `body`.

## Building with Xcode 27 (`@State` is a macro, TN3211)

- Initial values are now lazy, so a class is created once.
- In `init`, set every non-`@State` stored property before assigning a `@State` one.
- `@State var x = 0` then `self.x = 42` in `init` is silently ignored: remove the inline default.
- `@State` cannot be combined with another property wrapper.
- A view with private `@State` no longer gets a memberwise initializer for use from extensions; write it.
- `.background` / `.overlay` with a modified `ShapeStyle` may become ambiguous: use the closure form.

## Liquid Glass

```swift
GlassEffectContainer(spacing: 16) {
    HStack(spacing: 16) {
        Button("Edit", action: edit)
        Button("Share", action: share)
    }
    .buttonStyle(.glass)
}
```

- Standard bars, sheets and controls adopt glass when rebuilt. Remove custom backgrounds behind them before adding effects.
- Custom views: `.glassEffect(.regular.tint(c).interactive(), in: shape)`, applied after layout and appearance modifiers. `.interactive()` only on things that respond.
- Glass cannot sample other glass: group neighbors in one `GlassEffectContainer`. Morphing needs `glassEffectID(_:in:)` with a shared `@Namespace` inside it, and an animated change.
- Put it on the control layer, not on list rows or content cards; many containers cost frame time.
- UIKit: `UIVisualEffectView(effect: UIGlassEffect())`; add subviews to `contentView`; group with `UIGlassContainerEffect`; shape with `cornerConfiguration` or layer radius.
- Gate with `if #available(iOS 26, *)` and give older systems a material fallback.

## Widgets

- Read `@Environment(\.widgetRenderingMode)`; in `.accented` mode the system recolors content, so color alone cannot carry meaning.
- `.widgetAccentable()` splits accent from primary; images may need `.widgetAccentedRenderingMode`.
- Use `.containerBackground(for: .widget)`; the system may remove it.

## Check before done

Light, dark, clear and tinted appearances, Reduce Transparency, Reduce Motion, Increase Contrast, largest Dynamic Type, and VoiceOver labels on icon-only buttons.
