# Setting up analysis tools and agent servers

Every change (install, registration, variable, update, removal) is previewed, approved by the user, applied once, then verified. Restart the agent app after changing its registration. Versions here age: check current docs.

## Engines

- **Ghidra:** release download, not the source archive, plus a full JDK of the version its `application.properties` declares (12.x declares a recent one); macOS and Linux arm64 releases may lack the native decompiler. Point `GHIDRA_INSTALL_DIR` and `JAVA_HOME` at them.
- **IDA, Hopper, JEB:** commercial: the user's license; never automate or bypass a license dialog. Some IDA MCP plugins listen on all interfaces: firewall before starting.
- **JADX, Apktool, adb, GDB, Rizin:** verify downloads against published checksums.

## Analysis MCP servers

- Register absolute interpreter and script paths, never `npx` or a relative path: package runners fetch new code and read the project's configuration. Run setup from a folder outside the target.
- Preview with the dry run. A setup command may overwrite a hand-edited entry, and a doctor may recommend that very command: read the existing entry first.
- Verify at three levels: the config entry, the server starting, and a call from inside the client that lists available operations. Do not repeat setup when the client just needs a restart.
- Use stdio. An unauthenticated HTTP transport hands your account to anyone who reaches the port.
- The server's environment is the one in the client's registration, not your shell's.
- A tool approval refused by the client is the client's policy; do not turn approvals off.
- Windows: native analyzers often cannot open ELF or Mach-O; WSL2 with Linux paths and Linux tools is the route.
