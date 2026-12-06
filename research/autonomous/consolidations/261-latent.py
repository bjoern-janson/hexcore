"""One fixed selection pass, 8 cases and 16 primary comparisons per arm."""
from itertools import product
from pathlib import Path
from zipfile import ZipFile
from time import process_time_ns
import json,sys
here=Path(__file__).resolve().parent
loc=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else here.parent/'experiments'
def raw(n):
    p,=loc.glob(f'{n}-*/evidence.zip')
    with ZipFile(p) as z:
        a,=[s for s in z.namelist() if s.endswith('/raw.json')]
        return json.loads(z.read(a))
t0=process_time_ns(); old=raw(2608); releases=raw(2609); future=raw(2610); t1=process_time_ns()
assert old['stable']['views'][0]==old['stable']['views'][3]
index={tuple(v['variant']):v for v in releases}
base={tuple(r['input']):r for r in future['rows']}
ar=[]
def supported(table,order,layout):
    return any(s[layout][0]==4 and s[layout][order] and s[layout][order][0]<=6 for _,s in table['rows'])
r0=process_time_ns()
for order,access,mark in product((1,2),(False,True),(0,1)):
    a=index['neutral0',mark,'coupled','bay' if access else 'none']
    b=index['neutral0',-1,'zero','bit' if access else 'none']
    ar.append([order,access,mark,supported(a,order,0),supported(b,order,0)])
r1=process_time_ns()
af=[]
for orig,nextjob,hold in product((1,2),(1,2),(0,4)):
    a,b=(base[orig,nextjob,hold,m] for m in ('local','ledger'))
    af.append([orig,nextjob,hold,[a['met_10'],a['first_safe'],a['first_unsafe']],[b['met_10'],b['first_safe'],b['first_unsafe']]])
r2=process_time_ns()
assert len(ar)==len(af)==8
assert sum(r[3] for r in ar)==2 and sum(r[4] for r in ar)==4
assert all(r[3]==r[4] for r in af)
print(json.dumps(dict(metadata=dict(arms=2,pairs_per_arm=8,primary_verdicts_per_arm=16),retrospective=ar,prospective=af),sort_keys=True,separators=(',',':')))
if '--time' in sys.argv:print(f'Process CPU ns (source loading, retro, forward): {t1-t0} {r1-r0} {r2-r1}',file=sys.stderr)
