# Home and small-lab networks

Vendor menus change often; take paths from the current documentation of the installed version.

## Addressing and roles

- Avoid `192.168.0.0/24` and `192.168.1.0/24` when a VPN is planned: hotels and offices use them, and overlapping
  subnets do not route.
- Local names under `home.arpa` (RFC 8375); `.local` belongs to mDNS.
- DHCP reservations for everything you connect to by address; exactly one DHCP server per segment.
- A second router used as an access point must have DHCP off. Know whether you have double NAT, and whether the ISP uses
  CGNAT (WAN address in `100.64.0.0/10`), which defeats port forwarding.

## Zones

| Zone | May reach |
|---|---|
| Management | only from a trusted admin device |
| Trusted | servers, internet |
| Servers | what each service needs |
| IoT | internet, DNS, named exceptions |
| Guest | internet and DNS only |
| VPN | no more than trusted, ideally less |

Before choosing VLAN numbers confirm the router filters between VLANs, the switch does tagged and untagged ports, and
the access points map SSIDs to VLANs. A port to an end device is untagged in one VLAN; a port to a router, switch or
access point is tagged for the VLANs it carries. Keep the native (untagged) VLAN on trunks out of management.

## Firewall order

- UniFi and MikroTik route between VLANs unless a rule drops it. pfSense and OPNsense block by default on a new
  interface until you add pass rules. Check which you have instead of assuming.
- pfSense and OPNsense evaluate interface rules top down, first match: allow DNS to the resolver, then block RFC 1918
  destinations (`10/8`, `172.16/12`, `192.168/16`), then allow the rest. Also block the gateway's own admin ports.
- Casting and discovery (mDNS) do not cross VLANs; use a reflector for the specific pair, or keep the controller and the
  device in one zone.

## MikroTik bridge VLAN filtering

```text
/interface bridge add name=br1 vlan-filtering=no
/interface bridge port add bridge=br1 interface=ether2 pvid=10
/interface bridge vlan add bridge=br1 tagged=br1,ether1 untagged=ether2 vlan-ids=10
/interface vlan add interface=br1 name=vlan10 vlan-id=10
/ip address add interface=vlan10 address=192.168.10.1/24
/interface bridge set br1 vlan-filtering=yes      ! last step
```

The bridge itself must be a tagged member of every VLAN the router serves, or its VLAN interface gets no traffic. Turn
filtering on last, from a serial console or a port outside the bridge. DHCP, DNS and drop rules still have to be added.

## Order of a migration

Snapshot, reserve infrastructure addresses, create the zone, move one test client, check DHCP, DNS, internet and the
blocked paths, add exceptions, move one low-risk group, then the rest. Add VPN access last, with the narrowest routes.
