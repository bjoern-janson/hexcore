from itertools import product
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
U=data('2739-ordinary-contrast-with-live-count','0c8ac6732a6089ecf0928adce762c66b7123596de41e430c0070b4b3127cf5b6')
V=data('2740-current-count-with-real-gates','5b03a23cf36b04a5af61e520ad68d2f64b6b963891b2422693577051028909d3')
R={tuple(p):a for p,a in U['scopes']}
F={tuple(p):a for p,a,c in V['scopes']}
P={'retro':[],'forward':[]}
def retro(v):
 old=v[0] and v[1];ident=v[2]==8
 return int(old and ident),int(old),int(ident),int(v[3]==v[4])
def forward(v):
 iden=v[3]==8
 return int(v[0] and iden),v[0],int(iden),int(v[4]==v[5])
for axis in product((0,1),repeat=6):
 d,s,c,due,h,live=axis
 t=due+1
 P['retro'].append([axis,*[retro(R[m,d,s,c,t,h,live,0,0]) for m in (0,1)]])
 B=F[d,s,c,t,2*h,live,0,0]
 P['forward'].append([axis,forward(B[0]),forward(B[2])])
def summary(R):
 return [{ 'a':sum(a[j] for _,a,b in R),'b':sum(b[j] for _,a,b in R),
           'gain':sum(b[j]>a[j] for _,a,b in R),'loss':sum(b[j]<a[j] for _,a,b in R)} for j in range(4)]
print(json.dumps({'columns':['old_and_all_origins','old','all_origins','universal_physical_restore'],'strata':P,'summary':{a:summary(R) for a,R in P.items()}},sort_keys=True,separators=(',',':')))
