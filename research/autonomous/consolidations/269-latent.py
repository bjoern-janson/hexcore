import csv,itertools,json,sys,zipfile
from pathlib import Path
loc=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent.parent/'experiments'
def data(id):
    with zipfile.ZipFile(next(loc.glob(id+'-*/evidence.zip'))) as z:
        return list(csv.DictReader(z.read(next(name for name in z.namelist() if name.endswith('/results.csv'))).decode().splitlines()))
a=data('2689');f=data('2690'); R=[];P=[]
for b,r,d in itertools.product(('1','2'),('same','replace'),('one','all')):
    named={x['arm']:int(x['decided']) for x in a if (x['budget'],x['referent'],x['domain'])==(b,r,d)}
    R.append(dict(budget=int(b),referent=r,domain=d,targeted=named['targeted'],fixed=named['fixed']))
for x,y,z in itertools.product(('same','independent'),('same','rebound'),('one','all')):
    named={r['arm']:int(r['decided']) for r in f if (r['frame'],r['role'],r['domain'])==(x,y,z)}
    P.append(dict(frame=x,role=y,domain=z,kernel=named['kernel'],full=named['full']))
print(json.dumps(dict(retrospective=R,prospective=P),indent=2))
