# Sources

Retrieved 2026-12-28. Text and code are new; no source text was copied.

| Source | Contributed | Licence |
|---|---|---|
| `upstream/ecc/skills/cisco-ios-patterns/SKILL.md` | read-only commands, wildcard masks, ACL placement, save after validation | MIT (ECC, Affaan Mustafa) |
| `upstream/ecc/skills/homelab-network-readiness/SKILL.md` | inventory, zones, change sequence, CGNAT and fallback questions | MIT (ECC) |
| `upstream/ecc/skills/homelab-network-setup/SKILL.md` | addressing, `home.arpa`, one DHCP server, common mistakes | MIT (ECC) |
| `upstream/ecc/skills/homelab-pihole-dns/SKILL.md` | rollout order; its v5 variables and `proxy-dns` steps are outdated and were replaced | MIT (ECC) |
| `upstream/ecc/skills/homelab-vlan-segmentation/SKILL.md` | trunk and access ports, rule order; its MikroTik example omitted the bridge as tagged member | MIT (ECC) |
| `upstream/ecc/skills/homelab-wireguard-vpn/SKILL.md` | keys, split and full tunnel, scoped forwarding, DDNS | MIT (ECC) |
| `upstream/ecc/skills/netmiko-ssh-automation/SKILL.md` | read-only default, guarded config; its `read_timeout_override` use was rejected | MIT (ECC) |
| `upstream/ecc/skills/network-bgp-diagnostics/SKILL.md` | state table, policy checks, AS-path tokens | MIT (ECC) |
| `upstream/ecc/skills/network-config-validation/SKILL.md` | risky commands, overlaps, VTY and hygiene checks | MIT (ECC) |
| `upstream/ecc/skills/network-interface-health/SKILL.md` | counter meanings, trend over absolute value, both ends | MIT (ECC) |

## Checked against primary docs

- https://ktbyers.github.io/netmiko/docs/netmiko/base_connection.html and `netmiko/base_connection.py` (develop)
- https://docs.pi-hole.net/docker/upgrading/v5-v6/ and https://docs.pi-hole.net/main/pihole-command/
- https://developers.cloudflare.com/changelog/post/2025-11-11-cloudflared-proxy-dns/ (seen through search results)
- https://help.mikrotik.com/docs/spaces/ROS/pages/28606465/Bridge+VLAN+Table (seen through search results)
- https://docs.netgate.com/pfsense/en/latest/firewall/fundamentals.html
- https://www.wireguard.com/quickstart/
- Cisco configuration rollback confirmed change guides (seen through search results)

Not checked against primary docs: RFC 8212 behaviour per vendor, RouterOS Safe Mode for this use, new-interface
default rules on pfSense and OPNsense.

## Executed 2026-12-29

Netmiko 4.8.0 snippet against a fake SSH device (`python:3.12-slim`: dry run, apply, rejected line); the config
check on Python 3.12; both WireGuard configs with a handshake and ping (`alpine:3.22`, `NET_ADMIN`); Pi-hole
commands on `pihole/pihole:latest` (core 6.7, FTL 6.9.1) and its Compose file through `config`; `ip` and `ethtool`.
Not run: Cisco IOS and RouterOS commands (no device).
