# Network automation and config checks

Netmiko behaviour from its docs and source, 2026-12; check the installed version.

## Netmiko

```python
import os
from netmiko import ConnectHandler

device = {"device_type": "cisco_ios", "host": "192.0.2.10", "conn_timeout": 10,
          "username": os.environ["NET_USER"], "password": os.environ["NET_PASS"]}
commands = ["interface GigabitEthernet0/1", "description UPLINK CHG-1234"]

with ConnectHandler(**device) as conn:
    conn.enable()
    before = conn.send_command("show running-config interface Gi0/1", read_timeout=30)
    if os.environ.get("APPLY") == "1":   # dry run unless the operator opts in
        out = conn.send_config_set(commands, error_pattern=r"% (Invalid|Incomplete|Ambiguous)")
    else:
        print("\n".join(commands))
```

- Without `error_pattern`, `send_config_set` does not raise when the device rejects a line. With it, a match raises
  `ConfigInvalidException`; earlier lines are already applied, so check state and revert.
- `send_command` waits 10 seconds by default (`ReadTimeout`). Raise it per call. The constructor option
  `read_timeout_override` replaces even the per-call value, so do not set it in scripts that pass `read_timeout`.
- `save_config()` is a separate step after verification.
- Secrets come from a vault, the environment or a prompt; keep running configs and session logs out of shared logs.
- Use an explicit inventory, never an address range; bound concurrency (a few workers) for AAA and old devices; report
  failure per device and keep going.
- `use_textfsm=True` returns a string when no template matches: check the type, and keep the raw output when a decision
  depends on parsing.

## Pre-flight check of a candidate config

Regex checks warn; they do not parse. Fail closed on destructive or credential findings.

```python
import ipaddress, re

RISKY = r"^\s*(reload|erase|format|no router|no interface|crypto key zeroize|aaa new-model)\b"
WEAK = r"(snmp-server community|ip ssh version 1|enable password|transport input (all|.*telnet))"

def check(config: str) -> list[str]:
    found = [f"line {n}: {l.strip()}" for n, l in enumerate(config.splitlines(), 1)
             if re.search(RISKY, l, re.I) or re.search(WEAK, l, re.I)]
    nets = []
    for ip, mask in re.findall(r"^\s*ip address (\d\S+) (\d\S+)", config, re.M):
        nets.append(ipaddress.ip_interface(f"{ip}/{mask}"))
    for i, a in enumerate(nets):
        found += [f"overlap {a} {b}" for b in nets[i + 1:] if a.network.overlaps(b.network)]
    return found
```

It ignores VRFs (the same subnet in two VRFs is legitimate) and IPv6. Also check by hand or with the platform parser:

- every ACL, route-map and prefix-list referenced is defined;
- each `line vty` block has `transport input ssh`, an inbound `access-class` and an `exec-timeout`;
- NTP, timestamps, remote logging and SNMPv3 with privacy where the change is in scope.
