# React Native and Expo

Checked 2026-12-28. Check current docs and the SDK changelog.

## Versions

- From Expo SDK 55 the New Architecture cannot be disabled; SDK 54 is the last with the opt-out. Audit native dependencies first.
- Upgrade one SDK at a time with `npx expo install expo@^<n>.0.0 --fix`, then `npx expo-doctor`. Add native packages with `npx expo install`, not the bare package manager, to get matching versions.
- With prebuild, edits inside `ios/` and `android/` are regenerated away: use config plugins.

## Expo Router

- Keep route files thin. Every route is reachable by URL.
- Params are strings or string arrays. Parse them, and redirect declaratively; calling `router.replace` during render is a side effect in render.

```tsx
const Params = z.object({ id: z.string().min(1) })

export default function Route() {
  const parsed = Params.safeParse(useLocalSearchParams())
  if (!parsed.success) return <Redirect href="/" />
  return <Profile id={parsed.data.id} />
}
```

- Auth gating: `Stack.Protected guard={...}` (SDK 53+) or a redirect in the layout; wait for the session to load before deciding, or users bounce to login.

## State and data

- Server cache (TanStack Query or SWR), a small client store, params, form library: one home each.
- TanStack Query does not know about app focus or connectivity in React Native: wire `focusManager` to `AppState` and `onlineManager` to a network listener.
- A screen stays mounted under the stack; refresh on focus (`useFocusEffect`), not only on mount.
- Effects that request permissions or location guard against unmount, handle rejection, and handle "denied, cannot ask again" with a link to settings.

## Lists and rendering

- `FlatList` or `FlashList`, never `.map` of a large array in a `ScrollView`. Do not nest a virtualized list in a same-direction `ScrollView`.
- Stable `keyExtractor`; FlashList 2 is New Architecture only and drops `estimatedItemSize`.
- Animate with Reanimated on the UI thread; keep heavy JS off transitions.

## Secrets and storage

- `EXPO_PUBLIC_*` values are inlined into the bundle.
- `expo-secure-store` for tokens. Some iOS releases refused values above about 2048 bytes; Keychain items can survive reinstall on iOS (not guaranteed, so clear on first launch if that matters); changing biometrics invalidates `requireAuthentication` items; exclude them from custom Android backup rules. Wrap calls in `try/catch`.
- `AsyncStorage` and MMKV without a key are plain storage.

## Releases

An over-the-air update can ship only JavaScript and assets compatible with the installed native build: set `runtimeVersion` so it cannot reach an older binary, and roll out gradually. Publishing needs the user's authorization. Store rules limit what OTA may change.
