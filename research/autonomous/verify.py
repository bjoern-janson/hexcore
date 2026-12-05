#!/usr/bin/env python3
"""Verify canonical Hexcore ZIPs. --replay executes archived research code."""
from __future__ import annotations

import argparse
from contextlib import contextmanager
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import stat
import subprocess
import tempfile
import zipfile

HERE = Path(__file__).resolve().parent
LIMIT = 250 * 1024 * 1024
DIGEST = re.compile(r'^([0-9a-f]{64})\s+[ *]?(\S.*)$')

def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

def verify_zip(zip_path: Path, expected: str, *, study: int | None = None) -> tuple[list[str], list[str]]:
    if not re.fullmatch(r'[0-9a-f]{64}', expected):
        raise ValueError(f'Invalid external checksum for {zip_path.name}')
    if sha(zip_path.read_bytes()) != expected:
        raise ValueError(f'Archive checksum mismatch: {zip_path.name}')
    with zipfile.ZipFile(zip_path) as z:
        names = set()
        total = 0
        seals = []
        replay_seals = []
        for obj in z.infolist():
            q = PurePosixPath(obj.filename)
            if q.is_absolute() or '..' in q.parts or '\\' in obj.filename or stat.S_ISLNK(obj.external_attr >> 16):
                raise ValueError(f'Unsafe archive member {obj.filename}')
            if obj.filename in names:
                raise ValueError(f'Duplicate archive member {obj.filename}')
            names.add(obj.filename)
            total += obj.file_size
            if total > LIMIT:
                raise ValueError(f'Extracted archive would exceed {LIMIT} bytes')
            # SOURCE-FIRST records the previous source hash in a documented
            # amendment, not the current contents of the corrected run file.
            if q.name.endswith('.sha256') and q.name != 'SOURCE-FIRST.sha256':
                seals.append(obj.filename)
        corrupt = z.testzip()
        if corrupt:
            raise ValueError(f'ZIP checksum mismatch at {corrupt}')
        for m in seals:
            # These two design snapshots retain an earlier digest as
            # historical evidence, not a second runnable bundle. The
            # final manifest must seal the record byte-for-byte.
            if study in (1213, 1220) and m == 'design-v0/FREEZE.sha256':
                manifest = z.read('MANIFEST.sha256').decode('utf-8')
                if f"{sha(z.read(m))}  {m}" not in manifest.splitlines():
                    raise ValueError(f'Unsealed historical design digest: {m}')
                continue
            entries = z.read(m).decode('utf-8').splitlines()
            for line in entries:
                if not line.strip():
                    continue
                mt = DIGEST.fullmatch(line)
                if mt is None:
                    raise ValueError(f'Invalid seal line in {m}: {line}')
                target = PurePosixPath(m).parent / mt.group(2).strip()
                # Study 1539 preserved its original frozen runner under the
                # explicit historical name. Check its original digest rather
                # than skipping the seal; the corrected runner has a new seal.
                if (study == 1539 and m == 'hexcore-native-signed-face-late-scope-v1/FREEZE.sha256'
                    and mt.group(2).strip() == 'run.py'):
                    target = target.with_name('run-initial.py')
                # Study 1638 kept the parser from the failed first startup in
                # a separate file. Its historical seal is checked, not waived.
                if (study == 1638 and m == 'hexcore-native-boxoban-priced-two-pull-v1/FIRST-ATTEMPT-FREEZE.sha256'
                    and mt.group(2).strip() == 'run.py'):
                    target = target.with_name('first-attempt-run.py')
                # Study 1953 retains the original CASES file beside an
                # extended CASES.md. Enforce the historical seal against
                # the retained original, not the later fault-family amendment.
                if (study == 1953 and m == 'hexcore-native-coherent-boundary-updates-v1/INITIAL-PROTOCOL.sha256'
                    and mt.group(2).strip() == 'CASES.md'):
                    target = target.with_name('CASES-initial.md')
                if target.is_absolute() or '..' in target.parts:
                    raise ValueError(f'Unsafe sealed target: {target}')
                if target.as_posix() not in names:
                    # Study 377 embeds a sealed original script and checksum,
                    # not a second large result. Its archived replay regenerates
                    # the original into a temp directory and checks this seal.
                    if (study == 377 and m == 'original/RESULTS.sha256'
                        and target.as_posix() == 'original/results.json'):
                        manifest = z.read('MANIFEST.sha256').decode('utf-8')
                        if f"{sha(z.read(m))}  {m}" not in manifest.splitlines():
                            raise ValueError(f'Unsealed replay-only digest: {m}')
                        replay_seals.append(target.as_posix())
                        continue
                    raise ValueError(f'Archive seal references absent {target}')
                if sha(z.read(target.as_posix())) != mt.group(1):
                    raise ValueError(f'Scientific seal mismatch: {target}')
        return seals, replay_seals

