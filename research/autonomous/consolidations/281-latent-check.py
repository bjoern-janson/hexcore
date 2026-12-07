from pathlib import Path
import json,sys
D=json.loads((Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('281-latent-raw.json')).read_text())
U=set()
for v,short,frozen,dyn,frozen_late,comp,forward,all0 in D:
 seed,*xs=v;U.add((tuple(seed),*xs))
 assert not short&~frozen
 assert dyn==frozen==frozen_late
 assert not dyn&~comp
 assert forward==all0[1]
 assert all(z==[comp,comp,0] for z in all0)
assert len(D)==len(U)==37116
retro=sum((r[2]&~r[1]).bit_count() for r in D)
compose=sum((r[5]&~r[3]).bit_count() for r in D)
forward=sum((r[6][1]&~r[6][0]).bit_count() for r in D)
assert (retro,compose,forward)==(917,410,0)
print('Static exact-length overlooked at shortest',retro)
print('Real late-feed and dynamic composition beyond either alone',compose)
print('Same-incumbent co-carriage gains',forward)
print('All 37,116 original scopes and four incumbent controls preserved without denominator selection.')
