"""Fixed C276 72-stratum extraction from the two pinned archived results."""
import hashlib, json, pathlib, sys, zipfile
base=pathlib.Path(sys.argv[1]) if len(sys.argv)>1 else pathlib.Path(__file__).resolve().parents[1]/'experiments'
def raw(slug, h):
 with zipfile.ZipFile(base/slug/'evidence.zip') as z:
  name,=[n for n in z.namelist() if n.endswith('/raw.json')]
  a=z.read(name)
 assert hashlib.sha256(a).hexdigest()==h
 return json.loads(a)['scopes']
old=raw('2758-baba-reconfigure-not-static-stock','2bfabe4d410f4db98ae01cc88f7fcffdb1c86679a082a07ae7a5abc77cf3a0e0')
new=raw('2760-baba-rearm-and-next-role','465e400eea1d73ec224552760e4c977790c2660b69afa13f63b9014d8e051a73')
def key(c,b,r):return tuple(c),b,tuple(r)
T={key(c,b,r):s[2] for c,b,r,s in old}
rows=[]
for c,b,r,n,A,K in new:
 for cap,f,g,oracle in K:
  a,z=A[f],A[g]
  old=T[key(c,b,r)]
  assert old[1]==a[2]+a[3] and old[6]==a[6]
  def goals(x):return [w is not None and len(w)<=cap for w in x[7]]
  def cost(x):return len(x[2])+len(x[3])+len(x[6] or [])
  rows.append(dict(colors=c,block=b,pair=r,cap=cap,rearmed=a[6] is not None,
    rollback_actor=a[1] if a[6] is not None else None,abstract=[a[6] is not None]*3,physical=goals(a),
    fastest=goals(a),joint=goals(z),fastest_cost=cost(a),joint_cost=cost(z),oracle_individual=oracle))
print(json.dumps(rows,sort_keys=True,indent=2))
