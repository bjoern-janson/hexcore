"""Frozen retrospect cross-order witness audit vs the forward actual-order grid."""
import os,sys,json,zipfile,tempfile,types
from pathlib import Path
P=Path(__file__).resolve().parent
loc=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else P.parent/'experiments'
def archive(prefix):
    fn=list(loc.glob(prefix+'-*/evidence.zip'));assert len(fn)==1
    return zipfile.ZipFile(fn[0])
def load(z,f):return z.read(next(x for x in z.namelist() if x.endswith('/'+f)))
old=archive('2599');new=archive('2600')
R=json.loads(load(old,'raw.json'));F=json.loads(load(new,'raw.json'))
logic=types.ModuleType('legacy_2599_exact')
with tempfile.TemporaryDirectory() as t:
    Path(t,'input.json').write_bytes(load(old,'input.json'))
    cwd=os.getcwd()
    try:os.chdir(t);exec(compile(load(old,'experiment.py'),'archived-2599','exec'),logic.__dict__)
    finally:os.chdir(cwd)
count=0
def check(path,mode,pin,mask):
    global count
    O,b=logic.START,0;fin=0
    for e in path:
        if count==240:return None
        count+=1
        Z=next((z for z in logic.moves(O,b,mode) if z[0]==tuple(e)),None)
        if Z is None:return False
        a,O,b=Z
        if a[2]==3:fin|=1<<(a[0]-1)
    return (fin&mask)==mask and (not pin or (O,b)==(logic.START,0))
out=[]
for mode,n,rows in R:
    if mode not in ('FIFO','LIFO'):continue
    companion='LIFO' if mode=='FIFO' else 'FIFO'
    for restore,k,W in rows:
        t,raw=W;path=list(raw)
        exact=check(path,companion,restore,k)
        arr=[i for i,a in enumerate(path) if a[2]==4]
        swap=None;pattern=None
        if len(arr)>=2 and arr[1]==arr[0]+1:
            i,j=arr[:2];x,y=path[i],path[j]
            if x[0]!=y[0] and x[1]!=y[1] and x[1] in (3,5) and y[1] in (3,5):
                candidate=path.copy();candidate[i],candidate[j]=candidate[j],candidate[i]
                swap=check(candidate,companion,restore,k);pattern=[i+1,x,y]
        out.append([mode,restore,k,t,exact,swap,pattern])
M=[];next_count=0
for slab in F:
    if slab['mode'] not in ('indexed','FIFO','LIFO'):continue
    order,mode=slab['order'],slab['mode']
    by= {j:{(r,u):w for r,u,w in q} for j,n,q in slab['cases']}
    for j in (1,2):
        outcomes=[]
        for only in (0,j):
            w=by[only][False,1<<(j-1)]
            if w is None:outcomes.append([None,'no-witness-exhaustive']);continue
            if next_count+len(w[1])>240:outcomes.append([None,'cap']);continue
            next_count+=len(w[1]);outcomes.append([w[0],'paid'])
        M.append([order,mode,j,outcomes])
assert len(M)==len(out)==12
print(json.dumps(dict(retro=out,forward=M,retro_transitions=count,forward_transitions=next_count),separators=(',',':'),sort_keys=True))
