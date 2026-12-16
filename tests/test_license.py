import unittest
from tools.license_check import check_pair


class TestLicenseCheck(unittest.TestCase):
    def test_known_conflict(self):
        self.assertIn("Incompatible", check_pair("Apache-2.0", "GPL-2.0"))
        self.assertIn("Compatible", check_pair("MIT", "MIT"))


if __name__ == "__main__":
    unittest.main()
