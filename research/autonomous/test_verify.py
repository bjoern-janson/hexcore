import tempfile
import unittest
from pathlib import Path
from verify import study_dirs


class CanonicalNumberingTest(unittest.TestCase):
    def test_numeric_discovery_across_digit_width(self):
        with tempfile.TemporaryDirectory() as d:
            base = Path(d)
            for name in ('10000-future', '999-last-three', '1000-first-four', '001-legacy', '99-not-canonical', 'unrelated'):
                (base / name).mkdir()
            (base / '998-regular-file').touch()
            self.assertEqual([n for n, _ in study_dirs(base)], [1, 999, 1000, 10000])


if __name__ == '__main__':
    unittest.main()
