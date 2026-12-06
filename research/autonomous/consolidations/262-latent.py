"""One fixed matched eight-cell archive vs prospective selection pass."""
from itertools import product
from pathlib import Path
from zipfile import ZipFile
from time import process_time_ns
import json,sys
here=Path(__file__).resolve().parent
loc=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else here.parent/'experiments'
def data(n):
    p,=loc.glob(f'{n}-*/evidence.zip')
    with ZipFile(p) as z:
        a,=[s for s in z.namelist() if s.endswith('/raw.json')]
        return json.loads(z.read(a))
t0=process_time_ns(); old=data(2619); new=data(2620); t1=process_time_ns()
archive={tuple(r['input']):r for r in old['rows']}
prospective={tuple(v['input']):v for v in new['rows']}
r0=process_time_ns();ar=[]
for p,n,q in product((0,1),repeat=3):
    i=(p<<5)|(n<<3)
    key1=('actual-transfer',2,1,1,q,0,1);key2=('actual-transfer',2,1,1,q,1,1)
    ar.append([p,n,q,[[archive[k]['ids'][i],archive[k]['reach'][i]] for k in (key1,key2)]])
r1=process_time_ns();af=[]
for side,lead,dest in product((1,2),(0,1),(1,2)):
    a,b=(prospective[m,dest,lead,3,2,1]['verdicts'] for m in ('serial','co-pocket'))
    af.append([side,lead,dest,[[v[side] is not None,v[0] is not None] for v in (a,b)]])
r2=process_time_ns()
assert len(ar)==len(af)==8
assert not any(rec[3][1][1] for rec in ar)
assert sum(c[3][1][0] and not c[3][0][0] for c in af)==4
assert not any(c[3][1][1] and not c[3][0][1] for c in af)
print(json.dumps(dict(metadata=dict(arms=2,pairs_per_arm=8,primary_verdicts_per_arm=16),retrospective=ar,prospective=af),sort_keys=True,separators=(',',':')))
if '--time' in sys.argv:print(f'Process CPU ns (source loading, retro, forward): {t1-t0} {r1-r0} {r2-r1}',file=sys.stderr)
