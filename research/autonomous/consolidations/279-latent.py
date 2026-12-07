from pathlib import Path
import hashlib,json,sys,zipfile
E=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'experiments'
def data(slug,h):
 with zipfile.ZipFile(E/slug/'evidence.zip') as z:
  q,=[n for n in z.namelist() if n.endswith('/raw.json')]
  b=z.read(q)
 assert hashlib.sha256(b).hexdigest()==h
 return json.loads(b)
P=data('2788-supplied-target-is-not-emergent-action','26ae963888080519270c0d8b400ed3c4c1490384c10e75ab891c19c61ae495d5')['rows']
F=data('2790-motion-pays-real-receipt-write','cfac9f5e256828b2ae6a09219ecd4f2cbc7547ea9354a2692f77427e1773a8aa')['rows']
U=[]
assert len(P)==len(F)==768
for p,f in zip(P,F):
 labels=('e','q','anchor','d','w','rule')
 assert all(p[k]==f[k] for k in labels)
 assert p['copy']==f['run']['explicit'][:2]
 assert p['arrival']==f['signals']
 U.append(dict(**{k:p[k] for k in labels},supplied=p['arrival'],actual=p['copy'],
    paired=f['run']['combined'][:2],payments=f['run']['combined'][2],
    only_motion=f['run']['fused'][:2]))
print(json.dumps(U,indent=2,sort_keys=True))
