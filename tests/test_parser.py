import importlib.util
from pathlib import Path
import unittest

spec = importlib.util.spec_from_file_location("iam", Path(__file__).resolve().parents[1] / "IAM-Detection.py")
iam = importlib.util.module_from_spec(spec)
spec.loader.exec_module(iam)


class ParserTests(unittest.TestCase):
    def test_source_not_destination(self):
        self.assertEqual(iam.source_address("{TCP} 192.0.2.1:1234 -> 198.51.100.2:22"), "192.0.2.1")

    def test_invalid_and_unrecognized(self):
        self.assertIsNone(iam.source_address("{TCP} 999.0.2.1:1 -> 192.0.2.2:22"))
        self.assertIsNone(iam.source_address("no endpoints"))

    def test_icmp(self):
        self.assertEqual(iam.source_address("{ICMP} 192.0.2.1 -> 192.0.2.2"), "192.0.2.1")


if __name__ == "__main__":
    unittest.main()
