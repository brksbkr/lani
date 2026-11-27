# lani (LAN Inventory)

```text
 /\_/\
( o.o )
```

A lightweight Python CLI for discovering devices on a local network, collecting device information, and tracking changes over time.

## Current Features

- IPv4 network input using CIDR notation
- Network validation and normalization
- Rejects invalid input and IPv6
- TCP port checking
- Automated unit tests
- Uses Python's standard library

## Usage

```bash
python inventory.py 192.168.88.0/24
```

Current output:

```text
Network: 192.168.88.0/24
Prefix length: /24
Possible host addresses: 254
```

## Planned Features

- Network discovery with IP addresses, hostnames, MAC addresses, and manufacturer information
- Regular and deep scans for networks or individual devices
- Custom labels for networks and devices
- Saved scan history using SQLite
- JSON export
- Historical comparisons to identify device and port changes
- Detailed device information and basic network statistics
- Simple terminal graphs (later)

### Planned CLI Examples

```bash
# Scan the local network
lani scan

# Scan a labeled network
lani scan home

# Deep scan a specific device
lani deepscan 192.168.88.20

# Deep scan a labeled network
lani deepscan home

# Compare previous scans
lani diff -s home

# Compare previous deep scans
lani diff -ds home

# View scan history
lani history home
```

These commands are planned and are not implemented yet.

## Tests

```bash
python -m unittest discover -s tests -v
```

## Test Environment

```text
Network: 192.168.88.0/24
Router: MikroTik hEX
IP: 192.168.88.1
Open TCP port: 22
```

## Requirements

- Python 3.10 or newer
- Standard library only for the current version
