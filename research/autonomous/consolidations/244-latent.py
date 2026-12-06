import json,sys,zipfile,hashlib
from fractions import Fraction as F
def get(z,n):
    with zipfile.ZipFile(z) as f:return json.loads(f.read(next(s for s in f.namelist() if s.endswith('/'+n))))
p,*_=get(sys.argv[1],'raw.json')
q,*_=get(sys.argv[2],'raw.json')
def ranking(item):return hashlib.sha256(json.dumps(item,separators=(',',':')).encode()).digest()
r={}
for (i,t,h,cut,mode,speed),value in p:
    if h in (0,1) and not cut and mode==1 and speed==1:r.setdefault((i,t),{})[h]=value
R=[]
for k in sorted(r,key=ranking)[:64]:
    a,b=r[k][0],r[k][1]
    both=a[6] and b[6]
    seq=a[7]
    if seq is not None:
        # Absolute mark position and velocity from its paid old impact, over one tick.
        assert [F(seq[0]),F(seq[1]),seq[2]]==[F(1,2),F(1,2),False]
    R.append([k,both,seq])
s={}
for (i,w,d),value in q:
    if d==1:s.setdefault(i,{})[w]=value
N=[[i,[s[i][0][0],s[i][0][1]],[s[i][1][0],s[i][1][1]]] for i in sorted(s,key=ranking)[:64]]
assert len(R)==len(N)==64
print(json.dumps({'retro':R,'forward':N,'summary':[sum(x[1] for x in R),sum(x[1] and x[2] is not None for x in R),sum(x[1] and x[2] is not None and x[2][2] for x in R),*[sum(x[i][j] for x in N) for i in (1,2) for j in (0,1)]]},separators=(',',':')))