@contextmanager
def assemble_archive(study: Path, metadata: dict):
    """Use a normal ZIP, or verify and concatenate its explicitly ordered Git parts."""
    pieces = metadata.get('bundle_parts')
    if pieces is None:
        yield study / 'evidence.zip'
        return
    if not isinstance(pieces, list) or not pieces:
        raise ValueError(f'Invalid multipart definition for {study.name}')
    with tempfile.TemporaryDirectory(prefix='hexcore-zip-parts-') as name:
        archive = Path(name) / 'evidence.zip'
        total = 0
        with archive.open('wb') as out:
            for i, spec in enumerate(pieces):
                expected_name = f'evidence.zip.part-{i:03d}'
                if spec.get('path') != expected_name:
                    raise ValueError(f'Invalid archive part order at {i}')
                part = (study / expected_name).read_bytes()
                if len(part) != spec.get('bytes') or sha(part) != spec.get('sha256'):
                    raise ValueError(f'Archive-part size or digest mismatch: {expected_name}')
                total += len(part)
                if total > LIMIT:
                    raise ValueError(f'Multipart archive would exceed {LIMIT} bytes')
                out.write(part)
        if total != metadata.get('bytes'):
            raise ValueError(f'Multipart archive size mismatch: {study.name}')
        yield archive

def study_dirs(base: Path) -> list[tuple[int, Path]]:
    """Find canonical numbered archives in numeric order, including 1000+."""
    found = []
    for path in base.iterdir():
        match = re.match(r'^([0-9]{3,})-', path.name)
        if match and path.is_dir():
            found.append((int(match.group(1)), path))
    return sorted(found)

def main() -> None:
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('studies', nargs='*', type=int, help='study numbers; default: all')
    cli.add_argument('--replay', action='store_true', help='execute exact archived Bash/Python replay, not just digest verification')
    cli.add_argument('--timeout', type=int, default=600, help='individual study replay timeout in seconds')
    op = cli.parse_args()
    base = HERE / 'experiments'
    found = set()
    for n, study in study_dirs(base):
        if op.studies and n not in op.studies:
            continue
        if n in found:
            raise ValueError(f'duplicate canonical study number {n}')
        found.add(n)
        metadata = json.loads((study / 'publication.json').read_text())
        with assemble_archive(study, metadata) as archive:
            seals, replay_seals = verify_zip(archive, metadata['bundle_sha256'], study=n)
            if op.replay:
                command = metadata.get('entrypoint', 'bash replay.sh')
                with tempfile.TemporaryDirectory(prefix='hexcore-evidence-') as name:
                    out = Path(name)
                    with zipfile.ZipFile(archive) as z:
                        z.extractall(out)
                    paths = sorted(out.glob('PROTOCOL.md')) + sorted(out.glob('*/PROTOCOL.md'))
                    if len(paths) != 1:
                        raise ValueError(f'{n}: ambiguous protocol root in archive')
                    subprocess.run(['bash','-ec',command], cwd=paths[0].parent, check=True, timeout=op.timeout)
        replay = ' and replay passed' if op.replay else ''
        deferred = f'; {len(replay_seals)} regenerated result seal(s) ' + ('passed' if op.replay else 'not checked without --replay') if replay_seals else ''
        print(f'{study.name}: archive + {len(seals)} internal seals{replay}{deferred}')
    missing = set(op.studies)-found
    if missing:
        raise SystemExit(f'Studies not present on this branch: {sorted(missing)}')
    print(f'{len(found)} verified studies')

if __name__ == '__main__':
    main()
