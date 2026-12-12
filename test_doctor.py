import tempfile
import unittest
from pathlib import Path

from doctor import compare, read_keys


class DoctorTest(unittest.TestCase):
    def test_reports_drift_without_values(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            example = root / "example"
            actual = root / "actual"
            example.write_text("TOKEN=\nPORT=\n", encoding="utf-8")
            actual.write_text("TOKEN=secret\nDEBUG=1\n", encoding="utf-8")
            self.assertEqual(read_keys(example), {"TOKEN": "", "PORT": ""})
            self.assertEqual(compare(read_keys(example), read_keys(actual)), (["PORT"], [], ["DEBUG"]))


if __name__ == "__main__":
    unittest.main()
