# lan-inventory (lani)
```text
 /\_/\
( o.o )
```

Small Python command-line tool for scanning a local network and building a basic device inventory.

## Current features
* Accepts an IPv4 network in CIDR notation
* Validates and normalizes network input
* Rejects invalid input and IPv6
* Checks whether a TCP port is open
* Includes automated tests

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

## Tests
```bash
python -m unittest discover -s tests -v
```

## Test environment
```text
Network: 192.168.88.0/24
Router: MikroTik hEX
IP: 192.168.88.1
Open TCP port: 22
```

## Requirements
Python 3.10 or newer.
V1 uses only the Python standard library.
