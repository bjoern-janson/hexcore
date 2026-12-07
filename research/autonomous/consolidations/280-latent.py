from pathlib import Path
import hashlib,json,sys,zipfile
E=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'experiments'
def data(slug,h):
 with zipfile.ZipFile(E/slug/'evidence.zip') as z:
  q,=[n for n in z.namelist() if n.endswith('/raw.json')]
  b=z.read(q)
 assert hashlib.sha256(b).hexdigest()==h
 return json.loads(b)
P=data('2799-old-actuator-spend-narrows-future','bfe7bb76f12e76efc12ac5393acdccd6594c858d97af033dd1f198830d2ddea7')
F=data('2800-real-actuator-return-not-forecast','c0cb290d9c20246177d0f04d2c62073290b72d0086907b1cc21b30c03fbbc023')
U=[]
assert len(P)==len(F)==1008
for (v,p),(z,w,f) in zip(P,F):
 assert v==z and p['roles']==w and p['guaranteed']==f['consumed']['guaranteed'] and p['oracle']==f['consumed']['possible']
 U.append(dict(case=v,worlds=w,individual=p['oracle'],causal=p['guaranteed'],returned=f['return1']['guaranteed'],
  slower=f['return2']['guaranteed'],contested=f['blocked1']['guaranteed'],contested2=f['blocked2']['guaranteed'],
  old=f['pinned']['guaranteed'],receipt=f['receipt']['guaranteed']))
print(json.dumps(U,indent=2,sort_keys=True))
