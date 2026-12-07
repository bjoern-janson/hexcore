import json,pathlib,sys
from collections import defaultdict
loc=pathlib.Path(sys.argv[1])
check=json.loads(pathlib.Path(sys.argv[2]).read_text())
ret=defaultdict(list)
for row in json.loads((loc/'hx2699/raw.json').read_text()):
    if row[-2]:
        ret[tuple(row[5:8])].append(row[-1][1:5])
forward={}
for row in json.loads((loc/'hx2700/raw.json').read_text()):
    if row[2] and all(row[4:8]) and not any(row[8:10]):
        forward[(*row[:2],row[3])]=row[-1]
for n,o,flag,retain,move,gain,loss in check['retro']:
    assert [retain,move,gain,loss]==[sum(x) for x in zip(*ret[n,o,flag])]
    assert move-retain==gain-loss
for n,o,flag,paid,carry,gain,loss in check['forward']:
    t=forward[n,o,flag]
    assert (paid,carry,gain,loss)==(t[3],t[2],t[5],t[6])
    assert carry-paid==gain-loss
for k in ('retro','forward'):
    print(k,'checked',len(check[k]),'pairs; regime totals',*[sum(r[i] for r in check[k]) for i in range(3,7)])
