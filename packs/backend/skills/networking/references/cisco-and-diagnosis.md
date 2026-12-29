# Cisco IOS / IOS-XE and link and BGP diagnosis

Syntax varies by platform and release; check the device's documentation (statements current to 2026-12).

## Read-only collection

```text
show version
show ip interface brief
show interfaces <if>            ! errors, drops, duplex, resets
show interfaces status
show vlan brief
show interfaces trunk
show spanning-tree
show ip route <prefix>
show ip access-lists            ! hit counters
show logging
show running-config | section <keyword>
```

Use `| section` for the part you need instead of dumping secrets into a ticket.

## Interfaces

| Sign | Look at |
|---|---|
| CRC, input errors rising | cable, optic, dirty fiber, the far end; errors are counted where frames arrive |
| late collisions, runts | duplex mismatch: both sides auto, or both fixed |
| output drops | congestion or QoS, not the cable |
| input drops | bursts, CPU-bound traffic, queue limits |
| resets, up/down logs | flapping: optic, power, keepalive, negotiation |
| giants | MTU mismatch along the path |

Linux: `ip -s -s link show <if>`, `ethtool <if>`, `ethtool -S <if>`. Compare both ends and two samples.

## ACLs

- Order matters, first match wins; check direction (`in` or `out`) and that management, routing protocol, DNS and NTP
  traffic stays permitted.
- Edit named ACLs by sequence number. A trailing `deny ip any any log` shows misses; watch log volume.

## BGP

Capture per VRF and address family, not just global IPv4: `show bgp ipv4 unicast summary`,
`show bgp ipv4 unicast neighbors <peer>` (state, last reset reason), `... advertised-routes`, `... routes`.

| State | First check |
|---|---|
| Idle | shut down, no route to peer, max-prefix or backoff |
| Active / Connect | TCP 179 not completing: route, ACL, update source, eBGP multihop for loopbacks |
| OpenSent / OpenConfirm | ASN, authentication, capabilities, timers; read the log |
| Established, 0 prefixes | policy, address family not activated, nothing advertised |

- IOS XR and FRR can require an explicit policy on eBGP before any route is accepted or sent (RFC 8212; check the
  version's default).
- `received-routes` usually needs soft-reconfiguration inbound; its absence does not prove nothing arrived, and enabling
  it is a config change.
- AS-path regex: `_65001_` matches the ASN as a token; a bare `65001` also matches longer numbers.
- A hard `clear` drops the session. A soft, route-refresh clear re-applies policy without that. Both need approval.

## Timed rollback

Requires a configuration archive (`archive`, then `path <location>`, set up beforehand and approved).
`configure terminal revert timer <minutes>` reverts unless `configure confirm` is entered in time;
`configure replace <file> time <minutes>` does the same for a full replace (the form varies by release, some use
`revert trigger timer`: confirm with `?` on the device). `reload in` reverts only if the change was
not saved.
