# Flutter and Dart

Checked 2026-12-28. Check current docs.

## Version breaks models often miss

- Riverpod 3: failing providers retry automatically (up to 10 times; disable with `retry: (count, error) => null` on the scope or provider); failures read through a provider arrive wrapped in `ProviderException`; off-screen listeners pause; `StateProvider`, `StateNotifierProvider` and `ChangeNotifierProvider` moved to `legacy.dart`; `Ref` has no type parameter or subclasses.
- Freezed 3: the class must be `abstract class X with _$X` or `sealed class`.
- go_router has no built-in `GoRouterRefreshStream`; write the adapter:

```dart
class StreamListenable extends ChangeNotifier {
  StreamListenable(Stream<Object?> stream) {
    _sub = stream.listen((_) => notifyListeners());
  }
  late final StreamSubscription<Object?> _sub;
  @override
  void dispose() {
    _sub.cancel();
    super.dispose();
  }
}
```

- `flutter_secure_storage` 10 replaced the EncryptedSharedPreferences backend (Jetpack Security is deprecated). Upgrade through 10 before 11+ and test that stored sessions survive.

## Traps

- After any `await`: `if (!context.mounted) return;` before using a `BuildContext`; in a `State`, `mounted` before `setState`.
- `(a(), b()).wait` throws `ParallelWaitError`, not the original exception, so `on ApiException` misses it.
- Dio refresh: use a second `Dio` without this interceptor, share one in-flight refresh future, mark the request as retried, and wrap the retry so its failure calls `handler.reject`; an exception escaping `onError` can leave the request hanging. A consumed `FormData` must be rebuilt.
- `--dart-define` values are readable in the binary.
- Set `FlutterError.onError`, `PlatformDispatcher.instance.onError` and `ErrorWidget.builder` once in `main`, not in `build`.
- `try { } catch (e)` also catches `Error` (bugs); name exception types.

## Review order

1. Correctness: impossible state combinations (use sealed types or `AsyncValue`), missing disposal of subscriptions, controllers and timers, context after await.
2. Rebuild scope: widgets as classes rather than `_buildX()` methods, `const`, narrow consumers and selectors.
3. `build()` is pure: no I/O, `listen`, sorting of large lists; lazy `builder` lists.
4. Security and input: secure storage, deep-link parsing, no user data in logs.
5. Accessibility and l10n: `Semantics`, 48 dp targets, text scaling, ARB plurals instead of concatenation, RTL.
6. Tests: state transitions including error and retry; widget tests with overridden providers or fakes; golden tests pinned to one platform because rendering differs.

Judge by the project's state library (BLoC, Riverpod, Provider, GetX, MobX, Signals): each has its own disposal and selector mechanism. Do not ask for a migration in a review.

Analyzer: `strict-casts`, `strict-inference`, `strict-raw-types`, `unawaited_futures`. Regenerate generated files with `dart run build_runner build` and never edit them.
