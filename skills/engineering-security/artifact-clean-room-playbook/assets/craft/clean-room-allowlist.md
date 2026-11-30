# Capability allow-list for outside-only mode

Default deny. A new capability is inside-only until a person adds it here with a reason. Keep this list in the project; a refusal names the reason and tells the person that inside mode would be needed. Never answer a refusal by reaching the same data another way.

| Capability class | Outside-only mode | Inside mode |
|---|---|---|
| Session, evidence, memory notes, settings read | allowed | allowed |
| Screenshot, visible text, measured layout, colours, fonts, spacing of pages and windows | allowed | allowed |
| Opening menus, dialogs, tabs of the running or hosted target, one at a time | allowed, with the owner's permission to run it | allowed |
| Pictures and words the person supplied | allowed | allowed |
| Pixel or layout comparison of two captures | allowed | allowed |
| Build tools acting on the rebuild folder only | allowed | allowed |
| Reading the target's code, files, page source or install folder | refused | allowed for what you may examine |
| Disassembly, decompilation, unpacking, source-map recovery | refused | allowed, effects ladder applies |
| Hooks, debuggers, instrumentation, process memory | refused | only with separate permission |
| Network capture of a live account | refused | only with the owner's authorization |
| Anything not listed | refused | decide, then add a row |
