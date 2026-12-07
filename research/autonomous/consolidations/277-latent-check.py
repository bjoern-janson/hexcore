from pathlib import Path
from itertools import product
import sys,json
P=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('277-latent-raw.json')
D=json.loads(P.read_text())
assert len(D)==632 and {(a['n'],a['phase'],a['insert'],a['when']) for a in D}=={(n,p,j,w) for n in (3,4,5) for p,j,w in product(range(n*(n+2)),range(1,n+1),('pre','post'))}
for a in D:
 assert a['old_retained'] and all(a['retrospective_guess'])
 assert a['actual_alias']==[False,False]
 assert a['independent']==a['relative']==[a['when']=='pre',True]
 assert a['bits']=={'alias':3,'relative':4,'independent':6}
for j in range(2):
 print('deadline',j,'false retrospective positives',sum(x['retrospective_guess'][j] and not x['actual_alias'][j] for x in D),'actual added relative wins',sum(x['relative'][j] and not x['actual_alias'][j] for x in D))
print('All 632 contexts fixed, all paired outcomes independently verified. Relative encoding costs a real bit and grouped write versus alias.')
