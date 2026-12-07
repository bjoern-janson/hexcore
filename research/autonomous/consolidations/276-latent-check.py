"""Independent aggregate and stratum membership checks for C276."""
import json,sys
from itertools import permutations, combinations, product
from pathlib import Path
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('276-latent-raw.json')
D=json.loads(p.read_text())
assert len(D)==72
assert {(tuple(r['colors']),r['block'],tuple(r['pair']),r['cap']) for r in D}==set(product(permutations(range(3)),range(2),combinations(range(3),2),(8,16)))
for r in D:
 assert r['rearmed']==(r['pair']==[0,2])
 assert r['abstract']==[r['rearmed']]*3 and bool(r['rollback_actor'])==r['rearmed']
 assert r['physical']==r['fastest']==[False]*3
 win=r['cap']==16 and r['pair']==[0,1]
 assert r['joint']==[win]*3 and r['oracle_individual']==3*win
 if win:assert r['joint_cost']==49+2*r['block'] and r['fastest_cost']==18
for k in ('abstract','physical','fastest','joint'):
 print(k, 'robust',sum(all(r[k]) for r in D),'individual',sum(sum(r[k]) for r in D))
print('All 72 strata verified. Retrospective diagnoses a false proxy; forward pays real early work for genuine finite later reach.')
