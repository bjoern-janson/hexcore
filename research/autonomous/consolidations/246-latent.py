import json,sys,zipfile,hashlib
from fractions import Fraction as F
def get(z,n):
    with zipfile.ZipFile(z) as f:return json.loads(f.read(next(s for s in f.namelist() if s.endswith('/'+n))))
u,*_=get(sys.argv[1],'raw.json')
v,*_=get(sys.argv[2],'raw.json')
def hashed(k):return hashlib.sha256(json.dumps(k,separators=(',',':')).encode()).digest()
retro=sorted([(k,a) for k,a in u if not k[-1]],key=lambda z:hashed(z[0]))[:64]
active=[(k,a) for k,a in v if k[-1]==2 and not k[-2] and a[0]=='active']
quiet=sorted([(k,a) for k,a in v if k[-1]==2 and not k[-2] and a[0]=='quiet'],key=lambda z:hashed(z[0]))[:24]
assert len(retro)==len(active)+len(quiet)==64
R=[]
for k,(a,b,c) in retro:
    assert F(b[3])<=F(a[3])
    R.append([k,a[0] and b[0],a[1] and not b[1],a[0] and b[0] and a[1] and not b[1]])
FWD=[]
for k,z in active+quiet:
    assert z[1] and (F(z[7][0])>0 if z[0]=='active' else F(z[7][0])==0)
    FWD.append([k,z[0],*z[2:5]])
print(json.dumps({'retro':R,'forward':FWD,'summary':[sum(x[1] for x in R),sum(x[2] for x in R),sum(x[3] for x in R),*[sum(x[i] for x in FWD if x[1]==m) for m in ('active','quiet') for i in (2,3,4)]]},separators=(',',':')))
