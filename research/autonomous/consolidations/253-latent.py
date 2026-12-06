"""Reproduce the two sealed 64-pair primary samples from study exports."""
import hashlib,json,pathlib,sys,zipfile
here=pathlib.Path(__file__).resolve().parent
def read(n,slug):
    p=pathlib.Path(sys.argv[1]).resolve() if len(sys.argv)>1 else here.parent/'experiments'
    with zipfile.ZipFile(p/f'{n}-{slug}'/'evidence.zip') as A:
        return json.loads(A.read(next(k for k in A.namelist() if k.endswith('/raw.json'))))
def hashkey(k):
    return hashlib.sha256(json.dumps(k,separators=(',',':'),ensure_ascii=True).encode('ascii')).hexdigest()
def process(items):
    sel=sorted(items,key=lambda row:hashkey(row[0]))[:64]
    if len(sel)<64:return {'status':'unavailable','rows':[]}
    return {'status':'complete','rows':sel,'gains':sum(b>a for _,a,b in sel),
     'first_witness':next((k for k,a,b in sel if b>a),None),'primary_comparisons':2*len(sel)}
old=([k+[y],(M[-1][0]>>y)&1,(T[0]>>y)&1]
    for k,M,T in read(2529,'native-contingent-menu') if set(k[2:5])=={0,1,2} and all(o not in (0,7) for o in k[6:8])
    for y in range(1,7))
new=([k,m[2][3],m[3][3]] for k,m in read(2530,'native-path-report-portfolio') if set(k[2:5])=={0,1,2})
print(json.dumps({'retro':process(old),'forward':process(new)},indent=1))
