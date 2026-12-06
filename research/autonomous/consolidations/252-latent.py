"""Reproduce the two predeclared 64-pair primary samples from study raw JSON."""
import pathlib,sys,hashlib,json,zipfile
here=pathlib.Path(__file__).resolve().parent
def read(n,slug):
    p=pathlib.Path(sys.argv[1]).resolve() if len(sys.argv)>1 else here.parent/'experiments'
    f=p/f'{n}-{slug}'/'evidence.zip'
    with zipfile.ZipFile(f) as z:
      return json.loads(z.read(next(a for a in z.namelist() if a.endswith('/raw.json'))))
def hashkey(k):
    return hashlib.sha256(json.dumps(k,separators=(',',':'),ensure_ascii=True).encode('ascii')).hexdigest()
def retrospective(k):
    r,lag,p,a,b,t0,t1=k
    return p>0 and lag>=1 and r+t1>t0
def prospective(k):
    r,o,p,a,b,v,g,d,t0,t1=k; e=r+o
    t=e+(p+v-1)//v
    return p>0 and g==2 and d==1 and any(max(s+p,t)<max(s+p,t+g) for s in (0,r))
def audit(n,slug,predicate,c0,c1):
    chosen=sorted((hashkey(k),k,b) for k,b in read(n,slug) if predicate(k))[:64]
    if len(chosen)<64:return {'status':'unavailable','rows':[]}
    rows=[[key,(b>>c0)&1,(b>>c1)&1] for _,key,b in chosen]
    return {'status':'complete','rows':rows,'promotions':sum(y>x for _,x,y in rows),
            'first_witness':next((k for k,x,y in rows if y>x),None),'primary_comparisons':2*len(rows)}
print(json.dumps({'retro':audit(2519,'native-deferred-destination',retrospective,1,4),
                  'forward':audit(2520,'native-moving-report',prospective,0,1)},indent=1))
