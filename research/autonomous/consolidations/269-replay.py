"""Re-run pinned evidence archives, with optional per-study durable progress in scratch."""
import sys,json,subprocess,tempfile,zipfile,pathlib,hashlib
here=pathlib.Path(__file__).resolve().parent
pins=json.loads((here/('269-github-pins.json' if (here/'269-github-pins.json').exists() else 'consolidation-269-github-pins.json')).read_text())
loc=pathlib.Path(sys.argv[1]).resolve() if len(sys.argv)>1 else here.parent/'experiments'
progress=pathlib.Path(sys.argv[2]) if len(sys.argv)>2 else None
done=json.loads(progress.read_text()) if progress and progress.exists() else {}
def digest(p):
    b=p.read_bytes()
    return hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()
archives=[]
for z in pins['files']:
    slug,f=z['path'].split('/')[-2:];p=loc/slug/f
    assert digest(p)==z['git_blob_sha1'],slug+':'+f
    if f=='evidence.zip':archives.append((slug,p,z['git_blob_sha1']))
assert len(archives)==10
# Do the long benchmark first so a cancelled wake wastes less already-finished work.
for slug,p,h in sorted(archives,key=lambda z:z[0]):
    if h in done:continue
    with tempfile.TemporaryDirectory() as d:
        with zipfile.ZipFile(p) as z:
            names=z.namelist()
            assert all(not pathlib.PurePosixPath(n).is_absolute() and '..' not in pathlib.PurePosixPath(n).parts for n in names)
            assert len({pathlib.PurePosixPath(n).parts[0] for n in names})==1
            assert all((obj.external_attr>>16)&0o170000!=0o120000 for obj in z.infolist())
            z.extractall(d)
        root=pathlib.Path(d)/names[0].split('/')[0]
        subprocess.run(['sh','replay.sh'],cwd=root,stdout=subprocess.PIPE,check=True)
        done[h]=[slug[:4],h,(root/'verification.txt').read_text().splitlines()[0]]
    if progress:
        q=progress.with_suffix('.tmp')
        q.write_text(json.dumps(done,sort_keys=True));q.replace(progress)
for slug,p,h in sorted(archives):print(*done[h])
print(f"Verified {pins['count']} pinned files; all ten independent archive replays passed.")
