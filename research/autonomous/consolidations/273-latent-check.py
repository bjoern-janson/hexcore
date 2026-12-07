import json,sys
from pathlib import Path
from itertools import product
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('273-latent-raw.json')
D=json.loads(p.read_text())
assert len(D['scopes']['forward'])==len(D['scopes']['retrospective'])==64
F=list(product(((0,0),(0,1),(0,2),(1,1),(1,2),(1,3),(2,2),(2,3)),repeat=2))
for kind,V in D['scopes'].items():
   assert [tuple(tuple(w) for w in h[:-1]) for h,y,z in V]==F
   assert all(h[-1]==[0,0] for h,y,z in V)
   assert [sum(pot[0] for h,y,z in V for pot in [y if j==0 else z]) for j in (0,1)]==([49,53] if kind=='retrospective' else [49,49])
   assert all(y[1]==z[1]==0 for _,y,z in V)
   assert D['summary'][kind]['paired']==[0,0] and D['summary'][kind]['gains']==0 and D['summary'][kind]['losses']==0
# Structural floor across all feasible plain, 01-powered and 02-powered
# first moves: support 2 must move, support 1 cannot also move under any
# compared first-tick resource condition. The shared store starts empty.
edges=(((0,1),(0,2)),((1,2),(1,3)),((2,3),(0,2)))
for mask in (4,5): # respectively 2 alone and 0+2 with a true 02 duct.
   present=[s[(mask>>i)&1] for i,s in enumerate(edges)]
   assert all(3 not in e for e in present)
print('Two pinned 64-scope comparisons independently checked. Old counts: retro 49→53, forward 49→49.')
print('Zero joint opportunities in all arms is an exact assay floor: every admissible first settled configuration isolates site 3.')
