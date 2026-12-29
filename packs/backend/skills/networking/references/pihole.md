# Pi-hole (v6)

Version 6 renamed settings and commands; most older guides are wrong. Check the current docs (as of 2026-12).

## Container

```yaml
services:
  pihole:
    image: pihole/pihole:<current release tag>
    ports: ["53:53/tcp", "53:53/udp", "80:80/tcp"]   # LAN only, never forwarded from the internet
    environment:
      TZ: Europe/Lisbon
      FTLCONF_webserver_api_password: ${PIHOLE_PASSWORD}
      FTLCONF_dns_upstreams: "1.1.1.1;1.0.0.1"
      FTLCONF_dns_listeningMode: all     # needed behind Docker bridge networking
    volumes: ["./etc-pihole:/etc/pihole"]
    restart: unless-stopped
```

- v5 names (`WEBPASSWORD`, `PIHOLE_DNS_`, `DNSMASQ_LISTENING`) are replaced by `FTLCONF_*`.
- `/etc/dnsmasq.d` is not read by default; set `FTLCONF_misc_etc_dnsmasq_d: "true"` if custom files are needed.
- `listeningMode: all` answers any source that reaches port 53: an internet-reachable resolver gets abused.
- Serving DHCP from a container needs host or macvlan networking and `NET_ADMIN`.

## Commands

| Task | Command |
|---|---|
| Why is a domain blocked | `pihole -q example.com` |
| Allow / deny | `pihole allow example.com`, `pihole deny example.com` |
| Reload DNS | `pihole reloaddns` |
| Refresh blocklists | `pihole -g` |
| Live log | `pihole tail` |
| Set password without echo | `pihole setpassword` (refused while `FTLCONF_webserver_api_password` sets it) |

## Rollout

1. Give the host a reserved address first. Raspberry Pi OS since Bookworm uses NetworkManager, not `dhcpcd.conf`.
2. Point one client at it, test public, local and blocked names, then change the DHCP DNS option.
3. A public secondary resolver is not a fallback: clients use either, so blocking leaks. Use a second Pi-hole, or accept
   the single point of failure and write how to revert the DHCP option.
4. Devices with hard-coded DNS or DNS-over-HTTPS bypass it; say so instead of promising full coverage.

## Encrypted upstream

`cloudflared proxy-dns` was removed from releases from February 2026, so guides that use it no longer work. Use a
maintained local DoH or DoT forwarder, or a local recursive resolver, and set it as the only upstream; check its current
install and verification instructions.

## Troubleshooting

`dig @<pihole-ip> example.com` separates a Pi-hole problem from a client one. Then `pihole status`, the query log for
that client, and the client's actual resolver (lease, IPv6 router advertisements).
