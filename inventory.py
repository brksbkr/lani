#!/usr/bin/env python3

import argparse
import ipaddress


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


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Scan a local network and inventory reachable devices."
    )

    parser.add_argument(
        "network",
        type=parse_network,
        help="IPv4 network in CIDR notation, such as 192.168.122.0/24",
    )

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    print(f"Network: {args.network}")
    print(f"Prefix length: /{args.network.prefixlen}")
    print(f"Possible host addresses: {args.network.num_addresses - 2}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
