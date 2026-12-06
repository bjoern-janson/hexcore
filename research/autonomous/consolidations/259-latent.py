"""Frozen cross-arm witness portability and predeclared forward observations."""
import json,sys,zipfile,types,tempfile,os
from pathlib import Path
P=Path(__file__).resolve().parent
loc=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else P.parent/'experiments'
def descriptor(prefix):
    fn=list(loc.glob(prefix+'-*/evidence.zip'));assert len(fn)==1
    return zipfile.ZipFile(fn[0])
def load(z,f):return z.read(next(x for x in z.namelist() if x.endswith('/'+f)))
old=descriptor('2586');new=descriptor('2590')
base=json.loads(load(old,'raw.json'))
Q={s['mode']:s['endpoints'] for s in base if s['mode'] in ('B-bilateral','B-drive')}
assert all(len(p)==2 for p in Q.values())
library=types.ModuleType('legacy_independent2586')
code=load(old,'verify.py').split(b"assert D['ancestry']",1)[0]
with tempfile.TemporaryDirectory() as t:
    for f in ('raw.json','input-state.json'):Path(t,f).write_bytes(load(old,f))
    w=os.getcwd()
    try:os.chdir(t);exec(compile(code,'legacy-2586-by-site','exec'),library.__dict__)
    finally:os.chdir(w)
site=library.sites([7,1,2,10,10])
back=[];re=0
for mode,R in sorted(Q.items()):
    other=next(a for a in Q if a!=mode);source=min(Q[other])
    for g,s,u,t,p,o in R:
        for i in (0,1):
            for m,selected,start in ((mode,o[i],g),(other,source[5][i],source[0])):
                dur,path,terminal=selected
                z=site,g,s,u
                for a in path:
                    if re==80:break
                    re+=1
                    Z=[x for x in library.transit(*z,mode,True,(3,)) if x[0]==tuple(map(tuple,a))]
                    if not Z:z=None;break
                    z=Z[0][1:5]
                if re==80 and z is not None:status='unresolved-budget'
                elif z is None:status='blocked'
                else:
                    # Matching paid motion and changed orientation relative to actual initial orientation.
                    status='pass' if list(library.coords(z[0]))==terminal[0] and z[2]==terminal[2] and ((g^z[1])==(start^terminal[1])) else 'different-endpoint'
                back.append([mode,g,i,m,dur,status])
front=[];fe=0
for a in json.loads(load(new,'raw.json')):
    who,m,p,k,*_=a
    if not p or m not in ('blind-move','blind-set','historical-bit','contact'):continue
    q=a[10];n=q[0] if q else None
    fe+=1+len(q[2] if q else []) # chosen t3 opportunity plus actually archived recovery ticks
    opt=5 if who=='hedge' else 6
    front.append([who,m,k,n,n==opt,bool(n and n<=6)])
assert len(back)==len(front)==16 and max(re,fe)<=80
print(json.dumps(dict(retrospective=back,forward=front,retrospective_steps=re,forward_steps=fe),separators=(',',':'),sort_keys=True))
