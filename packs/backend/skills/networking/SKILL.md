---
name: networking
description: "Use when a link, route, VPN or DNS is broken or slow, or when changing a router, switch or home network: VLANs, Wi-Fi segments, Pi-hole, WireGuard, BGP, Cisco or MikroTik config, or scripts that SSH into devices. Covers read-only diagnosis, lockout-safe change windows, rollback, segmentation and network automation. Not for container port publishing or Kubernetes (`containers-and-deploy`) or monitoring dashboards (`observability`)."
---

# Networking

One idea: read before you write, and never make a network change you cannot undo from where you are.

> **Kind:** procedure, model-invoked. **Role:** network operator; it touches only devices the user owns or is authorized to manage, and applies changes only with their approval.

## 1. Scope and inventory

Confirm the devices are the user's to manage; no scanning or logging in elsewhere. Write down the platform and version, the path you are connected through, what routes, switches, serves DHCP and DNS, and terminates the VPN, and how to reach each device if the network is down. Keep passwords, SNMP communities, keys and full configs out of chat, tickets and public tools.

Done when: the topology of the affected path and the recovery access (console, local port, same room) are written, or named as missing.

## 2. Diagnose read-only

Work from the failing flow: link, address, route, filter, name resolution, application. Check both directions; a one-way route looks like a firewall drop. Capture counters twice some minutes apart, because only the increase matters, and do not clear counters before saving them. Never disable a firewall, ACL or authentication to "see if that is it": read hit counts and logs.

- Interface errors and drops, BGP, IOS commands: read [references/cisco-and-diagnosis.md](references/cisco-and-diagnosis.md) when diagnosing a link or BGP session, or reading or writing IOS / IOS-XE config.
- Name resolution on a home network with Pi-hole: read [references/pihole.md](references/pihole.md) when Pi-hole is involved.

Done when: the failing hop or rule is named with the output that shows it, or the missing observation is listed.

## 3. Arm the way back

Before the first change: back up the running config, prepare the exact reverse commands, and arm an automatic revert where the platform has one.

| Platform | Guard |
|---|---|
| IOS / IOS-XE | archive configured, then `configure terminal revert timer 5`, and `configure confirm` once verified |
| IOS without archive | `reload in 10` before the change, `reload cancel` after; reboots into the saved config |
| RouterOS | Safe Mode, and a port outside the bridge being changed |
| Anything else | console or local access, and a scheduled revert |

Never change the interface, VLAN, ACL, route or VPN that carries your own session without one of these.

Done when: the backup exists and the revert path was stated to the user together with the change.

## 4. Design segments and addressing

Start from who must talk to whom, then default deny between zones with named exceptions (DNS and DHCP first). A VLAN without filtering separates nothing that the router still routes. Read [references/home-network.md](references/home-network.md) when planning or configuring a home or small-lab network (VLANs, Wi-Fi, MikroTik, firewalls), and [references/wireguard.md](references/wireguard.md) when adding or fixing WireGuard remote access.

Done when: each zone, its subnet and every allowed flow between zones are in a table the user agreed to.

## 5. Apply in small steps

One device and one change at a time, on one test client or port before the group. Show the exact candidate config and get approval. Save to startup config only after behaviour is verified. For scripted changes, read [references/automation.md](references/automation.md) when writing Netmiko or config-checking code.

Done when: the approved change is applied, and running config differs from the backup only in the intended lines.

## 6. Verify allowed and denied

Test a flow that must work and a flow that must fail, from the real source zone. Recheck neighbors, routes and counters against the baseline. Then confirm or cancel the revert timer, save, and record the final state.

Done when: both kinds of test were observed, the revert was disarmed, and the config was saved on purpose; otherwise it was reverted.

## Gotchas

- `switchport trunk allowed vlan 30` replaces the whole list; use `... allowed vlan add 30`.
- IOS ACLs take wildcard masks (`0.0.0.255`), not subnet masks, and end in an implicit deny.
- Removing an ACL that is still applied, then rebuilding it, can cut traffic midway.
- An Established BGP session with zero prefixes is usually policy or address family, not transport.
- IPv6 keeps working around IPv4-only rules; filter both or say IPv6 is off.
- Guest and IoT rules between VLANs do not isolate two devices inside the same VLAN.
- Never expose router, NAS, hypervisor or DNS admin pages to the internet; use a VPN.

## Quick Decision Checklist

- [ ] Devices are authorized and recovery access is known
- [ ] Diagnosis was read-only and cites output
- [ ] Backup and automatic or manual revert in place
- [ ] Exact change approved
- [ ] Allowed and denied flows both tested
- [ ] Saved only after verification

Sources and licences: [references/sources.md](references/sources.md), read when auditing where a rule came from.
