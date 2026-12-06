import json,sys,zipfile,hashlib
from fractions import Fraction as F
def get(z,n):
    with zipfile.ZipFile(z) as f:return json.loads(f.read(next(s for s in f.namelist() if s.endswith('/'+n))))
u,_,_=get(sys.argv[1],'raw.json')
_,Q=get(sys.argv[1],'fixture.json')
v,_,_=get(sys.argv[2],'raw.json')
def hashed(k):return hashlib.sha256(json.dumps(k,separators=(',',':')).encode()).digest()
retro=sorted([(k,a) for k,a in u if not Q[k[0]][-1] and k[2:]==[0,3,2]],key=lambda z:hashed(z[0]))[:64]
v={tuple(k[0]):A for k,A in v if k[1:]==[48,1,0]}
fw=sorted([(s,s[::-1]) for s in v if s<s[::-1]],key=lambda z:hashed(z[0]))[:64]
assert len(retro)==len(fw)==64
R=[];FWD=[]
for k,a in retro:
    slow,fast=a[1],a[3]
    assert all((F(z[4])>=F(3,4))==z[6] for z in (slow,fast))
    R.append([k,slow[5] and fast[5] and slow[6] and not fast[6],slow[4],fast[4],slow[5],fast[5]])
for s,t in fw:
    FWD.append([s,t,*[[v[s][j][0],v[t][j][0]] for j in (0,2,5)]])
result={'retro':R,'forward':FWD,'summary':[sum(x[1] for x in R),*[sum((z[j][0]==3)!=(z[j][1]==3) for z in FWD) for j in range(2,5)]]}
print(json.dumps(result,separators=(',',':')))
