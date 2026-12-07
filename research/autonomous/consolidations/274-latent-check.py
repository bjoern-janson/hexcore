from itertools import combinations,product
from pathlib import Path
import sys,json
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('274-latent-raw.json')
D=json.loads(p.read_text())
assert len(D['columns'])==4
known={'retro':[(0,5),(32,28),(0,6),(32,32)],'forward':[(5,6),(20,32),(6,6),(32,32)]}
for label,R in D['strata'].items():
 W={tuple(axis):(a,b) for axis,a,b in R}
 assert len(R)==len(W)==64 and W.keys()==set(product((0,1),repeat=6))
 for i,j in combinations(range(6),2):
  assert all(sum(x[i]==u and x[j]==v for x in W)==16 for u,v in product((0,1),repeat=2))
 for j,e in enumerate(known[label]):
  A=[a[j] for a,b in W.values()];B=[b[j] for a,b in W.values()]
  stat=D['summary'][label][j]
  assert (sum(A),sum(B))==e==(stat['a'],stat['b'])
  assert stat['gain']==sum(a<b for a,b in zip(A,B))
  assert stat['loss']==sum(a>b for a,b in zip(A,B))
 assert all(a[0]==a[1]*a[2] and b[0]==b[1]*b[2] for a,b in W.values())
gains=[axis for axis,a,b in D['strata']['forward'] if b[0]>a[0]]
assert gains==[[1,1,0,1,0,1]]
print('Verified two exactly balanced 64-scope matched plates and predeclared endpoints; every pair of strata levels occurs 16 times.')
print('Retrospective joint 0→5 with four old-duty losses; forward joint 5→6 with twelve old-duty gains. Neither changes universal physical restoration.')
