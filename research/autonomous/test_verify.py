import hashlib
import tempfile
import zipfile
import unittest
from pathlib import Path
from verify import study_dirs, verify_zip


class CanonicalNumberingTest(unittest.TestCase):
    def test_numeric_discovery_across_digit_width(self):
        with tempfile.TemporaryDirectory() as d:
            base = Path(d)
            for name in ('10000-future', '999-last-three', '1000-first-four', '001-legacy', '99-not-canonical', 'unrelated'):
                (base / name).mkdir()
            (base / '998-regular-file').touch()
            self.assertEqual([n for n, _ in study_dirs(base)], [1, 999, 1000, 10000])


    def test_historical_design_record_must_be_named_and_sealed(self):
        record = ('a' * 64 + '  PREVIOUS.md\n').encode()
        with tempfile.TemporaryDirectory() as d:
            base = Path(d)
            for sealed in (True, False):
                path = base / f'evidence-{sealed}.zip'
                digest = hashlib.sha256(record if sealed else b'wrong').hexdigest()
                with zipfile.ZipFile(path, 'w') as archive:
                    archive.writestr('design-v0/FREEZE.sha256', record)
                    archive.writestr('MANIFEST.sha256', digest + '  design-v0/FREEZE.sha256\n')
                compressed = hashlib.sha256(path.read_bytes()).hexdigest()
                if sealed:
                    verify_zip(path, compressed, study=1213)
                else:
                    with self.assertRaises(ValueError):
                        verify_zip(path, compressed, study=1213)
                with self.assertRaises(ValueError):
                    verify_zip(path, compressed, study=1221)


if __name__ == '__main__':
    unittest.main()
