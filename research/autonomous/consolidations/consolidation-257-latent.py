import json,pathlib,sys,zipfile,hashlib
root=pathlib.Path(sys.argv[1]) if len(sys.argv)>1 else pathlib.Path(__file__).parent.parent/'experiments'
def data(id0,name):
    f=next(root.glob(f'{id0}-*'))
    with zipfile.ZipFile(f/'evidence.zip') as z:
        return json.loads(z.read(next(n for n in z.namelist() if n.split('/')[-1]==name)))
derived=data(2570,'raw.json')
depot=data(2569,'raw.json')[0]
actual=data(2568,'raw.json')
keys=[(i,f,j) for i,f,*_ in depot for j in range(6)]
keys.sort(key=lambda x:hashlib.sha256(json.dumps(x,separators=(',',':')).encode()).digest())
orig={(i,f):U[1] for i,f,_,_,_,U in depot}
by={q[0]:q for q in derived};out=[]
for i,f,j in keys[:32]:
    q=by[i]; assert actual[i][3][3] is not None
    fault=next(x for x in q[6] if x[0]==f); short={k:u for k,u,v in fault[5]}
    a=orig[i,f][0][j]
    assert a==fault[3][j][0]
    out.append([[i,f,j],[a,short[q[1]][j][0],short[q[4]][j][0]]])
assert len(out)==32
print(json.dumps(out,separators=(',',':')))
