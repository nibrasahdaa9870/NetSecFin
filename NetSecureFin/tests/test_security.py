import unittest
import re


def validate_mac_address(mac: str) -> bool:
    """Validate standard colon-separated MAC address format."""
    pattern = r"^([0-9A-Fa-f]{2}:){5}[0-9A-Fa-f]{2}$"
    return bool(re.match(pattern, mac))


def evaluate_packet_security(protocol: str, tls_enforce: bool = True) -> str:
    """Evaluate whether a packet passes Watcher & Guard security policy."""
    proto = protocol.upper().strip()
    if proto in ("HTTPS", "TLS 1.3"):
        return "ALLOW"
    if proto == "HTTP" and tls_enforce:
        return "BLOCK"
    return "WARN"


class TestNetSecureFinPolicy(unittest.TestCase):
    def test_valid_mac_address(self):
        self.assertTrue(validate_mac_address("A4:C3:F1:89:22:10"))

    def test_invalid_mac_address(self):
        self.assertFalse(validate_mac_address("ZZ:99:11:22"))

    def test_https_allowed_under_strict_tls(self):
        self.assertEqual(evaluate_packet_security("TLS 1.3", tls_enforce=True), "ALLOW")

    def test_http_blocked_under_strict_tls(self):
        self.assertEqual(evaluate_packet_security("HTTP", tls_enforce=True), "BLOCK")


if __name__ == "__main__":
    unittest.main(verbosity=2)