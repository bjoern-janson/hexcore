from pathlib import Path
import hashlib,json,sys,zipfile
E=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'experiments'
def records(path,h):
 with zipfile.ZipFile(E/path/'evidence.zip') as z:
  q,=[n for n in z.namelist() if n.endswith('/raw.json')]
  b=z.read(q)
 assert hashlib.sha256(b).hexdigest()==h
 return json.loads(b)
P=records("2769-dijkstra-alias-lacks-second-member","710b661eeb9db4417dccd49815ad9c163d9440930799b805dd3bbd770b1f0abf")
N=records("2770-dijkstra-relative-receiver-bit","18349480ccb0ad0ee73757c1aa12dd85c930a6364f6e880aaa64045878c0962f")['contexts']
U=[]
assert len(P)==len(N)==632
for p,n in zip(P,N):
 assert all(p[k]==n[k] for k in ('n','p','j','when'))
 alias=p['arms']['alias'];truth=alias['two_before'];raw=p['arms']['independent']
 guess=[alias['live'] and alias['same_owner']]*2
 assert truth==n['alias'] and guess==[n['alias_safe']]*2 and n['relative']['both']==raw['two_before']
 U.append(dict(n=p['n'],phase=p['p'],insert=p['j'],when=p['when'],old_retained=raw['same_owner'],
    retrospective_guess=guess,actual_alias=truth,independent=raw['two_before'],relative=n['relative']['both'],
    bits={'alias':3,'relative':n['relative']['bits'],'independent':n['ordinary_bits']}))
print(json.dumps(U,indent=2,sort_keys=True))
