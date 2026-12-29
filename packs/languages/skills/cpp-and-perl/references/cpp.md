# C++ review points

Basis: C++ Core Guidelines (living document; check current text). Version features need the matching standard.

## Contents
- Classes and interfaces
- Lifetime and conversions
- Errors
- Threads
- Templates and headers
- Performance

## Classes and interfaces

- Single-argument constructors are `explicit`; a constructor leaves the object fully valid or throws.
- A base class destructor is public virtual or protected non-virtual. Mark overrides `override`.
- Do not call virtual functions from constructors or destructors: the derived part is not there.
- No `memcpy` or `memset` on non-trivially-copyable types.
- `const` or reference data members delete assignment; use them only when that is wanted.
- Return values (a struct for several) instead of output parameters. Do not return `const T` or `T&&`.
- A move constructor and move assignment should be `noexcept`, or containers copy on reallocation. Check what the moved-from object looks like: a defaulted move resets a `unique_ptr` but not a separate `size_`, so a later copy reads through null. Write the move to zero it.

## Lifetime and conversions

- Dangling sources: `string_view` of a temporary, reference into a `vector` kept across `push_back`, lambda capturing by reference that outlives the scope or runs on another thread.
- Initialize at declaration. `{}` rejects narrowing. No C-style casts; no casting away `const`. Watch signed/unsigned mixing.

## Errors

- Throw by value, catch by `const&`; derive from a standard exception; never let a destructor throw.
- Follow the project's policy (exceptions, error codes, `std::expected` in C++23). `noexcept` turns an escaping exception into `std::terminate`.
- Pair every C resource with a wrapper or a `unique_ptr` with a deleter.

## Threads

- `std::lock_guard<std::mutex>{m_};` creates a temporary that unlocks at once. Name it.
- `std::scoped_lock lock(a.m, b.m);` avoids lock-order deadlock; it is still undefined if both are the same mutex, so reject self-transfer first.
- Do not call callbacks or unknown code while holding a lock. Prefer `std::jthread` (C++20) to detached threads.
- Lock-free code needs a measured reason and a reviewer who knows the memory model.

## Templates and headers

Constrain templates with concepts (C++20); prefer `constexpr` functions to metaprogramming; overload instead of specializing function templates. Headers are self-contained, guarded, and never `using namespace` at global scope.

## Performance

Measure before optimizing. Prefer contiguous containers; reach for `'\n'` over `std::endl`, which flushes.
