# Runtime observation and captures

State first: target, input, expected result, failure signal, stop condition.

| Method | Effects |
|---|---|
| Debugger or call tracing | launches or attaches; consoles run shell commands and change memory |
| Instrumentation (Frida) | scripts run inside the target and can change files and traffic |
| Process capture | launches the real command with your rights; not a filesystem sandbox |
| Browser over CDP | use a dedicated `--user-data-dir` and `127.0.0.1`; navigating loses page state; Chrome 136 and later ignore the debug port on the default profile (check current docs) |
| Android `adb` | install, uninstall, push, start and stop change the device: explicit consent per serial |

- Passive observation must not claim it clicked or navigated.
- A hidden or covered window throttles timers and animation: ask to bring it forward before judging timing.
- HAR files and captures carry cookies, tokens and personal data: keep local, review before sharing, do not replay recorded requests.
- Static and runtime agreement is a hypothesis until a probe shows it; a missing event after truncation is not proof of absence.
- Close every session you opened; detaching may leave the target running. Report unconfirmed cleanup.
