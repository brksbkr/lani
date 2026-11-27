from unittest.mock import patch
import argparse
import ipaddress
import socket


def parse_network(value: str) -> ipaddress.IPv4Network:
    """Validate and return an IPv4 network."""

    try:
        network = ipaddress.ip_network(value, strict=False)
    except ValueError as exc:
        raise argparse.ArgumentTypeError(
            f"Invalid network: {value}"
        ) from exc

    if not isinstance(network, ipaddress.IPv4Network):
        raise argparse.ArgumentTypeError(
            "Only IPv4 networks are supported in version 1."
        )

    return network


def check_port(host: str, port: int) -> bool:
    """Return True if a TCP connection succeeds."""
    try:
        with socket.create_connection((host, port), timeout=0.5):
            return True
    except OSError:
        return False

def resolve_hostname(host:str)-> str:
    """Return the hostname if available, otherwise Unknown"""
    try:
        hostname, _, _ = socket.gethostbyaddr(host)
        return hostname
    except (socket.herror, socket.gaierror, OSError):
        return "Unknown"

def count_hosts(network: ipaddress.IPv4Network) -> int:
    """Return the number of usable host addresses"""
    return sum(1 for _ in network.hosts())

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Scan a local network and inventory reachable devices."
    )

    parser.add_argument(
        "network",
        type=parse_network,
        help="IPv4 network in CIDR notation, such as 192.168.88.0/24",
    )

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    print(f"Network: {args.network}")
    print(f"Prefix length: /{args.network.prefixlen}")
    print(f"Possible host addresses: {count_hosts(args.network)}")

    ports = [22, 80, 443]

    for host in args.network.hosts():
        open_ports =[]

        for port in ports:
            if check_port(str(host), port):
                open_ports.append(port)

        if open_ports:
            hostname = resolve_hostname(str(host))

            print(f"{host} ({hostname})")

            for port in open_ports:
                print(f" port {port} open")

    return 0

if __name__ == "__main__":
    raise SystemExit(main())
