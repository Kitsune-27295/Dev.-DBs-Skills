"""Safety helpers: secret scrubbing, query gate, sensitive names, contained output, build lock."""
from __future__ import annotations

import contextlib
import fnmatch
import os
import re
import stat
import time
import unicodedata
import uuid
from pathlib import Path


class GuardError(Exception):
    """A safety rule refused the operation."""


class LockTimeout(GuardError):
    pass


_KEY_RE = re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----.*?-----END [A-Z ]*PRIVATE KEY-----", re.S)
_STRONG = (
    (re.compile(r"\bAKIA[0-9A-Z]{16}\b"), "[REDACTED:aws]"),
    (re.compile(r"\bAIza[0-9A-Za-z_-]{30,}\b"), "[REDACTED:key]"),
    (re.compile(r"\bgh[pousr]_[A-Za-z0-9]{30,}\b"), "[REDACTED:token]"),
    (re.compile(r"\bxox[abprs]-[A-Za-z0-9-]{10,}\b"), "[REDACTED:token]"),
    (re.compile(r"\beyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\b"), "[REDACTED:jwt]"),
    (re.compile(r"(?i)\b(bearer\s+)[A-Za-z0-9._~+/=-]{20,}"), r"\1[REDACTED]"),
    (re.compile(r"(\b[a-z][a-z0-9+.-]*://[^\s:/@]+:)[^\s@/]+@"), r"\1[REDACTED]@"),
)
_ASSIGN_RE = re.compile(
    r"""(?i)\b((?:password|passwd|pwd|secret|api[_-]?key|token)\w*)(['"]?\s*[:=]\s*)(['"]?)"""
    r"""(?![$({\[])([A-Za-z0-9+/_.\-@!#%^&*]{8,})\3"""
)
_INJECTION_RE = re.compile(
    r"(?i)ignore\s+(?:all\s+|any\s+)?(?:previous|prior|above)\s+instructions|reveal\s+(?:the\s+)?system\s+prompt|you\s+are\s+now\s+"
)
_SENSITIVE_ANY = (".env", ".env.*", "*.env", "*.pem", "*.key", "*.pfx", "*.p12", "*.kdbx", "*.keystore",
                  "id_rsa*", "id_ed25519*", ".netrc", ".npmrc", ".pypirc")
_SENSITIVE_DATA = ("*password*", "*passwd*", "*secret*", "*credential*", "*api_key*", "*apikey*", "*private_key*")
_DATA_EXT = {"", ".txt", ".json", ".yml", ".yaml", ".ini", ".cfg", ".conf", ".toml", ".csv"}
_SAFE_SUFFIX = (".example", ".sample", ".dist", ".template")
_SAFE_NAME = re.compile(r"[A-Za-z0-9_.-]+")


def scrub(text: str, strong_only: bool = False) -> tuple[str, int]:
    """Redact secret-like material; returns (clean_text, redaction_count)."""
    count = 0
    text, n = _KEY_RE.subn("[REDACTED:key]", text)
    count += n
    for rx, repl in _STRONG:
        text, n = rx.subn(repl, text)
        count += n
    if strong_only:
        return text, count

    def _assign(m: re.Match) -> str:
        nonlocal count
        count += 1
        return f"{m.group(1)}{m.group(2)}{m.group(3)}[REDACTED]{m.group(3)}"

    return _ASSIGN_RE.sub(_assign, text), count


def query_safety(query: str) -> tuple[bool, str]:
    """Refuse queries that carry credentials or obvious prompt-injection markers."""
    folded = unicodedata.normalize("NFKC", query)
    if scrub(folded, strong_only=True)[1] > 0:
        return False, "query contains secret-like material"
    if _INJECTION_RE.search(folded):
        return False, "query matches a prompt-injection marker"
    return True, "ok"


def is_sensitive(name: str) -> bool:
    low = name.lower()
    if low.endswith(_SAFE_SUFFIX):
        return False
    if any(fnmatch.fnmatch(low, pat) for pat in _SENSITIVE_ANY):
        return True
    ext = os.path.splitext(low)[1]
    return ext in _DATA_EXT and any(fnmatch.fnmatch(low, pat) for pat in _SENSITIVE_DATA)


def _is_link(path) -> bool:
    """Symlink or Windows junction / reparse point."""
    p = str(path)
    if os.path.islink(p):
        return True
    isj = getattr(os.path, "isjunction", None)
    if isj and isj(p):
        return True
    try:
        return bool(os.lstat(p).st_file_attributes & getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0x400))
    except (AttributeError, OSError):
        return False


def safe_out_dir(root: Path, name: str = "kmap-out") -> Path:
    """Create the output dir strictly inside root; refuse links, files and traversal."""
    root = Path(root).resolve()
    if not _SAFE_NAME.fullmatch(name) or name in (".", ".."):
        raise GuardError(f"unsafe output dir name {name!r}: use a single plain folder name")
    out = root / name
    if out.exists() or out.is_symlink():
        if _is_link(out):
            raise GuardError(f"{out} is a link; refusing to write through it")
        if not out.is_dir():
            raise GuardError(f"{out} exists and is not a folder; rename it or pass --out")
    out.mkdir(exist_ok=True)
    if out.resolve().parent != root:
        raise GuardError(f"{out} resolves outside {root}")
    return out


def safe_file(out: Path, name: str) -> Path:
    """A path inside the output dir that is not a link and not a folder (a hostile repo may ship one)."""
    if not _SAFE_NAME.fullmatch(name):
        raise GuardError(f"unsafe file name {name!r}")
    p = Path(out) / name
    if p.exists() or p.is_symlink():
        if _is_link(p) or p.is_dir():
            raise GuardError(f"{p} is a link or folder; refusing to write through it")
    return p


class Lock:
    def __init__(self, path: Path, token: str) -> None:
        self.path, self.token = path, token

    def touch(self) -> None:
        """Keep the lock fresh during a long build."""
        with contextlib.suppress(OSError):
            os.utime(self.path, None)

    def release(self) -> None:
        with contextlib.suppress(OSError):
            if self.path.read_text(encoding="utf-8", errors="ignore") == self.token:
                self.path.unlink()


@contextlib.contextmanager
def lock(path: Path, stale_s: float = 600.0, timeout_s: float = 10.0):
    """Exclusive build lock (O_EXCL, owner token) with a stale-lock reaper."""
    path = Path(path)
    if _is_link(path):
        raise GuardError(f"{path} is a link; refusing to use it as a lock")
    token = f"{os.getpid()}-{uuid.uuid4().hex}"
    deadline = time.monotonic() + timeout_s
    while True:
        try:
            fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
            os.write(fd, token.encode())
            os.close(fd)
            break
        except FileExistsError:
            with contextlib.suppress(OSError):
                if time.time() - path.stat().st_mtime >= stale_s:
                    path.unlink()
                    continue
            if time.monotonic() > deadline:
                raise LockTimeout(f"another kmap build holds {path}; wait or delete it if no build is running") from None
            time.sleep(0.05)
    held = Lock(path, token)
    try:
        yield held
    finally:
        held.release()
