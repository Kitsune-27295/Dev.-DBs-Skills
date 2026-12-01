#!/usr/bin/env python3
"""Example security hook (PreToolUse, Bash). Standard library only, no network, no shell, no writes, no subprocess.

Role: block a tiny denylist of shell commands. It exists to show the safety pattern, not to be a complete guard.

    python example_guard_hook.py [--fail-open] [--dry-run] [--max-bytes N] [--idle-seconds S] [--deadline-seconds S]
    python example_guard_hook.py --capabilities      # print what the hook can do, then exit

Contract (tested by test_example_guard_hook.py):
  * no decision        -> empty stdout, empty stderr, exit 0
  * block              -> empty stdout, fixed reason on stderr, exit 2 (the payload is never echoed)
  * input truncated, not JSON, unreadable, or idle past the deadline
        -> blocks by default (fail-closed); with --fail-open it stays silent and exits 0
  * HOOK_EXAMPLE_DISABLE=1 -> silent exit 0 before anything is read
  * an invalid numeric option (nan, inf, <= 0, not a number, value missing) takes the same declared mode
  * --dry-run or HOOK_EXAMPLE_DRYRUN=1 -> report on stderr what would have happened, exit 0
"""

from __future__ import annotations

import json
import math
import os
import re
import sys
import threading

DEFAULT_MAX_BYTES = 64 * 1024
DEFAULT_IDLE_SECONDS = 2.0
DEFAULT_DEADLINE_SECONDS = 5.0

CAPABILITIES = {"reads": ["stdin"], "writes": [], "network": False, "spawns_processes": False}

DENY_PATTERNS = (
    re.compile(r"\brm\s+-[a-zA-Z]*[rR][a-zA-Z]*[fF]|\brm\s+-[a-zA-Z]*[fF][a-zA-Z]*[rR]"),
    re.compile(r"\b(curl|wget)\b[^|;&]*\|\s*(sudo\s+)?(sh|bash|zsh)\b"),
)

REASONS = {
    "rule": "blocked: command matches a deny rule of the example guard hook",
    "bad-input": "blocked: hook input was truncated, unreadable or not valid JSON (fail-closed)",
}


def read_stdin(max_bytes: int, idle_seconds: float) -> bytes | None:
    """Return the bytes read, or None when input is oversized or EOF did not arrive in time.

    The read runs in a daemon thread so a stdin that never closes cannot hang the hook; the caller exits the
    process, which ends the thread. Reading one byte past the cap detects truncation without buffering more.
    """
    result: dict[str, bytes] = {}
    done = threading.Event()

    def worker() -> None:
        chunks: list[bytes] = []
        total = 0
        while total <= max_bytes:
            chunk = sys.stdin.buffer.read(min(8192, max_bytes + 1 - total))
            if not chunk:
                break
            chunks.append(chunk)
            total += len(chunk)
        result["data"] = b"".join(chunks)
        done.set()

    threading.Thread(target=worker, daemon=True).start()
    if not done.wait(idle_seconds):
        return None
    data = result["data"]
    return None if len(data) > max_bytes else data


def decide(data: bytes | None) -> str | None:
    """Return a reason key to block, or None for no decision."""
    if data is None:
        return "bad-input"
    try:
        event = json.loads(data.decode("utf-8"))
    except (UnicodeDecodeError, ValueError):
        return "bad-input"
    if not isinstance(event, dict):
        return "bad-input"
    if event.get("tool_name") != "Bash":
        return None
    tool_input = event.get("tool_input")
    command = tool_input.get("command") if isinstance(tool_input, dict) else None
    if not isinstance(command, str):
        return None
    return "rule" if any(p.search(command) for p in DENY_PATTERNS) else None


def finish(reason: str | None, fail_open: bool, dry_run: bool) -> int:
    if reason is None:
        return 0
    if reason == "bad-input" and fail_open:
        return 0
    if dry_run:
        sys.stderr.write(f"[dry-run] would block ({reason})\n")
        return 0
    sys.stderr.write(REASONS[reason] + "\n")
    return 2


def option(argv: list[str], name: str, default: float) -> float:
    """Numeric option: the default when absent; ValueError when present but missing, non-numeric, nan, inf or <= 0."""
    if name not in argv:
        return default
    index = argv.index(name) + 1
    if index >= len(argv):
        raise ValueError(name)
    value = float(argv[index])
    if not math.isfinite(value) or value <= 0:
        raise ValueError(name)
    return value


def main(argv: list[str]) -> None:
    if "--capabilities" in argv:
        print(json.dumps(CAPABILITIES))
        sys.stdout.flush()
        os._exit(0)
    if os.environ.get("HOOK_EXAMPLE_DISABLE") == "1":
        os._exit(0)

    fail_open = "--fail-open" in argv
    dry_run = "--dry-run" in argv or os.environ.get("HOOK_EXAMPLE_DRYRUN") == "1"

    # Wall-clock watchdog: whatever goes wrong, the process ends by the deadline with the declared failure mode.
    def expire() -> None:
        code = finish("bad-input", fail_open, dry_run)
        sys.stderr.flush()
        os._exit(code)

    watchdog = threading.Timer(DEFAULT_DEADLINE_SECONDS, expire)
    watchdog.daemon = True
    watchdog.start()
    try:
        # Invalid option values (nan, inf, <= 0, not a number) take the declared mode like any other bad input.
        max_bytes = int(option(argv, "--max-bytes", DEFAULT_MAX_BYTES))
        idle = option(argv, "--idle-seconds", DEFAULT_IDLE_SECONDS)
        deadline = option(argv, "--deadline-seconds", DEFAULT_DEADLINE_SECONDS)
        watchdog.cancel()
        watchdog = threading.Timer(deadline, expire)
        watchdog.daemon = True
        watchdog.start()
        code = finish(decide(read_stdin(max_bytes, min(idle, deadline))), fail_open, dry_run)
    except Exception:  # unexpected failure: take the declared failure mode, never leak details
        code = finish("bad-input", fail_open, dry_run)
    watchdog.cancel()
    sys.stderr.flush()
    os._exit(code)


if __name__ == "__main__":
    main(sys.argv[1:])
