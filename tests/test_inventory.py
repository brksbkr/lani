import inventory
import argparse
import ipaddress
import unittest
from unittest.mock import patch
import socket
from inventory import parse_network, check_port, resolve_hostname, count_hosts, scan_host, scan_network

class ParseNetworkTests(unittest.TestCase):
    def test_valid_ipv4_network(self) -> None:
        network = parse_network("192.168.122.0/24")

        self.assertEqual(
            network,
            ipaddress.IPv4Network("192.168.122.0/24"),
        )

    def test_network_is_normalized(self) -> None:
        network = parse_network("192.168.122.24/24")

        self.assertEqual(
            str(network),
            "192.168.122.0/24",
        )

    def test_invalid_network_raises_error(self) -> None:
        with self.assertRaises(argparse.ArgumentTypeError):
            parse_network("invalid-network")

    def test_ipv6_is_rejected(self) -> None:
        with self.assertRaises(argparse.ArgumentTypeError):
            parse_network("2001:db8::/64")


class CheckPortTests(unittest.TestCase):
    @patch("inventory.socket.create_connection")
    def test_open_port_returns_true(self, mock_connection):
        self.assertTrue(check_port("192.168.88.1", 22))

        mock_connection.assert_called_once_with(
            ("192.168.88.1", 22),
            timeout=0.5,
        )

    @patch(
        "inventory.socket.create_connection",
        side_effect=OSError,
    )
    def test_closed_port_returns_false(self, mock_connection):
        self.assertFalse(check_port("192.168.88.1", 22))

class ResolveHostnameTests(unittest.TestCase):

    @patch("inventory.socket.gethostbyaddr")
    def test_hostname_resolves(self, mock_lookup):
        mock_lookup.return_value = ("router.local", [], ["192.168.88.1"])

        result = inventory.resolve_hostname("192.168.88.1")

        self.assertEqual(result, "router.local")

    @patch("inventory.socket.gethostbyaddr")
    def test_hostname_unavailable(self, mock_lookup):
        mock_lookup.side_effect = socket.herror

        result = inventory.resolve_hostname("192.168.88.1")

        self.assertEqual(result, "Unknown")

class CountHostsTests(unittest.TestCase):

    def test_single_host(self):
        network = inventory.parse_network("192.168.0.1/32")
        self.assertEqual(inventory.count_hosts(network), 1)

    def test_standard_subnet(self):
        network = inventory.parse_network("192.168.88.0/24")
        self.assertEqual(inventory.count_hosts(network), 254)

class ScanHostTests(unittest.TestCase):

    @patch("inventory.check_port")
    def test_scan_host_finds_open_ports(self, mock_check):
        mock_check.side_effect = [True, False, True]

        host, ports = scan_host("192.168.88.1", [22, 80, 443])

        self.assertEqual(host, "192.168.88.1")
        self.assertEqual(ports, [22, 443])

    @patch("inventory.check_port")
    def test_scan_host_no_open_ports(self, mock_check):
        mock_check.return_value = False

        host, ports = scan_host("192.168.88.2", [22, 80, 443])

        self.assertEqual(host, "192.168.88.2")
        self.assertEqual(ports, [])

class ScanNetworkTests(unittest.TestCase):

    @patch("inventory.scan_host")
    def test_scan_network_finds_host(self, mock_scan_host):
        network = ipaddress.IPv4Network("192.168.1.0/30")

        mock_scan_host.side_effect = [
            ("192.168.1.1", [22, 80]),
            ("192.168.1.2", []),
        ]

        results = scan_network(network, [22, 80])

        self.assertEqual(
            results,
            [("192.168.1.1", [22, 80])]
        )

if __name__ == "__main__":
    unittest.main()
