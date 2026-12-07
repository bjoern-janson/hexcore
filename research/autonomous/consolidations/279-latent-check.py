from itertools import product
from pathlib import Path
import json,sys
D=json.loads((Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('279-latent-raw.json')).read_text())
assert len(D)==768 and {(r['e'],r['q'],r['anchor'],r['d'],r['w'],r['rule']) for r in D}==set(product(range(4),range(4),('none','present','late'),range(1,5),(False,True),('neutral','compelled')))
for r in D:
 assert r['paired'][0]==r['actual'][0]
 assert not r['actual'][1] or r['paired'][1]
 if r['paired'][1] and not r['actual'][1]:assert r['w'] and r['payments'][0]>0
 if not r['w']:assert r['paired']==r['actual']==r['only_motion']
for j in range(2):
 g=sum(r['supplied'][j] and not r['actual'][j] for r in D)
 h=sum(r['paired'][j] and not r['actual'][j] for r in D)
 print(j,'supplied-only',g,'funded motion new feasible',h)
assert sum(r['paired'][1] and not r['actual'][1] for r in D)==21
print('All 768 frozen pairs match, with real paid movement in every newly enabled case.')
