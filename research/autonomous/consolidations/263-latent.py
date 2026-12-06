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
t0=process_time_ns(); old=data(2624); new=data(2630); t1=process_time_ns()
archive={tuple(r['input']):r['verdict'] for r in old['rows']}
prospective={tuple(v['input']):v['results'] for v in new['rows']}
r0=process_time_ns();ar=[]
for q,end,fit in product((1,2),(0,1),(0,1)):
    A=tuple((1,q,3,4,'both',end,0,fit,'none',0))
    ar.append([q,end,fit,[archive[m,*A] is not None for m in ('receipt','ordinary-keyed')]])
r1=process_time_ns();af=[]
for phase,hold,clearance in product((0,1),repeat=3):
    K=(0,0,0,clearance,hold,0,1,0)
    af.append([phase,hold,clearance,[[prospective[m,*K][phase+1] is not None,prospective[m,*K][0] is not None] for m in ('staged','co-index')]])
r2=process_time_ns()
assert len(ar)==len(af)==8
assert sum(r[3][1] for r in ar)==1 and not any(r[3][0] for r in ar)
assert sum(r[3][1][0] and not r[3][0][0] for r in af)==1
assert sum(r[3][1][1] and not r[3][0][1] for r in af)==2
print(json.dumps(dict(metadata=dict(arms=2,pairs_per_arm=8,primary_verdicts_per_arm=16),retrospective=ar,prospective=af),sort_keys=True,separators=(',',':')))
if '--time' in sys.argv:print(f'Process CPU ns (source loading, retro, forward): {t1-t0} {r1-r0} {r2-r1}',file=sys.stderr)
