import argparse
import ipaddress
import unittest
from unittest.mock import patch

from inventory import check_port, parse_network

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

if __name__ == "__main__":
    unittest.main()
