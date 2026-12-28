#!/usr/bin/env bash
# Find which test file creates an unwanted file or directory.
# Usage: bash find-polluter.sh <path_that_should_not_exist> <test_file_glob>
# Example: bash find-polluter.sh .git 'src/**/*.test.ts'
# TEST_CMD sets the runner (default "npm test"); the test file is appended to it.
# Exit: 0 no polluter found, 1 polluter found, 2 usage or nothing to search.
set -u

if [ $# -ne 2 ]; then
  echo "Usage: $0 <path_that_should_not_exist> <test_file_glob>" >&2
  exit 2
fi

target="$1"
pattern="${2#./}"
read -r -a runner <<< "${TEST_CMD:-npm test}"

if [ -e "$target" ]; then
  echo "$target already exists; remove what an earlier run created, then search again." >&2
  exit 2
fi

# find -path cannot match "**/" against zero directory levels, so try it collapsed too.
files=$(find . \( -path "./$pattern" -o -path "./${pattern//\*\*\//}" \) | sort -u)
if [ -z "$files" ]; then
  echo "No test file matches: $pattern" >&2
  exit 2
fi
total=$(printf '%s\n' "$files" | wc -l | tr -d ' ')
echo "Matched $total test files:"
printf '%s\n' "$files"

count=0
while IFS= read -r file; do
  count=$((count + 1))
  echo "[$count/$total] $file"
  # The test's own result does not matter here, only the unwanted state.
  "${runner[@]}" "$file" < /dev/null > /dev/null 2>&1 || true
  if [ -e "$target" ]; then
    echo "Polluter: $file"
    echo "Created:"
    ls -ld "$target"
    echo "Rerun alone: ${runner[*]} $file"
    exit 1
  fi
done <<< "$files"

echo "No polluter found in $total test files."
