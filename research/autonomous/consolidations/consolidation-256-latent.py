import sys,pathlib,hashlib,itertools,json,zipfile
def scope(id,marker):
    match=list(pathlib.Path(sys.argv[1] if len(sys.argv)>1 else pathlib.Path(__file__).parent.parent/'experiments').glob(f'{id}-*'))
    assert len(match)==1
    with zipfile.ZipFile(match[0]/'evidence.zip') as z:
        def read(name):return z.read(next(n for n in z.namelist() if n.split('/')[-1]==name)).decode()
        info=json.loads(read('raw.json'))
        program={}
        exec(read('experiment.py').split(marker)[0],program)
    return info,program
def pick(A):
    return sorted(A,key=lambda k:hashlib.sha256(json.dumps(k,separators=(',',':')).encode()).digest())[:32]
def retrospection():
    (info,_,w),P=scope(2559,'print(json.dumps')
    keys=[[],[]]
    for (n,E,g,k),_ in info:
        E=tuple(map(tuple,E))
        for s in itertools.combinations(range(n),k):
            for d in range(1<<len(E)):
                if len(P['flood'](E,n,s,d))==n:keys[k>=g].append((n,E,g,k,s,d))
    res=[]
    for hit in keys:
        for n,E,g,k,s,d in pick(hit):
            def sig(p,a):
                return tuple(sum(i==(v if a>>j&1 else u) for j,(u,v) in enumerate(E))-(i in p) for i in range(n))
            T=sig(s,d)
            eligible=sum(sig(p,a)==T for p in itertools.combinations(range(n),k) for a in range(1<<len(E)))
            f=(frozenset(s),d);Q=[f];seen={f}
            for p,a in Q:
                for j,(u,v) in enumerate(E):
                    if a>>j&1:u,v=v,u
                    if u not in p or v in p:continue
                    z=(p-{u}|{v},a^(1<<j))
                    if z not in seen:seen.add(z);Q.append(z)
            res.append([[n,E,g,k,s,d],True,len(seen)==eligible])
    return res
def forward():
    (info,_,_),_=scope(2560,'print(json.dumps')
    keyed={ (n,tuple(map(tuple,E)),tuple(K),tuple(O)):t for n,E,K,O,t,*_ in info if n==4 and len(O)==3}
    res=[]
    for has_bilateral in (False,True):
        for key in pick([k for k in keyed if (2 in k[2])==has_bilateral]):
            t=keyed[key];res.append([key,t>1,t==6])
    return res
A,B=retrospection(),forward()
assert len(A)==len(B)==64
print(json.dumps([A,B],separators=(',',':')))
