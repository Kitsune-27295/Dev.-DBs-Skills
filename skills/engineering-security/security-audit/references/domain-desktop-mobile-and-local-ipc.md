# Domain: desktop, mobile and local IPC

Last verified 2026-12-02. Condensed from the MIT-licensed Cloudflare security-audit skill (DESKTOP-MOBILE-AND-LOCAL-IPC.md); attribution in [sources.md](sources.md). Companion to [attack-classes-catalog.md](attack-classes-catalog.md); the candidate gate and verdict states are in [full-audit-protocol.md](full-audit-protocol.md).

#### When to read this file

The target is a desktop or mobile app, privileged helper, updater, local daemon, webview host, deep-link handler, browser native-messaging host, or a local IPC client or server. The untrusted actor may be a downloaded document, remote web content, another local app, another OS user, a sandboxed process or a lower-privilege account: state the starting capability instead of treating all local users alike. Use [domain-client-side.md](domain-client-side.md) for browser-side webview behavior, [domain-memory-safety-and-binary.md](domain-memory-safety-and-binary.md) for native memory and loader safety and [domain-supply-chain-and-release.md](domain-supply-chain-and-release.md) for update authenticity.

## Core discipline (put in every agent prompt for this domain)

- Establish the realistic attacker: another app, another OS user, a sandboxed child, an untrusted document or a remote origin. Self-harm within the same account and authority is not a boundary violation.
- Paths, process names, bundle or package ids and claimed sender fields are not peer authentication; use OS peer credentials, code identity, capability handles or protected channel state.
- The native bridge or helper must authorize each operation and the final resource after parsing; a trusted UI or broker does not make attacker-influenceable arguments trusted.
- OS sandbox, signing, entitlements, permissions, keychain ACLs, exported-component policy and prompt behavior are real controls when pinned and visible.
- `confirmed` for source evidence plus bounded local or emulator tests; `needs_validation` when signing, manifest merge, OS version, device policy, installer ACL or packaging is required but unobservable.

## Deep-link, callback and navigation classes

**Custom-scheme and deep-link ambiguity**
Another app or page invokes a route that mutates state, imports data, completes authentication or selects an account with no current-session and one-time callback binding. Review URI normalization, duplicate query fields, scheme, host and path matching, exported activity or handler policy, and stale or replayed links.

**App and account handoff confusion**
OAuth, SSO, magic-link, invite, device-pairing, passwordless or payment callbacks return to the wrong installed app, profile, tenant or pending transaction. Bind state to the initiating app identity, current session, account, provider, operation and expiry.

**File-open and intent authority confusion**
An associated file, share intent, drag and drop item, clipboard record, notification action or open-file event triggers a privileged operation without confirming content type, sender trust where applicable, current user intent and the final target.

## Webview and native-bridge classes

**Navigation-origin to bridge confusion**
Remote or attacker-controlled frames reach a JavaScript or native bridge meant only for packaged content. Validate origin at call time and after every navigation, redirect, subframe creation, popup and error or fallback page; URL-prefix and initial-load checks are insufficient.

**Over-broad native bridge capabilities**
Web content can select arbitrary files, commands, IPC methods, credentials or system actions through a generic bridge. Check method allowlists, normalized arguments, user or tenant authority, gesture or confirmation requirements and return-value disclosure.

**Webview file and universal access**
Remote content reads app-local files, privileged custom schemes or internal origins because file access, universal access, mixed content, debug interfaces or custom protocol handlers join origins unexpectedly. A missing restrictive setting with no reachable protected content is hardening.

## Local IPC and exported-component classes

**IPC peer-authentication gaps**
Unix sockets, named pipes, XPC, Binder, D-Bus, native messaging, RPC, shared memory or loopback listeners accept a lower-trust peer without checking OS credentials, code identity, sandbox token or channel ownership. Require a meaningful method or disclosure behind the channel.

**Claimed principal versus channel identity**
The authenticated process or channel belongs to one app or user, but request fields select another user, tenant, profile or capability. Bind each method and resource to the peer credential, not a caller-declared identifier.

**Exported service, activity, receiver, or provider overreach**
A mobile component or local automation endpoint is externally invokable and performs an operation meant for the app itself. Review the final merged manifest, intent filters, permission or signature level, path grants and alternate aliases; manifest status unknown after packaging is `needs_validation`.

**IPC lifecycle and correlation confusion**
Predictable request ids, reused handles, stale channels, inherited descriptors, world-writable socket paths or restart behavior let one peer answer, cancel or reuse another's operation. Review creation permissions and cleanup of socket files, locks, ports and shared mappings.

## Privileged-helper and local-file classes

**Privileged helper as confused deputy**
A low-privilege caller selects a privileged command, file, service, user or system setting without per-operation authorization. Review sudo, polkit, UAC and XPC helper rules and make sure the helper validates normalized arguments itself.

**Install, update, and repair path trust**
A privileged installer or helper reads manifests, scripts, packages, symlinks, working directories or repair state writable by a lower-trust actor after authorization. Bind authorization to immutable content and safe destination paths.

**Local file ownership and TOCTOU**
The app checks a path, then follows a replacement, symlink, mount or case or normalization change during a privileged read or write. Use descriptor-relative operations and verify final ownership; parsing after the file is opened belongs to the memory-safety domain.

**Credential-store and local-secret boundary mismatch**
A keychain or keystore item, token file, backup, log, clipboard, notification preview or local config is readable by another app, profile or user with less authority. Plaintext readable only by the same intended OS account is not automatically a vulnerability: state the lower-trust reader and the credential's power.

## Application-state and device-lifecycle classes

**Account switch, logout, and device restore leakage**
Cached data, background tasks, widgets, notifications, local databases, webview storage or biometric approvals survive logout or account change and appear under a later account. Review backup, restore and multi-profile behavior.

**Pending-action and user-presence confusion**
A notification, widget, shortcut, share sheet, biometric prompt or deferred operation authorizes a different action than displayed, executes after expiry or uses another profile's pending state. Bind confirmation to the normalized action, resource, account and current foreground state.

## Universal moves

- Enumerate every process, app component, local endpoint, URI scheme, file association, webview origin and helper; record OS identity, runtime privilege, caller and callable operation.
- Read the final packaging inputs: merged manifest, entitlements, installer rules, native-messaging registration, protocol handlers, ACL creation. Source declarations can be overwritten downstream.
- Validate with dummy profiles and non-sensitive local fixtures on an isolated machine or emulator; never other users' apps, credentials or production services.

## Validation rules (before reporting any finding here)

1. Name the attacker's starting capability, the OS or app principal crossed, the entry channel, the accepted argument or state and the unauthorized operation or disclosure.
2. Confirm which OS sandbox, peer credential, signing, entitlement, permission, user-consent and installer controls apply; unknown packaging or runtime facts mean `needs_validation`.
3. Webview bridges: cite both the navigation or origin control and the privileged native sink. IPC: cite peer authentication and per-resource authorization. Helpers: verify the final normalized destination.
4. Keep local tests bounded, with dummy content and accounts; stop after proving the boundary result, never extend into persistence or broader system modification.
5. `confirmed` only with a complete source and local evidence chain; `needs_validation` with the exact OS, manifest, signing, ACL or device-lifecycle fact required.
