from pathlib import Path
import json,sys
D=json.loads((Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('278-latent-raw.json')).read_text())
assert len(D)==1392
assert len({(r['e'],r['r'],r['t'],r['f'],tuple(r['schedule'])) for r in D})==len(D)
F=('fifo','express','drop','blocked','stale')
for r in D:
 assert not r['old'] or r['real_bit']
 assert not r['real_bit'] or r['old_due'] and r['full_identity'] and r['oracle']
 assert r['full_identity']==r['oracle']
 assert r['stale_alternatives']==(6 if r['f']=='stale' and r['schedule'][-1] else 1)
for k in F:
 V=[r for r in D if r['f']==k]
 print(k,len(V),*[sum(r[z] for r in V) for z in ('naive_false','old','real_bit','full_identity')])
assert sum(r['naive_false'] for r in D)==138
assert sum(r['real_bit'] for r in D)-sum(r['old'] for r in D)==22
print('All 1,392 paired scopes accounted for, including every negative control and stale-value alternative.')
