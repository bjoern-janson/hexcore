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

    def test_1539_both_original_and_corrected_runner_are_sealed(self):
        top = 'hexcore-native-signed-face-late-scope-v1/'
        digest = lambda b: hashlib.sha256(b).hexdigest()
        with tempfile.TemporaryDirectory() as d:
            for initial, corrected in ((b'original', b'corrected'), (b'tampered', b'corrected'), (b'original', b'tampered')):
                p = Path(d) / 'pair.zip'
                with zipfile.ZipFile(p, 'w') as archive:
                    archive.writestr(top + 'FREEZE.sha256', digest(b'original') + '  run.py\n')
                    archive.writestr(top + 'ERRATUM.sha256', digest(b'corrected') + '  run.py\n')
                    archive.writestr(top + 'run-initial.py', initial)
                    archive.writestr(top + 'run.py', corrected)
                if (initial, corrected) == (b'original', b'corrected'):
                    verify_zip(p, digest(p.read_bytes()), study=1539)
                    with self.assertRaises(ValueError):
                        verify_zip(p, digest(p.read_bytes()), study=1538)
                else:
                    with self.assertRaises(ValueError):
                        verify_zip(p, digest(p.read_bytes()), study=1539)


if __name__ == '__main__':
    unittest.main()
