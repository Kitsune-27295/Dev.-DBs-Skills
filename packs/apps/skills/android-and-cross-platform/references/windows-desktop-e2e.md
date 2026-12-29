# Windows desktop end-to-end tests

pytest with pywinauto's `uia` backend. Electron and WebView2 content is better driven by browser automation. Screen capture and input control the whole desktop: run on a test machine or VM, with test accounts only.

## Identifiers: inspect, do not assume

Look at the real tree first (`win.print_control_identifiers()` or Accessibility Insights).

| Stack | What usually becomes AutomationId |
|---|---|
| WPF | `AutomationProperties.AutomationId`, else `x:Name` |
| WinForms | the control's `Name`; `AccessibleName` sets the spoken Name, not the id |
| Win32 / MFC | numeric control id |
| Qt | the accessibility identifier if set, else a dot-joined path of `objectName` (or class name) from the top window |

For Qt, `auto_id="usernameInput"` does not match the path: set `objectName` and use the full string shown by the inspector. Older Qt 5 builds may need `QT_ACCESSIBILITY=1`. Self-drawn surfaces have no tree: add accessibility support; image matching is the last resort and needs templates captured at the same display scale.

## Waiting and typing

- `spec.wait("enabled visible ready", timeout=10)` and `wait_not`; no fixed sleeps. Assert on text and state, not coordinates.
- Prefer `set_edit_text`. `send_keys` treats `+ ^ % ~ ( ) { }` as commands, so escape them; a fallback that types a password raw sends something else.
- Dialogs, menus and combo popups may be new top-level windows: search from `Desktop(backend="uia")`, filtered by `process=`.

## Environment

- Input needs an unlocked interactive session. A CI agent running as a service, a locked screen or a minimized RDP window breaks clicks.
- A test cannot drive an elevated app from a non-elevated process. Do not elevate without authorization.
- One UI test at a time per desktop.

## Isolation is weaker than it looks

Setting `APPDATA`/`LOCALAPPDATA` in the child's environment does not move data for apps that ask Windows for known folders (`SHGetKnownFolderPath`, .NET `GetFolderPath`), and never moves registry or credential entries (folder case tested 2026-12-28). Give the app a test-only data-directory switch, or use a disposable VM or Windows Sandbox. In a `.wsb`, map the build read-only, map a separate output folder, and set `<Networking>Disable</Networking>` unless needed; the sandbox starts bare, so map the runtime instead of downloading it.

## Never leave the app running

A job object with kill-on-close reaps the process tree even if the test runner is killed. The flag needs the extended limit structure (class 9); the basic one (class 2) fails with error 87.

```python
# BASIC / EXT: ctypes mirrors of JOBOBJECT_BASIC_/EXTENDED_LIMIT_INFORMATION;
# declare argtypes and restype, or 64-bit handles are truncated.
info = EXT(); info.Basic.LimitFlags = 0x2000  # KILL_ON_JOB_CLOSE
if not k.SetInformationJobObject(job, 9, ctypes.byref(info), ctypes.sizeof(info)):
    raise ctypes.WinError(ctypes.get_last_error())
k.AssignProcessToJobObject(job, int(proc._handle))  # keep `job` referenced
```

It does not sandbox files or network.

## Evidence and flakiness

On failure save a window screenshot and the control tree; keep typed text out of logs. `pytest-timeout` with the `thread` method ends the whole run without fixture teardown. A quarantined test carries an issue link and an owner.
