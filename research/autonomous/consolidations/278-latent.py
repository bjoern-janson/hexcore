from pathlib import Path
import hashlib,json,sys,zipfile
E=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'experiments'
def data(slug,h):
 with zipfile.ZipFile(E/slug/'evidence.zip') as z:
  q,=[n for n in z.namelist() if n.endswith('/raw.json')]
  b=z.read(q)
 assert hashlib.sha256(b).hexdigest()==h
 return json.loads(b)
P=data('2779-fifo-old-report-is-barrier','119ec5239f41af6b9183eae8405150f848f409faa2c0680e178c211cfd82e2ad')
F=data('2780-actual-unused-bit-needs-current-identity','8ee41425236beb31626e27ba0a5c3627a320f6af3ed1c0d14cc11b2cb523b037')
A=[]
for s,t in zip(P,F):
 assert all(s[k]==t[k] for k in ('e','r','t','f'))
 assert len(s['cases'])==len(t['regimes']['4'])
 for u,v in zip(s['cases'],t['regimes']['4']):
  assert u['joint'][1]==v['old_reuse'] and u['bait']==v['naive_false'] and u['joint'][3]==v['oracle']
  actual=u['plain'][1]
  assert not v['robust'][2] or (actual is not None and actual<=s['t'])
  A.append(dict(e=s['e'],r=s['r'],t=s['t'],f=s['f'],schedule=u['w'],old_due=(actual is not None and actual<=s['t']),
      naive_false=v['naive_false'],naive_joint=v['naive_joint'],old=v['old_reuse'],real_bit=v['robust'][2],
      oracle=v['oracle'],full_identity=v['robust'][3],stale_alternatives=len(v['extra'])))
assert len(P)==len(F)==80 and len(A)==1392
print(json.dumps(A,indent=2,sort_keys=True))
