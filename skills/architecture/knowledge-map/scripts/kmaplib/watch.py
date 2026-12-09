"""Keep the map current: a polling watcher with a debounce. Standard library only, no native file events."""
from __future__ import annotations

import os
import time
from pathlib import Path

from . import build, detect


def snapshot(root: Path, out_name: str = "kmap-out") -> dict[str, tuple[int, int]]:
    """path -> (size, mtime_ns) for every file the map would include."""
    root = Path(root).resolve()
    snap: dict[str, tuple[int, int]] = {}
    for fi in detect.detect(root, out_name).files:
        try:
            st = os.stat(root / fi.path)
        except OSError:
            continue
        snap[fi.path] = (st.st_size, st.st_mtime_ns)
    return snap


def diff(old: dict, new: dict) -> tuple[list[str], list[str], list[str]]:
    added = sorted(set(new) - set(old))
    removed = sorted(set(old) - set(new))
    changed = sorted(p for p in set(old) & set(new) if old[p] != new[p])
    return added, changed, removed


def watch(root: Path, interval: float = 2.0, debounce: float = 1.0, max_cycles: int | None = None,
          on_build=None, out_name: str = "kmap-out") -> None:
    """Rebuild after files change and stay quiet for `debounce` seconds. Stops after `max_cycles` polls (None = forever)."""
    root = Path(root).resolve()
    known = snapshot(root, out_name)
    cycles = 0
    while max_cycles is None or cycles < max_cycles:
        cycles += 1
        time.sleep(interval)
        now = snapshot(root, out_name)
        if now == known:
            continue
        while True:  # wait for the burst of edits to end
            time.sleep(debounce)
            later = snapshot(root, out_name)
            if later == now:
                break
            now = later
        try:
            result = build.build(root, out_name, force=True)
        except build.BuildRefused:
            known = now
            continue
        known = now
        if on_build:
            on_build(result)
