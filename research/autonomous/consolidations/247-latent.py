import json,sys,zipfile,hashlib
def get(z,n):
    with zipfile.ZipFile(z) as f:return json.loads(f.read(next(s for s in f.namelist() if s.endswith('/'+n))))
u,*_=get(sys.argv[1],'raw.json')
v,*_=get(sys.argv[2],'raw.json')
def hashed(k):return hashlib.sha256(json.dumps(k,separators=(',',':')).encode()).digest()
R=[]
for k,(worlds,A) in u:
    x,t,drift,probe,act,D=k
    assert worlds
    lost=bool(drift and not probe and not A[2][0] and A[3][0])
    R.append([k,lost,lost and A[3][1],not probe and bool(A[2][1])])
F=[]
for k,A in sorted([(k,a) for k,a in v if not k[4] and not k[5] and not k[-1]],key=lambda z:hashed(z[0]))[:64]:
    fixed,heat,remote,oracle=(r[0] for r in A)
    assert not heat or oracle
    F.append([k,fixed,heat,oracle,oracle and not fixed,heat and not fixed])
assert len(R)==len(F)==64
print(json.dumps({'retro':R,'forward':F,'summary':[*[sum(x[i] for x in R) for i in range(1,4)],*[sum(x[i] for x in F) for i in range(1,6)]]},separators=(',',':')))
