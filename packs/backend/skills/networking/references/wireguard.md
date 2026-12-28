# WireGuard remote access

Check current docs; Linux `wg-quick` syntax shown (2026-12).

## Keys

One key pair per device, generated on that device when possible. `umask 077; wg genkey | tee private.key | wg pubkey >
public.key`. Never paste private keys into chat, tickets or git. Remove a lost device's `[Peer]` to revoke it.

## Config

```ini
# server /etc/wireguard/wg0.conf (mode 600)
[Interface]
Address = 10.8.0.1/24
ListenPort = 51820
PrivateKey = <server private>
PostUp   = iptables -A FORWARD -i wg0 -o eth0 -j ACCEPT; iptables -A FORWARD -i eth0 -o wg0 -m conntrack --ctstate RELATED,ESTABLISHED -j ACCEPT; iptables -t nat -A POSTROUTING -s 10.8.0.0/24 -o eth0 -j MASQUERADE
PostDown = iptables -D FORWARD -i wg0 -o eth0 -j ACCEPT; iptables -D FORWARD -i eth0 -o wg0 -m conntrack --ctstate RELATED,ESTABLISHED -j ACCEPT; iptables -t nat -D POSTROUTING -s 10.8.0.0/24 -o eth0 -j MASQUERADE

[Peer]
PublicKey = <phone public>
AllowedIPs = 10.8.0.2/32
```

```ini
# client
[Interface]
PrivateKey = <phone private>
Address = 10.8.0.2/32

[Peer]
PublicKey = <server public>
Endpoint = vpn.example.com:51820
AllowedIPs = 10.8.0.0/24, 192.168.10.0/24
PersistentKeepalive = 25
```

- The server also needs `net.ipv4.ip_forward=1`, the real outbound interface in place of `eth0`, and UDP 51820 open.
- `AllowedIPs` is both routing table and filter: on the server each peer gets only its own address; two peers cannot
  claim the same range. On the client it decides what goes through the tunnel.
- Full tunnel is `0.0.0.0/0, ::/0`. Listing `::/0` without IPv6 inside the tunnel breaks IPv6; omitting it can leak it.
- A `DNS =` resolver must be reachable through `AllowedIPs`.
- `PersistentKeepalive = 25` only on the peer behind NAT that must stay reachable.

## Apply and debug

- `wg-quick up wg0`; reload peers without dropping others: `wg syncconf wg0 <(wg-quick strip wg0)` (bash).
- `wg show`: no "latest handshake" means keys, endpoint, port or NAT. A handshake with no traffic means `AllowedIPs`,
  forwarding, NAT, a missing return route or a LAN subnet that overlaps the client's.
- Restarting the tunnel you are connected through needs another way in.
- A changing home address needs dynamic DNS; keep its token in a root-only file. CGNAT needs an overlay service or a
  relay with a public address.
