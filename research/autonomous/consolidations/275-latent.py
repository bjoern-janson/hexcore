from itertools import permutations,product
from pathlib import Path
import hashlib,json,sys,zipfile
here=Path(__file__).resolve().parent
experiments=Path(sys.argv[1]) if len(sys.argv)>1 else here.parent/'experiments'
def data(slug,expected):
 with zipfile.ZipFile(experiments/slug/'evidence.zip') as z:
  m=[n for n in z.namelist() if n.endswith('/raw.json')]
  assert len(m)==1
  raw=z.read(m[0])
 assert hashlib.sha256(raw).hexdigest()==expected
 return json.loads(raw)
U=data('2749-baba-shared-word-atomic-switch','0f42ecad9cea1603f7c4812253a6e2598a0938e48f2dda34199b1e5bf2c50647')
V=data('2750-baba-work-formed-rule-junction','0c76a28067e4b71b321b5cb8ac52b498ee1e72007ffdaf98d0d72804ff2b70e6')
R={(tuple(k),i,a):x[0] for k,i,a,m,n,x in U['scopes'] if m=='native'}
F={tuple(C):(int(ok),len(w),{(i,hold):v[0] for i,hold,v in P}) for C,H,V,O,s,w,ok,P in V['scopes'] if (H,V,O)==(6,6,[0,1])}
def success(path,budget):return int(path is not None and len(path)<=budget)
G={'retro':[],'forward':[]}
for C,i,b in product(permutations(range(3)),range(3),(2,6)):
 separate,aligned=[R[C,i,a] for a in ('separate','aligned')]
 good,old,P=F[C]
 fixed,mobile=[P.get((i,hold)) for hold in (True,False)]
 axis=[C,i,b]
 G['retro'].append([axis,success(separate,b),success(aligned,b),None,None if aligned is None else len(aligned)])
 G['forward'].append([axis,good*success(fixed,b),good*success(mobile,b),old,None if mobile is None else len(mobile)])
def sumup(rows):
 return {'a':sum(a for key,a,b,old,late in rows),'b':sum(b for key,a,b,old,late in rows),
         'gain':sum(b>a for key,a,b,old,late in rows),'loss':sum(b<a for key,a,b,old,late in rows)}
print(json.dumps({'strata':G,'summary':{r:sumup(rows) for r,rows in G.items()}},sort_keys=True,separators=(',',':')))
