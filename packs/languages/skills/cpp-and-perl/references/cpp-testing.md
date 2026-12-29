# C++ tests, sanitizers, coverage

Check current CMake, GoogleTest and compiler docs; flags differ per toolchain.

## Contents
- CMake and GoogleTest
- Running and filtering
- Sanitizers
- Coverage
- Flakiness and fuzzing

## CMake and GoogleTest

```cmake
include(FetchContent)
FetchContent_Declare(googletest
  URL https://github.com/google/googletest/archive/refs/tags/v1.17.0.zip)  # pin; add URL_HASH
set(gtest_force_shared_crt ON CACHE BOOL "" FORCE)  # MSVC runtime match
FetchContent_MakeAvailable(googletest)
add_executable(unit_tests tests/unit/clamp_test.cpp)
target_link_libraries(unit_tests PRIVATE my_lib GTest::gmock_main)
enable_testing()
include(GoogleTest)
gtest_discover_tests(unit_tests)
```

Fetching is a download; use the project's package manager if it has one. `ASSERT_*` stops the test (preconditions), `EXPECT_*` continues. Mock with `MOCK_METHOD` for interactions; use a fake for stateful behavior.

## Running and filtering

```bash
ctest --test-dir build -R '^UserStoreTest\.' --output-on-failure --no-tests=error
./build/unit_tests --gtest_filter=UserStoreTest.FindsExistingUser
./build/unit_tests --gtest_filter='Clamp*' --gtest_repeat=100 --gtest_shuffle
```

A `--gtest_filter` that matches nothing still exits 0; read the count.

## Sanitizers

- Address plus undefined in one build: `-fsanitize=address,undefined -fno-omit-frame-pointer -fno-sanitize-recover=all`, for compile and link. Without the last flag, undefined behavior prints a message and the test still passes.
- Thread sanitizer needs its own build; it cannot be combined with address.
- MSVC has `/fsanitize=address` but no undefined-behavior or thread sanitizer.
- Instrument all code under test, not just the test target.

## Coverage

- GCC: compile and link with `--coverage`, run tests, then `lcov --capture` and `genhtml` (or `gcovr`).
- Clang: `-fprofile-instr-generate -fcoverage-mapping`. CTest runs each discovered test as its own process, so a fixed profile name is overwritten: set `LLVM_PROFILE_FILE="build/prof/%p.profraw"`, then `llvm-profdata merge -sparse build/prof/*.profraw -o all.profdata` and `llvm-cov report ./build/unit_tests -instr-profile=all.profdata`.

## Flakiness and fuzzing

No sleeps for synchronization: use condition variables, latches or futures with bounded waits. Unique temp directory per test, injected clock, fixed random seed, no network. Add a libFuzzer entry point (`LLVMFuzzerTestOneInput`, `-fsanitize=fuzzer,address`) for parsers only when the project can run Clang; bound the run time.
