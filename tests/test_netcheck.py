import unittest
from unittest.mock import patch, MagicMock
from urllib.error import URLError

import netcheck


class NetCheckTests(unittest.TestCase):

    @patch("netcheck.socket.getaddrinfo", return_value=[])
    def test_dns_success(self, mock_dns):
        result = netcheck.check_dns("example.com")
        self.assertTrue(result["ok"])
        self.assertEqual(result["addresses"], [])

    @patch("netcheck.socket.getaddrinfo", side_effect=OSError("offline"))
    def test_dns_failure(self, mock_dns):
        result = netcheck.check_dns("example.com")
        self.assertFalse(result["ok"])
        self.assertIsNotNone(result["error"])

    @patch("netcheck.urlopen")
    def test_https_success(self, mock_urlopen):
        response = MagicMock()
        response.status = 200
        response.__enter__.return_value = response
        mock_urlopen.return_value = response

        result = netcheck.check_https("https://example.com/", 2)
        self.assertTrue(result["ok"])
        self.assertEqual(result["status"], 200)

    @patch("netcheck.urlopen", side_effect=URLError("offline"))
    def test_https_failure(self, mock_urlopen):
        result = netcheck.check_https("https://example.com/", 2)
        self.assertFalse(result["ok"])
        self.assertIsNotNone(result["error"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
