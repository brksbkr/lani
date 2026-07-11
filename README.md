# lan-inventory

A Python command-line tool for scanning a network you control and creating a basic device inventory

## Current features
- Accepts an IPv4 network in CIDR notation
- Validates and normalizes the network
- Rejects invalid input and IPv6
- Includes automated tests

## Usage
```bash
python inventory.py 192.168.122.0/24
```

Example output:
```text
Network: 192.168.122.0/24
Prefix length: /24
Possible host addresses: 254
```
## Tests
```bash
python -m unittest discover -s tests -v
```
## Test environment
```text
Network: 192.168.122.0/24
Host: server01
IP: 192.168.122.24
Open port: 22
```

## Requirements
Python 3.10 or newer.
Version 1 uses only the Python standard library.