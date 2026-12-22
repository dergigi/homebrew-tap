import hashlib
import unittest
from unittest.mock import patch

from update import ROOT, update_formula


class FormulaTests(unittest.TestCase):
    def test_formula(self):
        text = (ROOT / "Formula/syncthing-observatory.rb").read_text()
        with patch("update.fetch", return_value=b"archive") as fetch:
            new = update_formula(text, "999.1.0")
            fetch.assert_called_once_with("https://github.com/dergigi/syncthing-observatory/archive/refs/tags/v999.1.0.tar.gz")
            self.assertIn(hashlib.sha256(b"archive").hexdigest(), new)
            self.assertEqual(update_formula(new, "999.1.0"), new)
            with self.assertRaises(ValueError):
                update_formula(new, "999.0.0")
            with self.assertRaises(ValueError):
                update_formula(text + text, "999.1.0")
            self.assertEqual(fetch.call_count, 1)
