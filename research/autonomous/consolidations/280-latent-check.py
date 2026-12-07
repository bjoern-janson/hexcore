from itertools import product
from pathlib import Path
import json,sys
D=json.loads((Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('280-latent-raw.json')).read_text())
assert len(D)==1008 and {tuple(r['case']) for r in D}==set(product(range(1,8),(1,2),range(1,4),range(2,6),range(2),('stable','reverse','independent')))
for r in D:
 assert r['old']==r['receipt']==r['causal']
 assert not r['causal'] or r['individual'] and r['returned'] and r['slower']
 assert not r['contested'] or r['returned']
 assert not r['contested2'] or r['slower']
 if r['individual'] and not r['causal']:assert len(r['worlds'])==2
for k in ('individual','returned','slower','contested','contested2'):
 print(k, 'above baseline',sum(r[k] and not r['causal'] for r in D),'losses',sum(not r[k] and r['causal'] for r in D))
assert sum(r['individual'] and not r['causal'] for r in D)==26
assert sum(r['returned'] and not r['causal'] for r in D)==132
print('All 1,008 matched scopes verified, separating unsupported proxy from added physical service.')
