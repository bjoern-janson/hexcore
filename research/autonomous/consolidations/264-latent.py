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
t0=process_time_ns(); old=data(2638); new=data(2640); t1=process_time_ns()
archive={tuple(r['input']):r['verdict'] for r in old['rows']}
prospective={tuple(v['input']):v for v in new['rows']}
r0=process_time_ns();ar=[]
for lat,D in product((0,1),(1,2,3,4)):
    ar.append([lat,D,[archive['ordinary-promised','all',mode,'fixed',0,lat,D,4] for mode in ('exact','label-later')]])
r1=process_time_ns();af=[]
for h,goal,E in product((0,2),('R','RP'),(2,3)):
    v=tuple((goal,1,h,0,E,4,1))
    af.append([h,goal,E,[[prospective['ordinary',*v,cap]['identifiable'],prospective['ordinary',*v,cap]['works']]for cap in (3,8)]])
r2=process_time_ns()
assert len(ar)==len(af)==8
assert sum(r[2][0]>r[2][1] for r in ar)==2
assert sum(r[3][1][1] and not r[3][0][1] for r in af)==3
assert sum(r[3][0][0] and not r[3][0][1] for r in af)==1
print(json.dumps(dict(metadata=dict(arms=2,pairs_per_arm=8,primary_verdicts_per_arm=16),retrospective=ar,prospective=af),sort_keys=True,separators=(',',':')))
if '--time' in sys.argv:print(f'Process CPU ns (source loading, retro, forward): {t1-t0} {r1-r0} {r2-r1}',file=sys.stderr)
