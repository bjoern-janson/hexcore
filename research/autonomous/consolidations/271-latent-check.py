import json,pathlib,sys
root=pathlib.Path(sys.argv[1])
r=json.loads(pathlib.Path(sys.argv[2]).read_text())
p=json.loads((root/'hx2709/raw.json').read_text())
q=json.loads((root/'hx2710/raw.json').read_text())
for *key,without,with_,old_first,new_first in r['retro']:
    sel={k[-1]:v for k,v in p if k[:3]==key}
    assert [without,with_,old_first,new_first]==[sel[0][3],sel[1][3],sel[0][1],sel[1][1]]
for *key,retain,deposit,first,actual_deposit in r['forward']:
    # Six names means each accepted first shares a bank with two of five later
    # targets. Genuine portable acceptance removes exactly those legal holds.
    v=next(v for k,v in q if k==key+[2,3,1,1,1,1])
    assert [retain,deposit,first,actual_deposit]==[v[3],v[4],v[1],v[6]]
    assert deposit==first==actual_deposit and retain*5==deposit*3
for key,rows in r.items():
    assert len(rows)==8
    print(key,'checked 8 registered pairs; totals:',*(sum(v[i] for v in rows) for i in range(3,7)))
