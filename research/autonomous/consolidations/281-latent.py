from pathlib import Path
import hashlib,json,sys,zipfile
E=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'experiments'
def data(slug,h):
 with zipfile.ZipFile(E/slug/'evidence.zip') as z:
  q,=[n for n in z.namelist() if n.endswith('/raw.json')]
  b=z.read(q)
 assert hashlib.sha256(b).hexdigest()==h
 return json.loads(b)
P=data('2809-pulse-meets-later-feed','f9f9530e69c25d4dcb52c2b62ba19e351125a67b041aa7acf5a1b1e80820af99')
F=data('2810-active-old-packet-cannot-reach-new-port','2832b31bedab49a13d7201d457c864f6d27c2ffa225dbcaf42271b7a5b8ee81a')
Q=[]
assert len(P)==len(F)==37116
for a,b in zip(P,F):
 assert a[:6]==b[:6] and a[7][3]==b[-1][0]
 Q.append([a[:6],a[6],*a[7][:4],b[-1][2],b[-1][1:]])
print(json.dumps(Q,separators=(',',':'),sort_keys=True))
