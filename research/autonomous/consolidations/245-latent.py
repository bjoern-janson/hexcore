import json,sys,zipfile,hashlib
def get(z,n):
    with zipfile.ZipFile(z) as f:return json.loads(f.read(next(s for s in f.namelist() if s.endswith('/'+n))))
_,u,_,_=get(sys.argv[1],'raw.json')
v,*_=get(sys.argv[2],'raw.json')
def hashed(k):return hashlib.sha256(json.dumps(k,separators=(',',':')).encode()).digest()
R=[]
for (recovery,due,wire,work,deadline,cut),hist,A in u:
    key=[recovery,due,wire,work,deadline,cut]
    fixed=not cut and min(work,deadline)>=2
    H,C,G=A[0]
    assert H and len(hist)==sum(s for _,s,_,_ in H)
    worst=max(len(p or []) for _,_,_,p in H)
    saves=fixed and G and sum(s*(2-len(p)) for _,s,_,p in H)
    R.append([key,fixed,G,bool(G and not fixed),bool(fixed and G and worst<2),int(saves)])
F=[]
cases=sorted([(k,a) for k,a in v if not k[3] and not k[-1]],key=lambda z:hashed(z[0]))[:64]
for k,R0 in cases:
    d,lag,fee,alias,stock,old,deadline,work,cut=k
    assert not alias and not cut
    exist=[b for b in R0[:3]]
    assert exist[0]==bool(stock and deadline>=d+3 and work-old>=d+4)
    F.append([k,*exist,exist[1] and not exist[2]])
assert len(R)==len(F)==64
print(json.dumps({'retro':R,'forward':F,'summary':[sum(x[3] for x in R),sum(x[4] for x in R),sum(bool(x[5]) for x in R),sum(x[5] for x in R),*[sum(x[i] for x in F) for i in range(1,5)]]},separators=(',',':')))
