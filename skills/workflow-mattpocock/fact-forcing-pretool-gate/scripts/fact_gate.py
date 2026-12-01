#!/usr/bin/env python3
"""PreToolUse hook: deny the first edit of each file in a session until the agent has stated facts, then allow the retry.

Example hook, standard library only: no network, no shell, never reads the file being edited and never prints
file content. Reads the hook JSON on stdin; exit 2 denies (message on stderr), exit 0 allows.

Behaviour:
- Only edit-like tools are gated (Edit, Write, MultiEdit, NotebookEdit); every other tool is allowed untouched.
- First attempt on a path in a session: record a marker, deny, and say which facts to state.
- Any later attempt on the same path in the same session: allow.
- Fail closed: unreadable, oversized or never-closing input, a missing path or an unwritable or foreign state
  folder deny with a reason.

Input: at most MAX_BYTES are read and end of input must arrive within IDLE_SECONDS (read in a daemon thread; the
process ends with os._exit, so a stdin that never closes cannot hang the hook).

State: one empty marker file per (session, path) under FACT_GATE_STATE_DIR, default a per-user folder
(~/.cache/fact-gate, or %LOCALAPPDATA%/fact-gate on Windows), created with mode 0700 and, on POSIX, refused when it
is a symlink or owned by someone else. Never a shared temp folder. Delete that folder to reset the gate.
"""

from __future__ import annotations

import hashlib
import json
import os
import stat
import sys
import threading
from pathlib import Path
from typing import NoReturn

MAX_BYTES = 64 * 1024
IDLE_SECONDS = 2.0

GATED_TOOLS = frozenset({"Edit", "Write", "MultiEdit", "NotebookEdit"})

FACTS_REQUEST = (
    "FACT GATE: before the first change to {path} in this session, state in plain text: "
    "(1) which files or functions call or import it, from a search you ran just now; "
    "(2) what else must change or be re-checked if this edit lands; "
    "(3) what the file's own contract, docs or tests say it must keep doing; "
    "(4) the user's request, quoted. Then repeat the same edit."
)


def deny(reason: str) -> NoReturn:
    sys.stderr.write(reason + "\n")
    sys.stderr.flush()
    os._exit(2)


def read_stdin(max_bytes: int, idle_seconds: float) -> bytes | None:
    """Return the bytes read, or None when the input is oversized or end of input did not arrive in time."""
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


def state_dir() -> Path:
    override = os.environ.get("FACT_GATE_STATE_DIR")
    if override:
        return Path(override)
    if os.name == "nt":
        base = Path(os.environ.get("LOCALAPPDATA") or Path.home() / "AppData" / "Local")
    else:
        base = Path(os.environ.get("XDG_CACHE_HOME") or Path.home() / ".cache")
    return base / "fact-gate"


def ensure_private_dir(path: Path) -> None:
    """Create the folder with mode 0700; on POSIX refuse a symlink or a folder owned by another user."""
    path.mkdir(mode=0o700, parents=True, exist_ok=True)
    if os.name == "nt":
        return
    info = path.lstat()
    if stat.S_ISLNK(info.st_mode) or not stat.S_ISDIR(info.st_mode) or info.st_uid != os.geteuid():
        raise OSError("state folder is not a private folder of this user")
    if info.st_mode & 0o077:
        path.chmod(0o700)


def digest(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8", "replace")).hexdigest()[:32]


def main() -> None:
    try:
        data = read_stdin(MAX_BYTES, IDLE_SECONDS)
        if data is None:
            raise ValueError("oversized or unterminated input")
        payload = json.loads(data.decode("utf-8"))
    except (ValueError, OSError):  # includes JSON and Unicode decode errors
        deny("FACT GATE: the hook input could not be parsed, so the edit cannot be checked. Edit denied.")
    if not isinstance(payload, dict):
        deny("FACT GATE: the hook input is not a JSON object. Edit denied.")

    if payload.get("tool_name") not in GATED_TOOLS:
        return

    tool_input = payload.get("tool_input")
    tool_input = tool_input if isinstance(tool_input, dict) else {}
    raw_path = tool_input.get("file_path") or tool_input.get("notebook_path")
    if not isinstance(raw_path, str) or not raw_path:
        deny("FACT GATE: the edit names no file path, so it cannot be checked. Edit denied.")

    path = os.path.normcase(os.path.abspath(raw_path))
    session = digest(str(payload.get("session_id") or "no-session"))
    marker = state_dir() / session / digest(path)

    if marker.exists():
        return

    try:
        ensure_private_dir(state_dir())
        ensure_private_dir(marker.parent)
    except OSError:
        deny("FACT GATE: the state folder is not writable, so the gate cannot remember approvals. Edit denied.")
    try:
        os.close(os.open(marker, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600))
    except FileExistsError:
        return  # a parallel call recorded the first attempt a moment ago
    except OSError:
        deny("FACT GATE: the state folder is not writable, so the gate cannot remember approvals. Edit denied.")

    deny(FACTS_REQUEST.format(path=raw_path))


if __name__ == "__main__":
    main()
    sys.stderr.flush()
    os._exit(0)  # a daemon reader may still be blocked on stdin
