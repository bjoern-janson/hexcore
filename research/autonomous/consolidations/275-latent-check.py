from itertools import product,permutations
from pathlib import Path
import sys,json
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('275-latent-raw.json')
D=json.loads(p.read_text())
expected=set(product(permutations(range(3)),range(3),(2,6)))
for key,V in D['strata'].items():
 got={(tuple(perm),target,ticks) for (perm,target,ticks),a,b,o,n in V}
 assert got==expected and len(V)==36
 if key=='retro':
  assert all((a,b,o,n)==(0,1,None,1) for _,a,b,o,n in V)
 else:
  assert all((a,b,o,n)==(0,int(j==0),17,1 if j==0 else None) for (p,j,d),a,b,o,n in V)
 a=sum(y[1] for y in V);b=sum(y[2] for y in V)
 assert D['summary'][key]=={'a':a,'b':b,'gain':b,'loss':0}
print('Matched 36 scopes per side: exhaustive over six color orders, each future role and both action budgets.')
print('Retrospective separate→shared 0→36. Prospective immobile→mobile after 17 paid old moves 0→12; no other requested role works.')
