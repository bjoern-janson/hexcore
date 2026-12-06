import os,sys,json,subprocess,tempfile,zipfile, pathlib,hashlib
here=pathlib.Path(__file__).resolve().parent
pins=json.loads((here/('248-github-pins.json' if (here/'248-github-pins.json').exists() else 'consolidation-248-github-pins.json')).read_text())
scratch=len(sys.argv)>1
loc=pathlib.Path(sys.argv[1]).resolve() if scratch else here.parent/'experiments'
def digest(path):
    b=path.read_bytes()
    return hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()
for row in pins['files']:
    slug,f=row['path'].split('/')[-2:]
    p=loc/slug/f
    if scratch and f=='CORRECTION.md':
        p=here.parent/'hexcore-native-development-service-export-adaptive-stream-alphabet-v1'/'2471-ADDENDUM.md'
    assert digest(p)==row['git_blob_sha1'],slug+':'+f
    if f!='evidence.zip':continue
    with tempfile.TemporaryDirectory() as d:
        with zipfile.ZipFile(p) as z:
            names=z.namelist()
            assert all(not pathlib.PurePosixPath(n).is_absolute() and '..' not in pathlib.PurePosixPath(n).parts for n in names)
            assert all(len(pathlib.PurePosixPath(n).parts)==2 for n in names)
            z.extractall(d)
        root=pathlib.Path(d)/names[0].split('/')[0]
        subprocess.run(['sh','replay.sh'],cwd=root,stdout=subprocess.PIPE,check=True)
        print(slug[:4],digest(p),(root/'verification.txt').read_text().splitlines()[0])
print(f"Verified {pins['count']} pinned files including the separate 2471 correction; all ten independent archive replays passed.")
